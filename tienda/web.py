"""Tienda demo. VULNERABLE A PROPÓSITO: uso exclusivo en laboratorio, nunca desplegar."""
import hmac
import ipaddress
import os
import sqlite3
import subprocess

from flask import Flask, jsonify, request
from werkzeug.security import generate_password_hash

app = Flask(__name__)

SECRET_KEY = os.environ.get("TIENDA_SECRET_KEY", "")
DB_PATH = "tienda.db"


def get_db():
    return sqlite3.connect(DB_PATH)


def init_db():
    db = get_db()
    db.execute("DROP TABLE IF EXISTS usuarios")
    db.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nombre TEXT, rol TEXT, password TEXT)"
    )
    usuarios = [
        ("ana", "admin", "admin123"),
        ("luis", "cliente", "luis123"),
        ("maria", "cliente", "maria123"),
    ]
    for nombre, rol, pwd in usuarios:
        db.execute(
            "INSERT INTO usuarios (nombre, rol, password) VALUES (?, ?, ?)",
            (nombre, rol, generate_password_hash(pwd)),
        )
    db.commit()
    db.close()


def token_valido():
    """SR-05: exige 'Authorization: Bearer <token>'. Sin token configurado, niega todo."""
    esperado = os.environ.get("TIENDA_API_TOKEN", "")
    cabecera = request.headers.get("Authorization", "")
    if not esperado or not cabecera.startswith("Bearer "):
        return False
    return hmac.compare_digest(cabecera[7:].encode(), esperado.encode())


@app.route("/usuario")
def buscar_usuario():
    if not token_valido():
        return jsonify({"error": "no autorizado"}), 401
    nombre = request.args.get("nombre", "")
    db = get_db()
    filas = db.execute(
        "SELECT id, nombre, rol FROM usuarios WHERE nombre = ?", (nombre,)
    ).fetchall()
    db.close()
    return jsonify(filas)


@app.route("/ping")
def ping():
    host = request.args.get("host", "127.0.0.1")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        return jsonify({"error": "host invalido"}), 400
    salida = subprocess.run(
        ["/usr/bin/ping", "-c", "1", host],
        shell=False, capture_output=True, text=True, timeout=5,
    )
    return jsonify({"salida": salida.stdout})


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=False)
