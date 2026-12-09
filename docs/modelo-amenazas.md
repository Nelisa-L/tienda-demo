# Modelo de amenazas (STRIDE) - Tienda demo

## Flujo de datos
Cliente (navegador) --HTTP--> [Flask: /usuario y /ping] --SQL--> [SQLite: tienda.db]
[Flask: /ping] --shell--> [Sistema operativo: comando ping]

## Amenazas identificadas
| ID | STRIDE | Punto de entrada | Amenaza | Requisito |
|----|--------|------------------|---------|-----------|
| T-01 | Tampering | /usuario?nombre= | Inyección SQL altera o filtra datos | SR-01 |
| T-02 | Elevation of privilege | /ping?host= | Inyección de comandos ejecuta código en el servidor | SR-02 |
| T-03 | Information disclosure | Tabla usuarios | Hash débil permite recuperar contraseñas | SR-03 |
| T-04 | Information disclosure | Código fuente | Secreto embebido en el repositorio | SR-04 |
| T-05 | Spoofing | /usuario | Sin autenticación, cualquiera consulta usuarios | SR-05 |
| T-06 | Repudiation | Toda la aplicación | No hay registro de auditoría de accesos | Pendiente |
