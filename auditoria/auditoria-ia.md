# Informe de auditoria asistida por IA - tienda

## 1. Resumen ejecutivo
La revision encontro tres problemas reales en la aplicacion tienda y un uso aceptable ya controlado.
Dos eran graves: una funcion que podia permitir ejecutar ordenes no autorizadas y un contenedor con privilegios maximos.
El tercero era un componente antiguo y vulnerable que la aplicacion ni siquiera usaba.
Los tres quedaron corregidos y comprobados con cinco controles automaticos, todos en verde.
Se recomienda aprobar los cambios y mantener los controles en el pipeline para evitar que reaparezcan.

## 2. Alcance y metodo
- Se analizo el commit 750c59a con Bandit, Semgrep, pip-audit y Trivy; la remediacion esta en el commit 585df11.
- A la IA solo se le enviaron reportes condensados y fragmentos minimos de codigo, sanitizados y verificados con Gitleaks.
- NO se enviaron: el repositorio completo, secretos, datos personales, IPs internas ni rutas locales.
- Cada veredicto de la IA fue verificado por un humano con grep y jq antes de aceptarlo.

## 3. Hallazgos priorizados
| ID | Hallazgo | Severidad | Veredicto | Estado |
|----|----------|-----------|-----------|--------|
| H-01 | shell=True en resolver() de tienda/diagnostico.py (Bandit B602 + Semgrep) | Alta | REAL (latente) | Corregido |
| H-02 | Dockerfile sin USER (Trivy DS-0002) | Alta | REAL | Corregido |
| H-03 | django 2.2.0 en lockfile (pip-audit: 73 vulnerabilidades) | Media | REAL sin uso | Corregido |
| H-04 | Bandit B404/B603: subprocess con lista sin shell | Baja | RIESGO ACEPTABLE | Aceptado |

## 4. Validacion de las correcciones
| Control | Resultado |
|---------|-----------|
| pytest | 10 passed (2 pruebas test-first nuevas + 8 previas) |
| bandit-gate | GATE: OK, sin hallazgos de severidad alta |
| semgrep | Ran 2 rules on 3 files: 0 findings |
| pip-audit | No known vulnerabilities found |
| trivy-dockerfile | Sin hallazgos HIGH/CRITICAL |

## 5. Riesgo residual
- H-04 / R-07: uso de subprocess con lista de argumentos y sin shell en web.py. Se acepta por estar controlado y documentado.
- Responsable del riesgo aceptado: Nelly Lara

## 6. Limitaciones del uso de IA
- La IA redacto el triage, propuso los parches y redacto este informe; un humano verifico todo antes de aceptarlo.
- El parche propuesto por la IA para el Dockerfile incluia un chown -R innecesario que el humano descarto.
- La eliminacion de django fue una decision humana, no de la IA.
- Las versiones y huellas SHA-256 de la seccion de trazabilidad se generan por script, no por la IA.

## 7. Aprobacion
| Rol | Nombre | Fecha | Firma |
|-----|--------|-------|-------|
| Auditor | Nelly Lara | 2026-12-11 | Commit firmado con SSH |
| Responsable | Nelly Lara | 2026-12-11 | Commit firmado con SSH |

## 8. Trazabilidad
```
commit_auditado: 750c59a
commit_remediacion: 585df11
fecha_utc: 2026-12-11T17:51:18Z
bandit: bandit 1.9.4
semgrep: 1.90.0
pip-audit: pip-audit 2.10.1
trivy: Version: 0.69.3
gitleaks: 8.21.2
sha256 de los reportes originales (auditoria/entrada):
b43078966875a91fc02d54decbd53b1543cdabd1915064ed90d7af80a633fea7  bandit.json
c7e464d510995398c88086d3df1144c76af51a3110d79537cc8259e2307e1208  semgrep.sarif
4c2b957918cb7cd8ec5c0a9081ba285c6c05a81a7eff19c95a312ab7f7795237  pip-audit.json
6867a4a1a1d071e92ffd8485ecb4be4bae734ce35fddbbb526dbb6132d0b9f7c  trivy-config.sarif
```
