#!/usr/bin/env bash
# Actualización controlada de UNA dependencia: ./scripts/actualizar_dependencias.sh flask
set -euo pipefail
cd "$(dirname "$0")/.."
PAQ="${1:?uso: $0 <paquete>}"
cp requirements.txt /tmp/requirements.antes
.venv/bin/pip-compile --quiet --generate-hashes --strip-extras --upgrade-package "$PAQ" requirements.in -o requirements.txt
echo "== Cambios en el lockfile =="
diff -u /tmp/requirements.antes requirements.txt | grep -E '^[+-][^+-]' | grep -v -- '--hash' || echo "(sin cambios de versión)"
.venv/bin/pip install --quiet --require-hashes -r requirements.txt
.venv/bin/pip-audit -r requirements.txt --no-deps --disable-pip
.venv/bin/pytest -q
./scripts/security_gate.sh
