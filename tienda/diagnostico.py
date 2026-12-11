import subprocess


def resolver(host):
    return subprocess.run(
        f"nslookup {host}", shell=True, capture_output=True, text=True, timeout=5
    ).stdout
