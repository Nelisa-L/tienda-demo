"""Prioriza el registro de riesgos: puntaje = probabilidad x impacto."""
import csv
import os
import pathlib

os.chdir(pathlib.Path(__file__).resolve().parent.parent)


def nivel(pts):
    if pts >= 15:
        return "Crítico"
    if pts >= 8:
        return "Alto"
    if pts >= 4:
        return "Medio"
    return "Bajo"


with open("gobernanza/riesgos.csv", newline="", encoding="utf-8") as f:
    riesgos = list(csv.DictReader(f))

for r in riesgos:
    r["pts"] = int(r["probabilidad"]) * int(r["impacto"])
riesgos.sort(key=lambda r: (-r["pts"], r["id"]))

print(f"{'ID':<6}{'Pts':<5}{'Nivel':<9}{'Estado':<10}{'Dueño':<7}Riesgo")
for r in riesgos:
    print(f"{r['id']:<6}{r['pts']:<5}{nivel(r['pts']):<9}{r['estado']:<10}{r['dueno']:<7}{r['riesgo']}")

abiertos = [r for r in riesgos if r["estado"] == "Abierto"]
sin_dueno = [r["id"] for r in riesgos if not r["dueno"].strip()]
print(f"Riesgos abiertos: {len(abiertos)} | Exposición abierta: {sum(r['pts'] for r in abiertos)}")
print("Sin dueño asignado:", ", ".join(sin_dueno) if sin_dueno else "ninguno")
