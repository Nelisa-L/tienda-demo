#!/usr/bin/env bash
# Genera los 4 reportes crudos del M4 en auditoria/entrada/ (no se versionan).
set -uo pipefail
E=auditoria/entrada
mkdir -p "$E"
.venv/bin/bandit -q -r tienda -f json -o "$E/bandit.json"
.venv/bin/semgrep scan --quiet --config .semgrep/tienda.yml --metrics=off --disable-version-check --sarif --output "$E/semgrep.sarif" tienda
.venv/bin/pip-audit -r requirements.txt --no-deps --disable-pip -f json -o "$E/pip-audit.json"
./bin/trivy config --quiet --severity HIGH,CRITICAL --skip-dirs .venv,bin,reports,auditoria --format sarif --output "$E/trivy-config.sarif" .
ls -la "$E"
