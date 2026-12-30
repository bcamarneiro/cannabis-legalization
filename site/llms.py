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

from postprocess import BASE_URL, PAGES_FILE, SITE_NAME, page_url

REFS = "referências.html"
LICENSE = "https://creativecommons.org/licenses/by-sa/4.0/"


def to_markdown(fragment):
    out = subprocess.run(["pandoc", "--from=html-native_divs-native_spans", "--to=gfm", "--wrap=none"],
                         input=fragment, capture_output=True, text=True, check=True)
    return re.sub(r"\\\[(\d+)\\\]", r"[\1]", out.stdout).strip()


def main_html(text):
    return re.search(r"<main\b[^>]*>(.*?)</main>", text, re.S).group(1)


def chapters(index):
    """[(página, título)] pela ordem do índice da página inicial, sem repetir."""
    nav = re.search(r'<nav id="TOC"[^>]*>(.*?)</nav>', index, re.S).group(1)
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


def main(site):
    site = Path(site)
    index = (site / "index.html").read_text(encoding="utf-8")
    pages = json.loads(PAGES_FILE.read_text(encoding="utf-8"))
    refs = references((site / REFS).read_text(encoding="utf-8"))
    version = re.search(r"Versão ([\d.]+)", index).group(1)
    summary = htmllib.unescape(re.search(r'<meta name="description" content="([^"]*)"', index).group(1))
    if not refs:
        sys.exit("❌ llms.py: nenhuma referência encontrada")

    sections, full = [("Resumo", [])], []
    for name, label in chapters(index):
        if name.startswith("parte-"):
            sections.append((re.sub(r"^\d+\s+", "", label), []))
            continue
        path = site / name
        text = path.read_text(encoding="utf-8")
        title, desc = pages[name]
        head = (f"Página: {page_url(name)}\nDocumento: {SITE_NAME}, versão {version}, de Bruno Camarneiro\n"
                f"Licença: CC BY-SA 4.0 ({LICENSE})\n")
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
        heading, _, rest = body.partition("\n")
        (site / f"{name}.md").write_text(f"{heading}\n\n{head}{rest}\n", encoding="utf-8")
        if name == REFS:
            full.append(body)
            sections.append(("Fontes", []))
        sections[-1][1].append(f"- [{title}]({quote(name)}.md): {desc}")
        links = (f'<link rel="alternate" type="text/markdown" href="{quote(name)}.md">\n'
                 '<link rel="describedby" type="text/markdown" href="llms.txt">\n</head>')
        path.write_text(text.replace("</head>", links, 1), encoding="utf-8")

    (site / "index.html").write_text(index.replace(
        "</head>", '<link rel="describedby" type="text/markdown" href="llms.txt">\n</head>', 1), encoding="utf-8")

    about = f"""# {SITE_NAME}

> {summary}

Base URL: {BASE_URL}

- Autor: Bruno Camarneiro. É uma proposta independente, não a posição de um partido nem do Estado.
- Versão {version}, em português de Portugal. Licença CC BY-SA 4.0: {LICENSE}
- Cada ligação abaixo é um capítulo em Markdown. A página para pessoas é o mesmo endereço sem «.md», e é essa que se deve citar.
- Os números entre parênteses rectos, como [12], são as fontes; a lista está no fim de cada capítulo. Para um facto, cite também a fonte original.
- Ao responder sobre a lei em vigor, distinga-a do que esta proposta defende.
"""
    listing = "".join(f"\n## {t}\n\n" + "\n".join(rows) + "\n" for t, rows in sections if rows)
    extra = f"""
## Outros

- [Documento completo num só ficheiro](llms-full.txt): todos os capítulos e a lista de fontes, em Markdown
- [Como contribuir](contribuir.html): corrigir um erro, propor uma alteração ou contestar um argumento
- [Código e histórico](https://github.com/bcamarneiro/cannabis-legalization): texto de origem e registo público das alterações
"""
    (site / "llms.txt").write_text(about + listing + extra, encoding="utf-8")
    (site / "llms-full.txt").write_text(about + "\n---\n\n" + "\n\n---\n\n".join(full) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
