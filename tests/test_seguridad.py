import hashlib
import pathlib
import sqlite3

import pytest

from tienda import web as modulo

TOKEN = "t" * 24  # valor ficticio, solo para pruebas
AUTH = {"Authorization": f"Bearer {TOKEN}"}

@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(modulo, "DB_PATH", str(tmp_path / "test.db"))
    monkeypatch.setenv("TIENDA_API_TOKEN", TOKEN)
    modulo.init_db()
    return modulo.app.test_client()

def test_busqueda_normal_sigue_funcionando(client):
    r = client.get("/usuario", query_string={"nombre": "ana"}, headers=AUTH)
    assert r.status_code == 200
    assert r.get_json() == [[1, "ana", "admin"]]

def test_sr01_sqli_no_expone_usuarios(client):
    r = client.get("/usuario", query_string={"nombre": "' OR '1'='1"}, headers=AUTH)
    assert r.get_json() == []
def test_sr02_ping_rechaza_inyeccion(client):
    r = client.get("/ping", query_string={"host": "127.0.0.1; echo PWNED"})
    assert r.status_code == 400
    assert "PWNED" not in r.get_data(as_text=True)

def test_sr03_password_no_se_guarda_con_md5(client):
    db = sqlite3.connect(modulo.DB_PATH)
    guardado = db.execute("SELECT password FROM usuarios WHERE nombre = 'ana'").fetchone()[0]
    db.close()
    assert guardado != hashlib.md5(b"admin123").hexdigest()

def test_sr04_sin_secretos_en_codigo():
    ruta = pathlib.Path(__file__).resolve().parent.parent / "tienda" / "web.py"
    assert "SuperSecreto2024!" not in ruta.read_text(encoding="utf-8")

def test_sr05_sin_token_devuelve_401(client):
    r = client.get("/usuario", query_string={"nombre": "ana"})
    assert r.status_code == 401
def test_sr05_token_incorrecto_devuelve_401(client):
    r = client.get("/usuario", query_string={"nombre": "ana"}, headers={"Authorization": "Bearer incorrecto"})
    assert r.status_code == 401

def test_sr05_sin_token_configurado_niega_todo(client, monkeypatch):
    monkeypatch.delenv("TIENDA_API_TOKEN")
    r = client.get("/usuario", query_string={"nombre": "ana"}, headers=AUTH)
    assert r.status_code == 401
