#!/usr/bin/env bash
# Descarga Gitleaks y Trivy verificando su SHA-256. Lo usan los jobs de CI.
set -euo pipefail
GL=8.21.2
TV=0.69.3
mkdir -p bin && cd bin
curl -fsSLO "https://github.com/gitleaks/gitleaks/releases/download/v${GL}/gitleaks_${GL}_linux_x64.tar.gz"
curl -fsSLO "https://github.com/gitleaks/gitleaks/releases/download/v${GL}/gitleaks_${GL}_checksums.txt"
sha256sum --ignore-missing -c "gitleaks_${GL}_checksums.txt"
tar -xzf "gitleaks_${GL}_linux_x64.tar.gz" gitleaks
curl -fsSLO "https://github.com/aquasecurity/trivy/releases/download/v${TV}/trivy_${TV}_Linux-64bit.tar.gz"
curl -fsSLO "https://github.com/aquasecurity/trivy/releases/download/v${TV}/trivy_${TV}_checksums.txt"
sha256sum --ignore-missing -c "trivy_${TV}_checksums.txt"
tar -xzf "trivy_${TV}_Linux-64bit.tar.gz" trivy
rm -f ./*.tar.gz ./*_checksums.txt
./gitleaks version
./trivy --version
