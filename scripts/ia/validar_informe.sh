#!/usr/bin/env bash
# Verifica las 8 secciones, que no queden PENDIENTE y que los SHA-256 coincidan con los reportes originales.
set -uo pipefail
INF="${1:-auditoria/auditoria-ia.md}"
fallas=0
while IFS='|' read -r patron nombre; do
  if grep -Eqi "^## .*${patron}" "$INF"; then echo "[OK] $nombre"; else echo "[FALTA] $nombre"; fallas=$((fallas+1)); fi
done <<'LISTA'
Resumen ejecutivo|Resumen ejecutivo
Alcance y m.{1,2}todo|Alcance y metodo
Hallazgos priorizados|Hallazgos priorizados
Validaci.{1,2}n de las correcciones|Validacion de las correcciones
Riesgo residual|Riesgo residual
Limitaciones del uso de IA|Limitaciones del uso de IA
Aprobaci.{1,2}n|Aprobacion
Trazabilidad|Trazabilidad
LISTA
if grep -n "PENDIENTE" "$INF"; then echo "[FALLA] quedan marcadores PENDIENTE"; fallas=$((fallas+1)); fi
for h in $(cd auditoria/entrada && sha256sum bandit.json semgrep.sarif pip-audit.json trivy-config.sarif | cut -d' ' -f1); do
  grep -q "$h" "$INF" || { echo "[FALLA] SHA-256 no coincide: $h"; fallas=$((fallas+1)); }
done
if [ "$fallas" -eq 0 ]; then echo "exit code: 0"; exit 0; fi
echo "exit code: 1 ($fallas fallas)"; exit 1
