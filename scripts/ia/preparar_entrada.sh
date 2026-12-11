#!/usr/bin/env bash
# Condensa los reportes crudos, añade evidencia de uso (grep), sanitiza y verifica con Gitleaks.
set -euo pipefail
E=auditoria/entrada
S=auditoria/para_ia
SAN="python3 scripts/ia/sanitizar.py"
for f in bandit.json semgrep.sarif pip-audit.json trivy-config.sarif; do
  [ -s "$E/$f" ] || { echo "FALTA $E/$f: ejecuta scripts/ia/generar_reportes.sh"; exit 1; }
done
rm -rf "$S"; mkdir -p "$S"

jq '[.results[] | {id: .test_id, severidad: .issue_severity, archivo: .filename, linea: .line_number}]' \
  "$E/bandit.json" | $SAN > "$S/bandit.json"
jq '[.runs[].results[] | {regla: .ruleId, nivel: .level, archivo: .locations[0].physicalLocation.artifactLocation.uri, linea: .locations[0].physicalLocation.region.startLine}]' \
  "$E/semgrep.sarif" | $SAN > "$S/semgrep.json"
jq '[.runs[] | ((.tool.driver.rules // []) | map({(.id): .shortDescription.text}) | add // {}) as $r | .results[] | {id: .ruleId, nivel: .level, titulo: $r[.ruleId], linea: .locations[0].physicalLocation.region.startLine}]' \
  "$E/trivy-config.sarif" | $SAN > "$S/trivy.json"
jq '[.dependencies[] | select((.vulns|length)>0) | {nombre: .name, version, total_vulns: (.vulns|length), ejemplos: [.vulns[:3][] | {id, alias: .aliases, corregida_en: .fix_versions}]}]' \
  "$E/pip-audit.json" | $SAN > "$S/dependencias.json"

{
  echo "=== tienda/diagnostico.py ==="; cat tienda/diagnostico.py; echo
  echo "=== ¿Quién llama a diagnostico/resolver? (grep en tienda/) ==="
  grep -rn -e "diagnostico" -e "resolver(" tienda --include='*.py' | grep -v "^tienda/diagnostico.py" || echo "(0 coincidencias)"
  echo; echo "=== ¿Se importa django en tienda/? ==="
  grep -rn -i "django" tienda --include='*.py' || echo "(0 imports)"
  echo; echo "=== Dockerfile ==="; cat Dockerfile
} | $SAN > "$S/codigo.txt"

./bin/gitleaks dir "$S" --no-banner --redact
echo "Paquete listo en $S: REVISIÓN VISUAL HUMANA OBLIGATORIA antes de pegar en la IA"
ls -la "$S"
