#!/usr/bin/env bash
# Gera docs/nota-fase1.pdf a partir de docs/nota-fase1.md (pandoc -> HTML -> Chrome sem janela).
# O PDF fica no repositório: o site copia-o tal como está (scripts/build-site.sh).
# Uso: bash scripts/build-nota.sh        (CHROME=/caminho/para/chrome para escolher o browser)
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

CHROME="${CHROME:-}"
for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" google-chrome chromium chromium-browser; do
    [[ -n "$CHROME" ]] && break
    if [[ -x "$c" ]] || command -v "$c" >/dev/null 2>&1; then CHROME="$c"; fi
done
[[ -n "$CHROME" ]] || { echo "build-nota: não encontrei o Chrome; indica-o em CHROME=" >&2; exit 1; }

cat > "$TMP/estilo.html" <<'EOF'
<style>
@page { size: A4; margin: 14mm 16mm; }
html { font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-size: 9.3pt; line-height: 1.43; color: #111; }
body { margin: 0; max-width: none; padding: 0; hyphens: manual; -webkit-hyphens: manual; }
h1 { font-size: 14.7pt; margin: 0 0 6pt 0; line-height: 1.25; }
h2 { font-size: 11.3pt; margin: 12pt 0 5pt 0; line-height: 1.3; }
p { margin: 0 0 6pt 0; }
ul, ol { margin: 0 0 6pt 0; padding-left: 16pt; }
li { margin: 0 0 4pt 0; }
li p { margin: 0; }
a { color: #1a5eb4; text-decoration: none; }
table { width: auto; border-collapse: collapse; margin: 4pt 0 5pt 0; }
th, td { border: 0.5pt solid #ccc; padding: 2pt 6pt; }
hr { border: 0; border-top: 0.5pt solid #999; margin: 8pt 0 6pt 0; }
</style>
EOF

pandoc "$DIR/docs/nota-fase1.md" -f markdown -t html5 -s --columns=200 \
    --metadata pagetitle="Nota Fase 1" --metadata lang=pt-PT \
    -H "$TMP/estilo.html" -o "$TMP/nota.html"
"$CHROME" --headless --disable-gpu --no-pdf-header-footer \
    --print-to-pdf="$TMP/nota.pdf" "file://$TMP/nota.html" >/dev/null 2>&1
[[ -s "$TMP/nota.pdf" ]] || { echo "build-nota: o Chrome não gerou o PDF" >&2; exit 1; }
cp "$TMP/nota.pdf" "$DIR/docs/nota-fase1.pdf"

# A nota é de duas páginas; avisa se deixar de caber.
if command -v pdfinfo >/dev/null 2>&1; then
    paginas="$(pdfinfo "$DIR/docs/nota-fase1.pdf" | awk '/^Pages:/ {print $2}')"
    echo "docs/nota-fase1.pdf: $paginas página(s)"
    [[ "$paginas" == "2" ]] || { echo "build-nota: a nota devia ter 2 páginas" >&2; exit 1; }
fi
