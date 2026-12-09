"""Valida una matriz RACI: exactamente una A, al menos una R, valores válidos."""
import csv
import os
import pathlib
import sys

os.chdir(pathlib.Path(__file__).resolve().parent.parent)

VALIDOS = {"R", "A", "C", "I", "AR", "RA"}
DEV_DEBE_EJECUTAR = {"Escribir código seguro y pruebas de seguridad"}

with open("gobernanza/raci.csv", newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))

errores = []
for fila in filas:
    actividad = fila.pop("actividad")
    roles = {rol: valor.strip().upper() for rol, valor in fila.items()}
    for rol, valor in roles.items():
        if valor not in VALIDOS:
            errores.append(f"{actividad}: valor inválido '{valor}' en {rol}")
    n_a = sum(1 for v in roles.values() if "A" in v)
    n_r = sum(1 for v in roles.values() if "R" in v)
    if n_a != 1:
        errores.append(f"{actividad}: debe tener exactamente 1 'A' (tiene {n_a})")
    if n_r < 1:
        errores.append(f"{actividad}: debe tener al menos 1 'R' (tiene 0)")
    if actividad in DEV_DEBE_EJECUTAR and "R" not in roles.get("DEV", ""):
        errores.append(f"{actividad}: DEV debe ejecutar (R); quien construye el código lo asegura")

print(f"Actividades revisadas: {len(filas)}")
if errores:
    for e in errores:
        print("ERROR:", e)
    print(f"RACI INVÁLIDA: {len(errores)} errores")
    sys.exit(1)
print("RACI VÁLIDA")
