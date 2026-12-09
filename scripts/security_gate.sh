#!/usr/bin/env bash
# Gate de seguridad del laboratorio M1: falla (exit 1) si existe algún hallazgo HIGH.
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p reports
.venv/bin/bandit -r tienda -q -f json -o reports/bandit.json
echo "== Resumen por severidad =="
jq -c '.results | group_by(.issue_severity) | map({sev: .[0].issue_severity, total: length})' reports/bandit.json
ALTOS=$(jq '[.results[] | select(.issue_severity=="HIGH")] | length' reports/bandit.json)
echo "Hallazgos de severidad ALTA: ${ALTOS}"
if [ "${ALTOS}" -gt 0 ]; then
  echo "GATE: FALLO -> se bloquea el avance"
  exit 1
fi
echo "GATE: OK -> sin hallazgos de severidad ALTA"
