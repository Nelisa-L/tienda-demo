#!/usr/bin/env bash
# Crea .venv e instala dependencias exactas (lockfile con hashes). Lo usan los jobs de CI.
set -euo pipefail
python -m venv .venv
.venv/bin/pip install --quiet --upgrade pip
.venv/bin/pip install --quiet --require-hashes -r requirements.txt -r requirements-dev.txt
