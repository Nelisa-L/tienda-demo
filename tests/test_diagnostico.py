"""Pruebas Test-First del defecto H-01: el juez del parche de la IA (no se editan)."""
import pytest

from tienda import diagnostico


class _Resultado:
    stdout = "ok"


@pytest.fixture
def falso_run(monkeypatch):
    llamadas = []

    def _falso(cmd, **kwargs):
        llamadas.append((cmd, kwargs))
        return _Resultado()

    monkeypatch.setattr(diagnostico.subprocess, "run", _falso)
    return llamadas


def test_rechaza_inyeccion(falso_run):
    with pytest.raises(ValueError):
        diagnostico.resolver("127.0.0.1; echo PWNED")


def test_ip_valida_usa_lista_sin_shell(falso_run):
    assert diagnostico.resolver("8.8.8.8") == "ok"
    assert falso_run[0][0] == ["nslookup", "8.8.8.8"]
    assert "shell" not in falso_run[0][1]
