"""Estima el costo de corregir los hallazgos según la fase en la que se detectan."""
import json
from collections import Counter

HORAS_BASE = {"HIGH": 2.0, "MEDIUM": 1.0, "LOW": 0.5}  # horas por hallazgo en desarrollo
FASES = [("Desarrollo", 1), ("Pruebas", 6), ("Producción", 30)]  # multiplicador heurístico

with open("reports/bandit.json", encoding="utf-8") as f:
    resultados = json.load(f)["results"]

conteo = Counter(r["issue_severity"] for r in resultados)
base = sum(HORAS_BASE[sev] * n for sev, n in conteo.items())

print(f"Hallazgos: HIGH={conteo['HIGH']} MEDIUM={conteo['MEDIUM']} LOW={conteo['LOW']}")
print(f"{'Fase':<14}{'Multiplicador':<16}{'Horas':>8}")
for fase, mult in FASES:
    print(f"{fase:<14}{'x' + str(mult):<16}{base * mult:>8.1f}")
