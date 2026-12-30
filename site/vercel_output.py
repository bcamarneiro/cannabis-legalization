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
LINK = ('</llms.txt>; rel="describedby"; type="text/markdown", '
        '</sitemap.xml>; rel="sitemap"; type="application/xml"')


def page_routes(src, md):
    link = f'<{md}>; rel="alternate"; type="text/markdown", {LINK}'
    return [
        {"src": src, "headers": {"Vary": "Accept", "Link": link}, "continue": True},
        {"src": src, "has": [PEDE_MARKDOWN], "dest": md, "headers": MARKDOWN},
    ]


def routes(names):
    """names: páginas .html que têm uma versão .html.md ao lado."""
    out = [{"src": "^/(.*)$",
            "has": [{"type": "host", "value": "www.cannabisregulada.pt"}],
            "status": 308, "headers": {"Location": "https://cannabisregulada.pt/$1"}}]
    for name in sorted(names):
        if name == "index.html":
            src = r"^/(?:index\.html)?$"
        else:
            # o caminho pode chegar codificado ou não
            forms = dict.fromkeys([re.escape(quote(name)), re.escape(name)])
            src = f"^/(?:{'|'.join(forms)})$"
        out += page_routes(src, f"/{quote(name)}.md")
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
