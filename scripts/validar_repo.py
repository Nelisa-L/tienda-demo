"""Valida la gobernanza: archivos obligatorios y dueño de cada ruta según CODEOWNERS."""
import fnmatch
import os
import pathlib
import sys

os.chdir(pathlib.Path(__file__).resolve().parent.parent)

OBLIGATORIOS = [
    "SECURITY.md",
    ".github/CODEOWNERS",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/config.yml",
]
MUESTRAS = [
    "tienda/web.py",
    "scripts/security_gate.sh",
    "gobernanza/raci.csv",
    "requirements.txt",
    ".github/CODEOWNERS",
    "SECURITY.md",
]
fallas = 0


def reporte(ok, mensaje):
    global fallas
    print(("[OK]    " if ok else "[FALLA] ") + mensaje)
    if not ok:
        fallas += 1


def leer_reglas():
    reglas = []
    ruta = pathlib.Path(".github/CODEOWNERS")
    if not ruta.exists():
        return reglas
    for linea in ruta.read_text(encoding="utf-8").splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        partes = linea.split()
        reglas.append((partes[0], partes[1:]))
    return reglas


def coincide(patron, ruta):
    if patron == "*":
        return True
    if patron.endswith("/"):
        return ("/" + ruta).startswith(patron)
    return fnmatch.fnmatch(ruta, patron.lstrip("/"))


def duenos_de(ruta, reglas):
    duenos = []
    for patron, d in reglas:
        if coincide(patron, ruta):
            duenos = d  # gana la última regla que coincide
    return duenos


for archivo in OBLIGATORIOS:
    reporte(pathlib.Path(archivo).is_file(), f"{archivo} existe")

gitignore = pathlib.Path(".gitignore")
lineas_ignore = gitignore.read_text(encoding="utf-8").split() if gitignore.exists() else []
reporte(".env" in lineas_ignore, ".gitignore bloquea .env")

reglas = leer_reglas()
validas = [r for r in reglas if r[1] and all(d.startswith("@") for d in r[1])]
reporte(bool(reglas) and len(validas) == len(reglas), f"CODEOWNERS (sintaxis): {len(validas)} reglas válidas")

for ruta in MUESTRAS:
    duenos = duenos_de(ruta, reglas)
    reporte(bool(duenos), f"{ruta} -> {' '.join(duenos) if duenos else 'SIN DUEÑO'}")

print(f"Resultado: {fallas} fallas")
sys.exit(1 if fallas else 0)
