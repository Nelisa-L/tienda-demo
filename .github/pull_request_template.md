## Descripción del cambio
<!-- Qué cambia y por qué -->

## Lista de verificación de seguridad
- [ ] No contiene secretos, tokens ni datos personales reales
- [ ] Los commits están firmados
- [ ] Las pruebas pasan (.venv/bin/pytest -q) y el gate está en verde (./scripts/security_gate.sh)
- [ ] Si agrega o actualiza dependencias: lockfile regenerado con hashes y pip-audit sin hallazgos
- [ ] Si toca autenticación, permisos o criptografía: lo revisó el equipo de seguridad
- [ ] Actualicé gobernanza/riesgos.csv o docs/requisitos-seguridad.md si corresponde
