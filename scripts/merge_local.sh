#!/usr/bin/env bash
# Simula el botón "Merge" de un Pull Request aprobado (solo laboratorio).
set -euo pipefail
RAMA="${1:?uso: $0 <rama>}"
REMOTO="$HOME/devsecops-lab/remoto.git"
git push -u origin "$RAMA"
git --git-dir="$REMOTO" update-ref refs/heads/main "refs/heads/$RAMA"
git switch main
git pull --ff-only
git branch -d "$RAMA"
