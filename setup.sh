#!/usr/bin/env bash
set -euo pipefail
SUDO=""
if [ "$(id -u)" -ne 0 ]; then SUDO="sudo"; fi
$SUDO apt-get update -y
$SUDO apt-get install -y git python3 python3-venv python3-pip jq tree curl
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install --require-hashes -r requirements.txt -r requirements-dev.txt
echo "SETUP COMPLETO"
