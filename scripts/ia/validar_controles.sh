#!/usr/bin/env bash
# Los 5 controles de validación del M4; la salida queda en auditoria/validacion.txt
set -uo pipefail
{
echo "pytest: $(.venv/bin/pytest -q 2>&1 | tail -1)"
if .venv/bin/bandit -q -r tienda --severity-level high >/dev/null 2>&1; then echo "bandit-gate: GATE: OK -> sin hallazgos ALTA"; else echo "bandit-gate: FALLA (hallazgos ALTA)"; fi
echo "semgrep: $(.venv/bin/semgrep scan --config .semgrep/tienda.yml --metrics=off --disable-version-check tienda 2>&1 | grep -o 'Ran .*findings\.' | head -1)"
echo "pip-audit: $(.venv/bin/pip-audit -r requirements.txt --no-deps --disable-pip 2>&1 | tail -1)"
if ./bin/trivy config --quiet --severity HIGH,CRITICAL --exit-code 1 --skip-dirs .venv,bin,reports,auditoria . >/dev/null 2>&1; then echo "trivy-dockerfile: sin hallazgos HIGH/CRITICAL"; else echo "trivy-dockerfile: FALLA"; fi
} | tee auditoria/validacion.txt
