#!/usr/bin/env bash
ok=0; fail=0
check() {
  if "$@" >/dev/null 2>&1; then echo "[OK]    $*"; ok=$((ok+1)); else echo "[FALLA] $*"; fail=$((fail+1)); fi
}
check git --version
check python3 --version
check jq --version
check tree --version
check .venv/bin/bandit --version
check .venv/bin/pytest --version
check .venv/bin/python -c "import flask"
echo "--- Resultado: ${ok} OK / ${fail} FALLAS ---"
[ "${fail}" -eq 0 ]
