#!/usr/bin/env python3
"""Sustituye datos sensibles por marcadores antes de enviar texto a una IA.
Uso: python3 scripts/ia/sanitizar.py < entrada > salida"""
import re
import sys

REGLAS = [
    (r"gh[pousr]_[A-Za-z0-9]{20,}", "<TOKEN_GITHUB>"),
    (r"AKIA[0-9A-Z]{16}", "<CLAVE_AWS>"),
    (r"(?i)(password|passwd|pwd|secret|token)(\s*[:=]\s*)\S+", r"\1\2<SECRETO>"),
    (r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "<CORREO>"),
    (r"\b(10\.\d{1,3}|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b", "<IP_PRIVADA>"),
    (r"/home/[^/\s\"']+", "<RUTA_HOME>"),
    (r"/root\b", "<RUTA_HOME>"),
]

texto = sys.stdin.read()
for patron, marcador in REGLAS:
    texto = re.sub(patron, marcador, texto)
sys.stdout.write(texto)
