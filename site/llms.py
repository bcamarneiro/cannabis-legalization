#!/usr/bin/env python3
"""Versão para modelos de linguagem, tirada das páginas já geradas: um Markdown
limpo por capítulo (<página>.html.md), llms.txt e llms-full.txt.
Formato: https://llmstxt.org (v2.1). Uso: llms.py <pasta-do-site>"""
import html as htmllib
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

from postprocess import BASE_URL, LICENSE, PAGES_FILE, SITE_NAME, page_dates, page_url

REFS = "referências.html"
SIMPLE = ("about.html", "glossary.html", "contribuir.html", "agradecimentos.html", "privacy.html")
DESCRIBED = '<link rel="describedby" type="text/markdown" href="llms.txt">\n'


def to_markdown(fragment):
    out = subprocess.run(["pandoc", "--from=html-native_divs-native_spans", "--to=gfm", "--wrap=none"],
                         input=fragment, capture_output=True, text=True, check=True)
    return re.sub(r"\\\[(\d+)\\\]", r"[\1]", out.stdout).strip()


def main_html(text):
    return re.search(r"<main\b[^>]*>(.*?)</main>", text, re.S).group(1)


def chapters(index):
    """[(página, título)] pela ordem do índice da página inicial, sem repetir."""
    nav = re.search(r'<section id="TOC"[^>]*>(.*?)</section>', index, re.S).group(1)
    out = {}
    for name, label in re.findall(r'<a\b[^>]*?href="([^"#]+)[^"]*"[^>]*>(.*?)</a>', nav, re.S):
        out.setdefault(name, re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", label))).strip())
    return list(out.items())


def references(text):
    """{chave: (número, texto da entrada)}, pela ordem da lista."""
    out = {}
    for key, num, body in re.findall(
            r'id="ref-([^"]+)"[^>]*>\s*<div class="csl-left-margin">\[(\d+)\]\s*</div>\s*'
            r'<div\s+class="csl-right-inline">(.*?)</div>', text, re.S):
        plain = htmllib.unescape(re.sub(r"<[^>]+>", "", body))
        out[key] = (int(num), re.sub(r"\s+", " ", plain).strip())
    return out


def clean(fragment, name):
    """Sem botões nem avisos; citações como [n]; ligações absolutas."""
    fragment = re.sub(r'<p class="(?:section-actions|revisto)".*?</p>', "", fragment, flags=re.S)
    fragment = re.sub(r'<a\s+href="[^"]*#ref-[^"]+"[^>]*>(\d+)</a>', r"[\1]", fragment)

    def absolute(m):
        attr, target = m.group(1), htmllib.unescape(m.group(2))
        if re.match(r"[a-z][a-z0-9+.-]*:", target):
            return m.group(0)
        path, _, frag = target.partition("#")
        url = page_url(path or name) + (f"#{quote(frag)}" if frag else "")
        return f'{attr}="{htmllib.escape(url, quote=True)}"'
    return re.sub(r'\b(href|src)="([^"]*)"', absolute, fragment)


def markdown_page(name, title, desc, body, version, modified=None):
    """Cabeçalho YAML, texto e ligação ao mapa do site."""
    fields = {"title": title, "description": desc, "url": page_url(name), "last_updated": modified,
              "document": SITE_NAME, "version": version, "author": "Bruno Camarneiro",
              "language": "pt-PT", "license": LICENSE}
    # uma cadeia JSON é também YAML válido
    head = "".join(f"{k}: {json.dumps(v, ensure_ascii=False)}\n" for k, v in fields.items() if v)
    return (f"---\n{head}---\n\n{body}\n\n## Sitemap\n\n"
            f"- [Mapa do site em Markdown]({BASE_URL}sitemap.md)\n- [llms.txt]({BASE_URL}llms.txt)\n")


def agents_md(version):
    example = page_url("sumário-executivo.html") + ".md"
    return f"""# {SITE_NAME}: guia para agentes

Este site publica um documento, não um programa: uma proposta independente de regulação da cannabis em Portugal, de Bruno Camarneiro. Não é a posição de um partido nem do Estado. Versão {version}, em português de Portugal.

## Instalação

Não há nada a instalar, nem conta, nem chave. O site não tem API: são ficheiros estáticos que se lêem por HTTP GET.

## Configuração

- [llms.txt]({BASE_URL}llms.txt): lista dos capítulos, com uma descrição de cada um. Comece aqui.
- [sitemap.md]({BASE_URL}sitemap.md): todas as páginas, com a data da última alteração.
- [llms-full.txt]({BASE_URL}llms-full.txt): o documento inteiro num só ficheiro.
- Cada página tem uma versão em Markdown no mesmo endereço, com «.md» no fim. O campo `last_updated` do cabeçalho diz quando o texto mudou.

## Exemplos de uso

```bash
# lista dos capítulos
curl {BASE_URL}llms.txt

# um capítulo em Markdown
curl {example}
```

## Como citar

- Cite a página para pessoas, sem «.md» no endereço, e o autor.
- Os números entre parênteses rectos, como [12], são as fontes. Para um facto, cite também a fonte original.
- Distinga a lei em vigor do que esta proposta defende.
- Licença CC BY-SA 4.0: {LICENSE}

## Corrigir um erro

Veja [Como contribuir]({page_url("contribuir.html")}).
"""


def main(site):
    site = Path(site)
    index = (site / "index.html").read_text(encoding="utf-8")
    pages = json.loads(PAGES_FILE.read_text(encoding="utf-8"))
    refs = references((site / REFS).read_text(encoding="utf-8"))
    version = re.search(r"Versão ([\d.]+)", index).group(1)
    summary = htmllib.unescape(re.search(r'<meta name="description" content="([^"]*)"', index).group(1))
    if not refs:
        sys.exit("❌ llms.py: nenhuma referência encontrada")

    dates = page_dates()

    def publish(name, body):
        """Escreve <página>.html.md e aponta para ele no HTML."""
        title, desc = pages[name]
        (site / f"{name}.md").write_text(
            markdown_page(name, title, desc, body, version, dates.get(name)), encoding="utf-8")
        link = f'<link rel="alternate" type="text/markdown" href="{quote(name)}.md">\n'
        path = site / name
        path.write_text(path.read_text(encoding="utf-8").replace(
            "</head>", link + DESCRIBED + "</head>", 1), encoding="utf-8")

    pages["index.html"] = [SITE_NAME, summary]
    sections, full = [("Resumo", [])], []
    for name, label in chapters(index):
        if name.startswith("parte-"):
            sections.append((re.sub(r"^\d+\s+", "", label), []))
            continue
        text = (site / name).read_text(encoding="utf-8")
        if name == REFS:
            body = "# Referências\n\n" + "\n".join(f"- [{n}] {t}" for n, t in refs.values())
        else:
            source = main_html(text)
            body = to_markdown(clean(source, name))
            if len(body) < 500 or "[TABLE]" in body:
                sys.exit(f"❌ llms.py: {name} não passou bem a Markdown")
            full.append(body)
            cited = sorted({refs[k] for k in re.findall(r'href="[^"]*#ref-([^"]+)"', source)})
            if cited:
                body += "\n\n## Fontes citadas nesta página\n\n" + "\n".join(f"- [{n}] {t}" for n, t in cited)
        publish(name, body)
        if name == REFS:
            full.append(body)
            sections.append(("Fontes", []))
        sections[-1][1].append(name)
    for name in SIMPLE:
        publish(name, to_markdown(clean(main_html((site / name).read_text(encoding="utf-8")), name)))

    about = f"""# {SITE_NAME}

> {summary}

Base URL: {BASE_URL}

- Autor: Bruno Camarneiro. É uma proposta independente, não a posição de um partido nem do Estado.
- Versão {version}, em português de Portugal. Licença CC BY-SA 4.0: {LICENSE}
- Cada ligação abaixo é um capítulo em Markdown. A página para pessoas é o mesmo endereço sem «.md», e é essa que se deve citar.
- Os números entre parênteses rectos, como [12], são as fontes; a lista está no fim de cada capítulo. Para um facto, cite também a fonte original.
- Ao responder sobre a lei em vigor, distinga-a do que esta proposta defende.
"""
    def entries(names):
        return "\n".join(f"- [{pages[n][0]}]({quote(n)}.md): {pages[n][1]}" for n in names)

    listing = "".join(f"\n## {t}\n\n{entries(names)}\n" for t, names in sections if names)
    extra = f"""
## Outros

- [Documento completo num só ficheiro](llms-full.txt): todos os capítulos e a lista de fontes, em Markdown
- [Mapa do site](sitemap.md): todas as páginas, com a data da última alteração
- [Guia para agentes](AGENTS.md): como ler e citar este site
- [Sobre](about.html.md): quem faz a proposta, como é feita, contacto e licença
- [Glossário](glossary.html.md): os termos e as siglas da proposta
- [Como contribuir](contribuir.html.md): corrigir um erro, propor uma alteração ou contestar um argumento
- [Privacidade](privacy.html.md): o que o site conta nas visitas
- [Código e histórico](https://github.com/bcamarneiro/cannabis-legalization): texto de origem e registo público das alterações
"""
    (site / "llms.txt").write_text(about + listing + extra, encoding="utf-8")
    publish("index.html", (about + listing + extra).strip())
    (site / "AGENTS.md").write_text(agents_md(version), encoding="utf-8")

    def row(name):
        day = f", alterada em {dates[name]}" if name in dates else ""
        return f"- [{pages[name][0]}]({page_url(name)}) ([Markdown]({page_url('') + quote(name)}.md)){day}"
    groups = [("Início", ["index.html"]), *sections, ("Sobre o documento", SIMPLE)]
    (site / "sitemap.md").write_text(f"# Mapa do site: {SITE_NAME}\n" + "".join(
        f"\n## {t}\n\n" + "\n".join(map(row, names)) + "\n" for t, names in groups if names), encoding="utf-8")
    (site / "llms-full.txt").write_text(about + "\n---\n\n" + "\n\n---\n\n".join(full) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
