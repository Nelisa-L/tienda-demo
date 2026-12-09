# Requisitos de seguridad - Tienda demo

| ID | Requisito verificable | Amenaza | Prueba automatizada | Control |
|----|-----------------------|---------|---------------------|---------|
| SR-01 | La búsqueda de usuarios DEBE usar consultas parametrizadas | T-01 | test_sr01_sqli_no_expone_usuarios | Bandit B608 + pytest |
| SR-02 | /ping DEBE rechazar todo valor que no sea una dirección IP válida | T-02 | test_sr02_ping_rechaza_inyeccion | Bandit B602 + pytest |
| SR-03 | Las contraseñas DEBEN almacenarse con hash adaptativo y sal | T-03 | test_sr03_password_no_se_guarda_con_md5 | Bandit B324 + pytest |
| SR-04 | El código NO DEBE contener secretos; se leen de variables de entorno | T-04 | test_sr04_sin_secretos_en_codigo | Bandit B105 + pytest |
| SR-05 | /usuario DEBE exigir un token de acceso válido; sin token configurado DEBE negar todo | T-05 | test_sr05_sin_token_devuelve_401 | pytest |
