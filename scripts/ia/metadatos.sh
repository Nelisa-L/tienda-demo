#!/usr/bin/env bash
# Registra commit, fecha UTC, versiones de las 5 herramientas y SHA-256 de los reportes originales.
set -euo pipefail
{
echo "commit_auditado: $(cat auditoria/commit_auditado.txt)"
echo "commit_remediacion: $(git rev-parse --short HEAD)"
echo "fecha_utc: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "bandit: $(.venv/bin/bandit --version 2>&1 | head -1)"
echo "semgrep: $(.venv/bin/semgrep --version 2>/dev/null | tail -1)"
echo "pip-audit: $(.venv/bin/pip-audit --version 2>&1)"
echo "trivy: $(./bin/trivy --version 2>&1 | head -1)"
echo "gitleaks: $(./bin/gitleaks version 2>&1)"
echo "sha256 de los reportes originales (auditoria/entrada):"
(cd auditoria/entrada && sha256sum bandit.json semgrep.sarif pip-audit.json trivy-config.sarif)
} | tee auditoria/metadatos.txt
