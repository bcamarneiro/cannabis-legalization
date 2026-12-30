#!/usr/bin/env bash
set -euo pipefail

source "$(dirname "${BASH_SOURCE[0]}")/common.sh"

SITE_DIR="$OUTPUT_DIR/site"
SITE_SRC="$PROJECT_DIR/site"
REPO="${GITHUB_REPOSITORY:-bcamarneiro/cannabis-legalization}"

gather_sources
require_pandoc 3

echo "🌐 Construindo o site em $SITE_DIR ..."

mkdir -p "$OUTPUT_DIR"
rm -rf "$SITE_DIR"
mkdir -p "$SITE_DIR"

make_temp_md
concat_chapters | sed 's/#heading=/#/' > "$TEMP_MD"

META_JSON="$OUTPUT_DIR/site-meta.json"
python3 "$COMMON_SCRIPT_DIR/heading_ids.py" meta --repo "$REPO" --out "$META_JSON"

# Chave pública do PostHog (EU), vinda do ambiente; sem ela não há contagem.
POSTHOG_ARGS=()
if [[ "${PUBLIC_POSTHOG_KEY:-}" =~ ^[A-Za-z0-9_]+$ ]]; then
    POSTHOG_ARGS=(--variable posthogkey="$PUBLIC_POSTHOG_KEY")
fi

ZIP="$OUTPUT_DIR/site.zip"
rm -f "$ZIP"
pandoc "$TEMP_MD" \
    --from="$PANDOC_FROM" \
    --to=chunkedhtml \
    --split-level=1 \
    --chunk-template="%i.html" \
    --output="$ZIP" \
    --template="$SITE_SRC/template.html" \
    --lua-filter="$SITE_SRC/section-actions.lua" \
    --metadata-file="$META_JSON" \
    --metadata-file="$SITE_SRC/revisores.json" \
    --variable lang=pt-PT \
    --variable version="$(tr -d '[:space:]' < "$PROJECT_DIR/VERSION")" \
    --variable builddate="$(date +%Y-%m-%d)" \
    ${POSTHOG_ARGS[@]+"${POSTHOG_ARGS[@]}"} \
    --resource-path=".:assets/diagrams" \
    --number-sections \
    --toc \
    --toc-depth=3 \
    --standalone \
    --citeproc \
    --csl="$CSL_FILE" \
    --metadata link-citations=true \
    --metadata description="Proposta aberta e independente de regulação da cannabis em Portugal — uso medicinal, cânhamo industrial e uso adulto. Com fontes, histórico público e auditoria." \
    --metadata abstract="Proposta de enquadramento legal e regulatório da cannabis em Portugal — uso medicinal, cânhamo industrial e uso adulto —, organizada em três pilares e três fases. É uma iniciativa aberta e independente de qualquer partido: cada afirmação tem fonte, o histórico é público e as posições oficiais dos partidos são registadas à parte. Navegue pelos capítulos no índice abaixo ou use a pesquisa no topo." \
    --metadata abstract-title="" \
    --bibliography="$BIB_FILE"

# Python em vez de unzip: o unzip do macOS estraga nomes de ficheiro com acentos (UTF-8).
python3 -c 'import sys, zipfile; zipfile.ZipFile(sys.argv[1]).extractall(sys.argv[2])' "$ZIP" "$SITE_DIR"
rm -f "$ZIP"
# Páginas simples (não são capítulos): mesmo modelo, sem barra lateral nem hero
for page in contribuir:"Como contribuir" agradecimentos:"Agradecimentos" glossary:"Glossário" about:"Sobre" privacy:"Privacidade" 404:"Página não encontrada"; do
    EXTRA=()
    if [[ "${page%%:*}" == 404 ]]; then EXTRA=(--variable notfound=1); fi
    pandoc "$SITE_SRC/${page%%:*}.md" --from=markdown --to=html5 --standalone \
        --template="$SITE_SRC/template.html" \
        --metadata title="${page#*:}" --metadata pagetitle="${page#*:}" \
        --variable pagina=1 --variable lang=pt-PT ${EXTRA[@]+"${EXTRA[@]}"} \
        --variable version="$(tr -d '[:space:]' < "$PROJECT_DIR/VERSION")" \
        --variable builddate="$(date +%Y-%m-%d)" ${POSTHOG_ARGS[@]+"${POSTHOG_ARGS[@]}"} \
        --metadata description="Como corrigir, propor ou contestar uma parte da proposta de regulação da cannabis." \
        --output="$SITE_DIR/${page%%:*}.html"
done
cp "$SITE_SRC/site.css" "$SITE_SRC/share.js" "$SITE_SRC/webmcp.js" "$SITE_SRC/favicon.svg" "$SITE_SRC/apple-touch-icon.png" "$SITE_SRC/og-image.png" "$SITE_DIR/"
# Antes do postprocess.py, que lê o tamanho das imagens
if [[ -d "$PROJECT_DIR/assets/diagrams" ]]; then
    mkdir -p "$SITE_DIR/assets/diagrams"
    cp "$PROJECT_DIR"/assets/diagrams/*.png "$SITE_DIR/assets/diagrams/" 2>/dev/null || true
fi
python3 "$SITE_SRC/postprocess.py" "$SITE_DIR"
python3 "$SITE_SRC/llms.py" "$SITE_DIR"
# Chave pública do IndexNow, com que se avisa o Bing e outros motores de páginas novas
cp "$SITE_SRC/indexnow.txt" "$SITE_DIR/$(cat "$SITE_SRC/indexnow.txt").txt"

# A nota da Fase 1 fica também no site, num endereço curto que abre no navegador
if [[ -f "$PROJECT_DIR/docs/nota-fase1.pdf" ]]; then
    cp "$PROJECT_DIR/docs/nota-fase1.pdf" "$SITE_DIR/nota-fase1.pdf"
fi

if [[ "${SKIP_PAGEFIND:-0}" != "1" ]]; then
    npx -y pagefind@1 --site "$SITE_DIR"
fi

echo "✅ Site gerado: $SITE_DIR ($(find "$SITE_DIR" -maxdepth 1 -name '*.html' | wc -l | tr -d ' ') páginas)"
