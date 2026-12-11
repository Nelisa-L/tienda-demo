import ipaddress
import subprocess


def resolver(host):
    ip = ipaddress.ip_address(host)
    return subprocess.run(
        ["nslookup", str(ip)], capture_output=True, text=True, timeout=5
    ).stdout
