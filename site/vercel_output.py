"""Prepara o site já construído para o Vercel (Build Output API v3).

Acrescenta o que o GitHub Pages não deixa configurar: o cabeçalho Link e a versão
em Markdown para quem a pede com Accept: text/markdown. Com a contagem de visitas ligada,
conta também os agentes de IA e motores de busca que se identificam (site/agentes.js).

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
SEM_PAGINA = f"""# Página não encontrada

O endereço pedido não existe neste site. Pode continuar por aqui:

- [Lista dos capítulos]({BASE_URL}llms.txt)
- [Mapa do site]({BASE_URL}sitemap.md)
- [Página inicial]({BASE_URL})
"""
# Endereços curtos que as pessoas e os agentes experimentam
CURTOS = {"about": "about.html", "privacy": "privacy.html"}
LINK = ('</llms.txt>; rel="describedby"; type="text/markdown", '
        '</sitemap.xml>; rel="sitemap"; type="application/xml"')

AGENTES_JS = Path(__file__).with_name("agentes.js")
# Só estes pedidos passam pela função; quem lê o site não espera por ela
NOMES = ("GPTBot|ClaudeBot|OAI-SearchBot|Claude-SearchBot|PerplexityBot|Googlebot|[Bb]ingbot"
         "|ChatGPT-User|Claude-User|Perplexity-User")
CONTA_AGENTES = {
    "src": r"^/(?!.*\.(?:avif|gif|jpe?g|png|svg|webp|ico|woff2?|css|js|json)$).*$",
    "has": [{"type": "header", "key": "user-agent", "value": f".*(?:{NOMES}).*"}],
    "middlewarePath": "_middleware", "continue": True}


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
    out += [{"src": f"^/{short}/?$", "status": 308, "headers": {"Location": f"/{name}"}}
            for short, name in CURTOS.items() if name in names]
    for name in sorted(names):
        if name == "index.html":
            src, file, url = r"(?:index\.html)?", r"index(?:\.html)?", BASE_URL
        else:
            # o caminho pode chegar codificado ou não
            forms = dict.fromkeys([re.escape(quote(name)), re.escape(name)])
            src = file = f"(?:{'|'.join(forms)})"
            url = BASE_URL + quote(name)
        out += page_routes(src, file, f"/{quote(name)}.md", url)
    return out + [
        {"src": r"^/index\.md$", "dest": "/index.html.md"},
        {"src": r"^/.*\.md$", "headers": MARKDOWN, "continue": True},
        {"handle": "filesystem"},
        {"src": r"^/.*\.md$", "status": 404, "dest": "/404.md", "headers": MARKDOWN},
        {"src": "/.*", "has": [PEDE_MARKDOWN], "status": 404, "dest": "/404.md",
         "headers": {**MARKDOWN, "Vary": "Accept"}},
        {"src": "/.*", "status": 404, "dest": "/404.html", "headers": {"Vary": "Accept"}},
    ]


def funcao(pasta, chave, site):
    """Escreve a função que conta os agentes, com a chave pública e a lista de páginas."""
    paginas = sorted(p.name for p in site.iterdir() if p.suffix in (".html", ".md", ".txt", ".xml", ".pdf"))
    js = AGENTES_JS.read_text(encoding="utf-8")
    js = js.replace("__CHAVE__", chave).replace("__PAGINAS__", json.dumps(paginas, ensure_ascii=False))
    pasta.mkdir(parents=True)
    (pasta / "index.js").write_text(js, encoding="utf-8")
    (pasta / ".vc-config.json").write_text(json.dumps(
        {"runtime": "edge", "deploymentTarget": "v8-worker", "entrypoint": "index.js"}), encoding="utf-8")


def main(site, out):
    site, out = Path(site), Path(out)
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(site, out / "static")
    chave = re.search(r'posthog\.init\("(\w+)"', (site / "index.html").read_text(encoding="utf-8"))
    (out / "static" / "404.md").write_text(SEM_PAGINA, encoding="utf-8")
    names = [p.name[:-3] for p in site.glob("*.html.md")]
    regras = routes(names)
    if chave:
        funcao(out / "functions" / "_middleware.func", chave[1], site)
        regras.insert(1, CONTA_AGENTES)  # a seguir ao www, que encaminha para o domínio
    config = {"version": 3, "routes": regras}
    (out / "config.json").write_text(json.dumps(config, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(*sys.argv[1:3])
