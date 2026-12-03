#!/usr/bin/env python3
"""Pós-processa o site gerado pelo pandoc: barra lateral em todas as páginas
de capítulo e índice da página inicial com subcapítulos recolhíveis.
Uso: postprocess.py <pasta-do-site>"""
import re
import sys
from pathlib import Path

PLACEHOLDER = "<!--SIDEBAR-->"


def split_top(ul_inner):
    """Parte o interior de um <ul> em <li> de topo, contando a profundidade."""
    items, depth, start = [], 0, None
    for m in re.finditer(r"<(/?)(ul|li)\b[^>]*>", ul_inner):
        closing, tag = m.group(1) == "/", m.group(2)
        if tag == "ul":
            depth += -1 if closing else 1
        elif tag == "li":
            if not closing and depth == 0:
                start = m.start()
            elif closing and depth == 0:
                items.append(ul_inner[start:m.end()])
    return items


def toc_items(index_html):
    m = re.search(r'<nav id="TOC"[^>]*>(.*?)</nav>', index_html, re.S)
    inner = re.search(r"<ul>(.*)</ul>", m.group(1), re.S).group(1)
    out = []
    for li in split_top(inner):
        link = re.search(r"<a\b.*?</a>", li, re.S).group(0)
        href = re.search(r'href="([^"#]*)', link).group(1)
        sub = re.search(r"<ul>.*</ul>", li, re.S)
        out.append((href, link, sub.group(0) if sub else ""))
    return out


def strip_ids(s):
    return re.sub(r'\sid="toc-[^"]*"', "", s)


def sidebar(items, current):
    rows = []
    for href, link, sub in items:
        here = href == current
        link = strip_ids(link)
        if here:
            link = link.replace("<a ", '<a aria-current="page" ', 1)
            # só o 2.º nível (h2) da página actual
            subs = [strip_ids(re.search(r"<a\b.*?</a>", li, re.S).group(0))
                    for li in split_top(re.search(r"<ul>(.*)</ul>", sub, re.S).group(1))] if sub else []
            sub_html = "<ul>" + "".join(f"<li>{s}</li>" for s in subs) + "</ul>" if subs else ""
            rows.append(f'<li class="current">{link}{sub_html}</li>')
        else:
            rows.append(f"<li>{link}</li>")
    return ('<aside id="sidebar" aria-label="Índice do documento"><nav>'
            '<p class="sidebar-title">Índice</p><ul>' + "".join(rows) + "</ul></nav></aside>")


def home_toc(index_html, items):
    rows = []
    for href, link, sub in items:
        link = strip_ids(link)
        if sub:
            sub = strip_ids(sub)
            rows.append(f"<li><details><summary>{link}</summary>{sub}</details></li>")
        else:
            rows.append(f"<li>{link}</li>")
    new = "<ul class=\"toc-compact\">" + "".join(rows) + "</ul>"
    return re.sub(r'(<nav id="TOC"[^>]*>\s*<h2[^>]*>.*?</h2>).*?(</nav>)',
                  lambda m: m.group(1) + new + m.group(2), index_html, count=1, flags=re.S)


def main(site):
    site = Path(site)
    index = site / "index.html"
    html = index.read_text(encoding="utf-8")
    items = toc_items(html)
    index.write_text(home_toc(html, items), encoding="utf-8")
    for page in site.glob("*.html"):
        if page.name == "index.html":
            continue
        text = page.read_text(encoding="utf-8")
        if PLACEHOLDER in text:
            page.write_text(text.replace(PLACEHOLDER, sidebar(items, page.name)), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
