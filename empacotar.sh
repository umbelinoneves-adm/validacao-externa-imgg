#!/usr/bin/env bash
# Gera dist/validacao-externa-imgg-agentes.zip com o SKILL.md na raiz,
# formato exigido pelo Microsoft 365 Copilot e pelo Copilot Studio.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p dist
rm -f dist/validacao-externa-imgg-agentes.zip
(cd agentes/validacao-externa-imgg && zip -qr -X ../../dist/validacao-externa-imgg-agentes.zip SKILL.md references scripts)
echo "Gerado: dist/validacao-externa-imgg-agentes.zip"
