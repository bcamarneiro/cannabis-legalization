#!/usr/bin/env python3
"""Pós-processa o site gerado pelo pandoc: barra lateral em todas as páginas
de capítulo e índice da página inicial com subcapítulos recolhíveis.
Uso: postprocess.py <pasta-do-site>"""
import html as htmllib
import json
import re
import struct
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

PLACEHOLDER = "<!--SIDEBAR-->"
SEO_PLACEHOLDER = "<!--SEO-->"
BASE_URL = "https://cannabisregulada.pt/"
SITE_NAME = "Regulação da Cannabis em Portugal"
OG_IMAGE = "og-image.png"
REPO_URL = "https://github.com/bcamarneiro/cannabis-legalization"
# Título e descrição por página, sem números: não acompanham as edições de chapters/.
PAGES_FILE = Path(__file__).resolve().parent / "paginas.json"
NOT_FOUND = "404.html"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"
PROJECT = Path(__file__).resolve().parent.parent
AUTHOR = {"@type": "Person", "name": "Bruno Camarneiro", "url": "https://camarneiro.com",
          "sameAs": ["https://camarneiro.com", "https://github.com/bcamarneiro"]}


def page_dates(project=PROJECT):
    """{página: AAAA-MM-DD} do último commit que mexeu no texto dela.
    Vazio sem o histórico completo: uma data errada é pior do que nenhuma."""
    def git(*args):
        return subprocess.run(["git", "-C", str(project), *args],
                              capture_output=True, text=True).stdout.strip()
    if git("rev-parse", "--is-shallow-repository") != "false":
        return {}
    sources = {f"{n}.html": [f"site/{n}.md"] for n in ("contribuir", "agradecimentos", "glossary", "about", "privacy")}
    for f in sorted((project / "chapters").glob("[0-9]*.md")):
        for ident in re.findall(r"^# .*\{#([^}\s]+)[^}]*\}", f.read_text(encoding="utf-8"), re.M):
            sources[f"{ident}.html"] = [f"chapters/{f.name}"]
    if "referências.html" in sources:
        sources["referências.html"].append("references.bib")
    dates = {page: git("log", "-1", "--format=%cs", "--", *files) for page, files in sources.items()}
    dates = {page: day for page, day in dates.items() if day}
    if dates:
        dates["index.html"] = max(dates.values())
    return dates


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


def home_toc(index_html, items, pages=None):
    """Índice da página inicial: as partes como títulos e, em cada capítulo, a descrição."""
    rows = []
    for href, link, sub in items:
        link = strip_ids(link)
        if href.startswith("parte-"):
            rows.append(f'<li class="part"><h3>{link}</h3></li>')
            continue
        desc = (pages or {}).get(href, ("", ""))[1]
        about = f"<p>{htmllib.escape(desc, quote=False)}</p>" if desc else ""
        if sub:
            sub = strip_ids(sub)
            label = re.sub(r'<span\s+class="toc-section-number">.*?</span>', "", link, flags=re.S)
            label = re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", label))).strip()
            label = htmllib.escape(f"Subcapítulos de {label}", quote=True)
            rows.append(f'<li>{link}{about}<details><summary aria-label="{label}"></summary>{sub}</details></li>')
        else:
            rows.append(f"<li>{link}{about}</li>")
    new = "<ul class=\"toc-compact\">" + "".join(rows) + "</ul>"
    # section e não nav: com as descrições é conteúdo, e os leitores automáticos saltam o nav
    return re.sub(r'<nav id="TOC"[^>]*>(\s*<h2[^>]*>.*?</h2>).*?</nav>',
                  lambda m: f'<section id="TOC" aria-labelledby="indice">{m.group(1)}{new}</section>',
                  index_html, count=1, flags=re.S)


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


def json_ld(name, title, description, modified=None, base=BASE_URL):
    """Dados estruturados: o documento no início; capítulo e caminho nas outras."""
    url, home = page_url(name, base), name == "index.html"
    short = title.removesuffix(f" – {SITE_NAME}")
    doc = {"@context": "https://schema.org", "@type": "Report" if home else "Article",
           "@id": url, "name": short, "headline": short, "description": description, "url": url,
           "inLanguage": "pt-PT", "author": AUTHOR,
           "license": LICENSE, "image": base + OG_IMAGE}
    if modified:
        doc["dateModified"] = modified
    if home:
        return [doc]
    doc["isPartOf"] = {"@type": "Report", "@id": base, "name": SITE_NAME, "url": base}
    trail = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": SITE_NAME, "item": base},
        {"@type": "ListItem", "position": 2, "name": short, "item": url}]}
    return [doc, trail]


def seo_head(name, title, description, modified=None, base=BASE_URL):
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
    if name != NOT_FOUND:
        tags.append('<meta name="robots" content="max-snippet:-1, max-image-preview:large">')
        # "<" escapado para que o JSON nunca feche o <script>
        tags += ['<script type="application/ld+json">'
                 + json.dumps(ld, ensure_ascii=False).replace("<", "\\u003c") + "</script>"
                 for ld in json_ld(name, title, description, modified, base)]
    return "\n".join(tags)


def add_seo(name, text, fallback_desc, title=None, desc=None, modified=None):
    """Título «Capítulo – Site», descrição por página, canonical, OG/Twitter.
    `title` e `desc` (de paginas.json) ganham ao que se tira do texto."""
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    if not title:
        title = re.sub(r"\s+", " ", htmllib.unescape(m.group(1))).strip()
        if name != "index.html" and SITE_NAME not in title:
            title = f"{title} – {SITE_NAME}"
    if name != "index.html":
        text = text.replace(m.group(0), f"<title>{htmllib.escape(title, quote=False)}</title>", 1)
    desc = desc or description_from(text, fallback_desc) if name != "index.html" else fallback_desc
    tag = f'<meta name="description" content="{htmllib.escape(desc, quote=True)}" />'
    text, n = re.subn(r'<meta name="description"[^>]*/>', lambda _: tag, text, count=1)
    if not n:
        text = text.replace("</title>", "</title>\n" + tag, 1)
    return text.replace(SEO_PLACEHOLDER, seo_head(name, title, desc, modified), 1)


def plain_h1(text):
    """Tira o número colado ao título; o CSS mostra-o a partir de data-number."""
    return re.sub(r'(<h1\b[^>]*>)\s*<span\s+class="header-section-number">[^<]*</span>\s*', r"\1", text)


def link_titles(text):
    """Nas referências, a ligação passa do URL escrito para o título da fonte;
    o URL continua à vista. Uma entrada com outra forma fica como está."""
    title = r'<span>«(?:(?!<a\b|»</span>).)*»</span>|<em>(?:(?!<a\b|</em>).)*</em>'
    url = r'<a\s+href="([^"]*)">(https?://[^<]*)</a>'

    def entry(m):
        new, n = re.subn(rf'({title})((?:(?!<a\b).)*){url}', r'<a href="\3">\1</a>\2\4',
                         m.group(0), count=1, flags=re.S)
        if n:
            return new
        # sem título na bibliografia: a ligação fica no autor e no ano
        return re.sub(rf'(inline">)([^<]+)(\.\s+){url}', r'\1<a href="\4">\2</a>\3\5', new, count=1)
    return re.sub(r'<div\s+class="csl-right-inline">.*?</div>', entry, text, flags=re.S)


def repo_links(text):
    """As ligações dos capítulos a ../docs/ só existem no repositório."""
    return text.replace('href="../docs/', f'href="{REPO_URL}/blob/main/docs/')


def image_sizes(text, site):
    """width/height dos PNG locais, para o espaço ficar reservado."""
    def size(m):
        f = site / m.group(1)
        if "width=" in m.group(0) or not f.is_file():
            return m.group(0)
        w, h = struct.unpack(">II", f.read_bytes()[16:24])
        return m.group(0).replace("<img", f'<img width="{w}" height="{h}"', 1)
    return re.sub(r'<img\b[^>]*?\ssrc="([^":]+\.png)"[^>]*>', size, text)


def sitemap_xml(names, dates=None, base=BASE_URL):
    """Sem lastmod quando não se sabe a data verdadeira de cada página."""
    dates = dates or {}

    def mod(name):
        return f"<lastmod>{dates[name]}</lastmod>" if name in dates else ""
    urls = "".join(f"<url><loc>{htmllib.escape(page_url(n, base))}</loc>{mod(n)}</url>\n"
                   for n in sorted(names))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


def main(site):
    site = Path(site)
    index = site / "index.html"
    html = index.read_text(encoding="utf-8")
    items = toc_items(html)
    fallback = re.search(r'<meta name="description" content="([^"]*)"', html)
    pages = json.loads(PAGES_FILE.read_text(encoding="utf-8"))
    fallback = htmllib.unescape(fallback.group(1)) if fallback else SITE_NAME
    dates = page_dates()
    index.write_text(add_seo("index.html", home_toc(html, items, pages), fallback,
                             modified=dates.get("index.html")), encoding="utf-8")
    for page in site.glob("*.html"):
        if page.name == "index.html":
            continue
        text = page.read_text(encoding="utf-8")
        text = text.replace(PLACEHOLDER, sidebar(items, page.name))
        text = image_sizes(repo_links(plain_h1(text)), site)
        if page.name == "referências.html":
            text = link_titles(text)
        text = text.replace("<pre><code>", '<pre><code class="language-text">')
        # o pandoc esconde a legenda dos leitores de ecrã, mas ela tem ligações para as fontes
        text = text.replace('<figcaption aria-hidden="true">', "<figcaption>")
        title, desc = pages.get(page.name, (None, None))
        page.write_text(add_seo(page.name, text, fallback, title, desc, dates.get(page.name)), encoding="utf-8")
    # fora do sitemap: a página de erro e as três folhas de rosto das partes, só com o título
    names = [p.name for p in site.glob("*.html") if p.name != NOT_FOUND and not p.name.startswith("parte-")]
    (site / "sitemap.xml").write_text(sitemap_xml(names, dates), encoding="utf-8")
    (site / "robots.txt").write_text(f"User-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\nAllow: /\n\nSitemap: {BASE_URL}sitemap.xml\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
