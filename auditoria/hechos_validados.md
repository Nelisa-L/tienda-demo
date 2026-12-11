# Hechos validados por humano (M4)

Commit auditado: 750c59a. Commit de remediacion: 585df11.

| ID | Hallazgo | Veredicto | Severidad | Evidencia | Correccion | Estado |
|----|----------|-----------|-----------|-----------|------------|--------|
| H-01 | shell=True en resolver() de tienda/diagnostico.py (Bandit B602 + Semgrep) | REAL (latente) | Alta | grep: 0 llamadas en tienda/ | ipaddress + lista sin shell; 2 pruebas test-first | Corregido |
| H-02 | Dockerfile sin USER (Trivy DS-0002) | REAL | Alta | el contenedor corria como root | useradd -r + USER appuser; se descarto el chown -R propuesto por la IA | Corregido |
| H-03 | django 2.2.0 en lockfile (pip-audit: 73 vulnerabilidades) | REAL sin uso | Media | grep: 0 imports en tienda/ | eliminado de requirements.in (decision humana) | Corregido |
| H-04 | Bandit B404/B603: subprocess con lista sin shell | RIESGO ACEPTABLE | Baja | web.py usa lista sin shell (R-07) | ninguna | Aceptado |
