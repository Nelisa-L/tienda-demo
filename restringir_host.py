import ipaddress
import re
import subprocess

PING = "/usr/bin/ping"

HOSTNAME_RE = re.compile(
    r"^(?=.{1,253}$)[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
    r"(\.[A-Za-z0-9]([A-Za-z0-9-]{0,61}[A-Za-z0-9])?)*$"
)

def host_valido(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return bool(HOSTNAME_RE.match(host))

def ping_sin_validacion(host):
    r = subprocess.run([PING, "-c", "1", host], capture_output=True, text=True, shell=False)
    return r.returncode, r.stderr.strip()

def ping_con_validacion(host):
    if not host_valido(host):
        raise ValueError(f"Host inválido o no permitido: {host!r}")
    return subprocess.run([PING, "-c", "1", host],
                          capture_output=True, text=True, shell=False, timeout=5)

if __name__ == "__main__":
    entradas = ["127.0.0.1", "127.0.0.1; id", "-V", "host invalido con espacios"]

    print("=== SIN VALIDACION (solo lista + shell=False) ===")
    for e in entradas:
        rc, err = ping_sin_validacion(e)
        print(f"Entrada: {e!r} -> rc={rc} | err={err}")

    print("\n=== CON VALIDACION PREVIA ===")
    for e in entradas:
        try:
            r = ping_con_validacion(e)
            primera = r.stdout.splitlines()[0] if r.stdout else ""
            print(f"Entrada: {e!r} -> [OK] Código de salida={r.returncode} | {primera}")
        except ValueError as ex:
            print(f"Entrada: {e!r} -> [BLOQUEADO] {ex}")
