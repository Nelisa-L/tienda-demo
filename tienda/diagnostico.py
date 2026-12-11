import ipaddress
import subprocess


def resolver(host):
    ipaddress.ip_address(host)
    return subprocess.run(
        ["nslookup", host], capture_output=True, text=True, timeout=5
    ).stdout
