#!/usr/bin/env python3
"""Pós-processa o site gerado pelo pandoc: barra lateral em todas as páginas
de capítulo e índice da página inicial com subcapítulos recolhíveis.
Uso: postprocess.py <pasta-do-site>"""
import html as htmllib
import json
import datetime
import re
import sys
from pathlib import Path
from urllib.parse import quote

PLACEHOLDER = "<!--SIDEBAR-->"
SEO_PLACEHOLDER = "<!--SEO-->"
BASE_URL = "https://camarneiro.com/cannabis-legalization/"
SITE_NAME = "Regulação da Cannabis em Portugal"
OG_IMAGE = "og-image.png"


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


def page_url(name, base=BASE_URL):
    """URL absoluto e percent-encoded; index.html é a raiz."""
    return base + ("" if name == "index.html" else quote(name))


def description_from(html, fallback, limit=155):
    """Primeiro parágrafo simples do conteúdo, cortado numa palavra inteira."""
    main = re.search(r"<main\b.*?</main>", html, re.S)
    for m in re.finditer(r"<p>(.*?)</p>", main.group(0) if main else "", re.S):
        text = htmllib.unescape(re.sub(r"<[^>]+>", "", m.group(1)))
        text = re.sub(r"\s+", " ", text).strip()
        text = re.sub(r"^TL;DR \([^)]*\):\s*", "", text)
        if len(text) < 40:
            continue
        if len(text) > limit:
            text = text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:.—-(") + "…"
        return text
    return fallback


def seo_head(name, title, description, base=BASE_URL):
    url = page_url(name, base)
    home = name == "index.html"
    e = lambda s: htmllib.escape(s, quote=True)
    tags = [
        f'<link rel="canonical" href="{e(url)}">',
        f'<meta property="og:site_name" content="{e(SITE_NAME)}">',
        f'<meta property="og:title" content="{e(title)}">',
        f'<meta property="og:description" content="{e(description)}">',
        f'<meta property="og:url" content="{e(url)}">',
        f'<meta property="og:type" content="{"website" if home else "article"}">',
        f'<meta property="og:image" content="{e(base + OG_IMAGE)}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:locale" content="pt_PT">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}">',
        f'<meta name="twitter:description" content="{e(description)}">',
        f'<meta name="twitter:image" content="{e(base + OG_IMAGE)}">',
    ]
    if home:
        ld = {"@context": "https://schema.org", "@type": "Report", "name": SITE_NAME,
              "description": description, "url": url, "inLanguage": "pt-PT",
              "author": {"@type": "Person", "name": "Bruno Camarneiro"},
              "license": "https://creativecommons.org/licenses/by-sa/4.0/",
              "image": base + OG_IMAGE}
        # "<" escapado para que o JSON nunca feche o <script>
        tags.append('<script type="application/ld+json">'
                    + json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c") + "</script>")
    return "\n".join(tags)


def add_seo(name, text, fallback_desc):
    """Título «Capítulo – Site», descrição por página, canonical, OG/Twitter."""
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    title = htmllib.unescape(m.group(1)).strip()
    if name != "index.html" and SITE_NAME not in title:
        title = f"{title} – {SITE_NAME}"
        text = text.replace(m.group(0), f"<title>{htmllib.escape(title, quote=False)}</title>", 1)
    desc = description_from(text, fallback_desc) if name != "index.html" else fallback_desc
    tag = f'<meta name="description" content="{htmllib.escape(desc, quote=True)}" />'
    text, n = re.subn(r'<meta name="description"[^>]*/>', lambda _: tag, text, count=1)
    if not n:
        text = text.replace("</title>", "</title>\n" + tag, 1)
    return text.replace(SEO_PLACEHOLDER, seo_head(name, title, desc), 1)


def sitemap_xml(names, lastmod, base=BASE_URL):
    urls = "".join(f"<url><loc>{htmllib.escape(page_url(n, base))}</loc><lastmod>{lastmod}</lastmod></url>\n"
                   for n in sorted(names))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


def main(site):
    site = Path(site)
    index = site / "index.html"
    html = index.read_text(encoding="utf-8")
    items = toc_items(html)
    fallback = re.search(r'<meta name="description" content="([^"]*)"', html)
    fallback = htmllib.unescape(fallback.group(1)) if fallback else SITE_NAME
    index.write_text(add_seo("index.html", home_toc(html, items), fallback), encoding="utf-8")
    for page in site.glob("*.html"):
        if page.name == "index.html":
            continue
        text = page.read_text(encoding="utf-8")
        text = text.replace(PLACEHOLDER, sidebar(items, page.name))
        page.write_text(add_seo(page.name, text, fallback), encoding="utf-8")
    today = datetime.date.today().isoformat()
    (site / "sitemap.xml").write_text(sitemap_xml([p.name for p in site.glob("*.html")], today), encoding="utf-8")
    (site / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
