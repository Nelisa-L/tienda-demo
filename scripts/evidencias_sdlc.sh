#!/usr/bin/env bash
# Verifica que cada fase del SDLC seguro deja su evidencia.
cd "$(dirname "$0")/.."
faltan=0
verificar() {
  if [ -e "$2" ]; then echo "[OK]    $1 -> $2"; else echo "[FALTA] $1 -> $2"; faltan=$((faltan+1)); fi
}
verificar "Requisitos     " docs/requisitos-seguridad.md
verificar "Diseño         " docs/modelo-amenazas.md
verificar "Implementación " scripts/security_gate.sh
verificar "Verificación   " tests/test_seguridad.py
verificar "Operación      " gobernanza/postmortem-sin-culpa.md
echo "Evidencias faltantes: ${faltan}"
[ "${faltan}" -eq 0 ]
