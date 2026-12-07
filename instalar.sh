#!/usr/bin/env bash
# Instala a skill /site-cinematografico no Claude Code (para todos os projetos).
# Uso: bash instalar.sh            -> ~/.claude/skills/site-cinematografico
#      bash instalar.sh --projeto  -> ./.claude/skills/site-cinematografico (só este projeto)
set -euo pipefail

ORIGEM="$(cd "$(dirname "$0")" && pwd)/skills/site-cinematografico"
if [[ "${1:-}" == "--projeto" ]]; then
  DESTINO="./.claude/skills/site-cinematografico"
else
  DESTINO="$HOME/.claude/skills/site-cinematografico"
fi

[[ -f "$ORIGEM/SKILL.md" ]] || { echo "❌ Não achei skills/site-cinematografico/SKILL.md. Rode a partir do repositório clonado."; exit 1; }

mkdir -p "$DESTINO"
cp "$ORIGEM/SKILL.md" "$DESTINO/SKILL.md"
echo "✅ Skill instalada em $DESTINO"
echo "   Abra o Claude Code no seu projeto e digite: /site-cinematografico"
