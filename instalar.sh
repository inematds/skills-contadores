#!/usr/bin/env bash
# Copia as skills para o Claude Code (padrão) ou Codex. Não sobrescreve sem --forcar.
set -euo pipefail
destino="$HOME/.claude/skills"; forcar=0
for a in "$@"; do case "$a" in
  --codex) destino="$HOME/.agents/skills";;
  --projeto=*) destino="${a#*=}/.claude/skills";;
  --forcar) forcar=1;;
  *) echo "uso: instalar.sh [--codex | --projeto=PASTA] [--forcar]" >&2; exit 2;;
esac; done
origem="$(cd "$(dirname "$0")" && pwd)/skills"
mkdir -p "$destino"
for s in "$origem"/*/; do
  nome="$(basename "$s")"
  if [ -e "$destino/$nome" ] && [ "$forcar" = 0 ]; then echo "pulei (já existe): $nome"; continue; fi
  rm -rf "${destino:?}/$nome"; cp -r "$s" "$destino/$nome"; find "$destino/$nome" -name __pycache__ -prune -exec rm -rf {} +; echo "instalei: $nome"
done
