#!/bin/bash
# Enlaza ~/.claude/skills/<skill> → <este repo>/skills/<skill>. Idempotente; lo que estorbe va a un respaldo, nunca se borra.
set -euo pipefail
REPO="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/.claude/skills"
RESPALDO="$DEST/.respaldo-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$DEST"
for d in "$REPO"/*/; do
  s="$(basename "$d")"; [ -f "$d/SKILL.md" ] || continue
  if [ -L "$DEST/$s" ] && [ "$(readlink "$DEST/$s")" = "${d%/}" ]; then echo "ok: $s"; continue; fi
  if [ -e "$DEST/$s" ] || [ -L "$DEST/$s" ]; then mkdir -p "$RESPALDO"; mv "$DEST/$s" "$RESPALDO/"; echo "respaldo: $s → $RESPALDO/"; fi
  ln -s "${d%/}" "$DEST/$s"; echo "enlazada: $s"
done
