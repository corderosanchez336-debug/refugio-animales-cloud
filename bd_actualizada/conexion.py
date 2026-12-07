import os

import pymysql

# Valores por defecto para MariaDB local. En el hosting se cambian con variables
# de entorno o con .streamlit/secrets.toml (REFUGIO_DB_HOST, REFUGIO_DB_PORT, ...).


def _leer_config(nombre, defecto=None):
    valor = os.getenv(nombre)
    if valor:
        return valor
    try:
        import streamlit as st

        return st.secrets.get(nombre, defecto)
    except Exception:
        return defecto


DB_HOST = _leer_config("REFUGIO_DB_HOST", "localhost")
DB_PORT = int(_leer_config("REFUGIO_DB_PORT", "3306"))
DB_NAME = _leer_config("REFUGIO_DB_NAME", "refugio_db")


def establecer_conexion(usuario="root", contrasena=""):
    return pymysql.connect(
        host=DB_HOST,
        user=usuario,
        password=contrasena,
        database=DB_NAME,
        port=DB_PORT,
        charset="utf8mb4",
        connect_timeout=5,
    )


def establecer_conexion_app():
    """Conexión con el usuario limitado 'app_usuario' (para cuentas registradas).

    Sus credenciales NO van en el código: se configuran en el hosting como
    variables de entorno o en secrets.toml:
        REFUGIO_APP_USER, REFUGIO_APP_PASSWORD
    """
    usuario = _leer_config("REFUGIO_APP_USER")
    contrasena = _leer_config("REFUGIO_APP_PASSWORD")
    if not usuario or not contrasena:
        raise pymysql.err.OperationalError(
            2003, "Falta configurar REFUGIO_APP_USER y REFUGIO_APP_PASSWORD en el hosting."
        )
    return establecer_conexion(usuario, contrasena)
