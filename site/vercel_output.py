"""Prepara o site já construído para o Vercel (Build Output API v3).

Acrescenta o que o GitHub Pages não deixa configurar: o cabeçalho Link e a versão
em Markdown para quem a pede com Accept: text/markdown.

Uso: python3 site/vercel_output.py output/site output/vercel
"""
import json
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

MARKDOWN = {"Content-Type": "text/markdown; charset=utf-8"}
PEDE_MARKDOWN = {"type": "header", "key": "accept", "value": ".*text/markdown.*"}
BASE_URL = "https://cannabisregulada.pt/"
LINK = ('</llms.txt>; rel="describedby"; type="text/markdown", '
        '</sitemap.xml>; rel="sitemap"; type="application/xml"')


def page_routes(src, file, md, url):
    """src: padrão da página e file: do ficheiro, sem limites; md: o Markdown; url: o canónico."""
    markdown = {**MARKDOWN, "Link": f'<{url}>; rel="canonical", {LINK}'}
    link = f'<{md}>; rel="alternate"; type="text/markdown", {LINK}'
    return [
        {"src": f"^/{src}$", "headers": {"Vary": "Accept", "Link": link}, "continue": True},
        {"src": f"^/{src}$", "has": [PEDE_MARKDOWN], "dest": md, "headers": markdown},
        {"src": f"^/{file}\\.md$", "headers": markdown, "continue": True},
    ]


def routes(names):
    """names: páginas .html que têm uma versão .html.md ao lado."""
    out = [{"src": "^/(.*)$",
            "has": [{"type": "host", "value": "www.cannabisregulada.pt"}],
            "status": 308, "headers": {"Location": f"{BASE_URL}$1"}}]
    for name in sorted(names):
        if name == "index.html":
            src, file, url = r"(?:index\.html)?", r"index\.html", BASE_URL
        else:
            # o caminho pode chegar codificado ou não
            forms = dict.fromkeys([re.escape(quote(name)), re.escape(name)])
            src = file = f"(?:{'|'.join(forms)})"
            url = BASE_URL + quote(name)
        out += page_routes(src, file, f"/{quote(name)}.md", url)
    return out + [
        {"src": r"^/.*\.md$", "headers": MARKDOWN, "continue": True},
        {"handle": "filesystem"},
        {"src": "/.*", "status": 404, "dest": "/404.html"},
    ]


def main(site, out):
    site, out = Path(site), Path(out)
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(site, out / "static")
    names = [p.name[:-3] for p in site.glob("*.html.md")]
    config = {"version": 3, "routes": routes(names)}
    (out / "config.json").write_text(json.dumps(config, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:3])
