# ============================================================
# app/database/database_manager.py — Gestión de SQLite
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

import sqlite3
import os
from typing import Optional, List, Any

from app.utils.helpers import logger_error


# ── Variable global de configuración ────────────────────────
_DATABASE_URI: str = "database/nfl_countdown.db"


def configure(uri: str) -> None:
    """Establece la ruta de la base de datos (llamado desde create_app)."""
    global _DATABASE_URI
    _DATABASE_URI = uri
    # Crear el directorio si no existe
    directorio = os.path.dirname(uri)
    if directorio:
        os.makedirs(directorio, exist_ok=True)


def obtener_conexion() -> sqlite3.Connection:
    """
    Abre y retorna una conexión SQLite.
    Configura row_factory para acceder a columnas por nombre.

    Returns:
        Conexión SQLite activa.

    Raises:
        RuntimeError: Si no se puede establecer la conexión.
    """
    try:
        conn = sqlite3.connect(_DATABASE_URI, timeout=30, check_same_thread=False)
        conn.row_factory = sqlite3.Row          # Acceso por nombre de columna
        conn.execute("PRAGMA journal_mode=WAL") # Mejor concurrencia
        conn.execute("PRAGMA foreign_keys=ON")  # Integridad referencial
        return conn
    except sqlite3.Error as e:
        logger_error.error(f"Error al conectar con la base de datos: {e}")
        raise RuntimeError(f"No se pudo conectar a la base de datos: {e}")


def ejecutar_consulta(sql: str, parametros: tuple = ()) -> Optional[int]:
    """
    Ejecuta una sentencia de escritura (INSERT, UPDATE, DELETE).

    Args:
        sql:        Sentencia SQL parametrizada.
        parametros: Tupla de parámetros para sustituir en la sentencia.

    Returns:
        ID del último registro insertado (útil para INSERT), o None.

    Raises:
        RuntimeError: Si ocurre un error en la ejecución.
    """
    conn = obtener_conexion()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, parametros)
        conn.commit()
        return cursor.lastrowid
    except sqlite3.Error as e:
        conn.rollback()
        logger_error.error(f"Error ejecutando consulta: {e}\nSQL: {sql}\nParams: {parametros}")
        raise RuntimeError(f"Error en base de datos: {e}")
    finally:
        conn.close()


def ejecutar_lectura(sql: str, parametros: tuple = ()) -> List[sqlite3.Row]:
    """
    Ejecuta una sentencia de lectura (SELECT) y retorna todas las filas.

    Args:
        sql:        Sentencia SQL parametrizada.
        parametros: Tupla de parámetros.

    Returns:
        Lista de filas (accesibles como diccionario o por índice).
    """
    conn = obtener_conexion()
    try:
        cursor = conn.cursor()
        cursor.execute(sql, parametros)
        return cursor.fetchall()
    except sqlite3.Error as e:
        logger_error.error(f"Error en lectura: {e}\nSQL: {sql}")
        return []
    finally:
        conn.close()


def ejecutar_lectura_uno(sql: str, parametros: tuple = ()) -> Optional[sqlite3.Row]:
    """
    Ejecuta una consulta SELECT y retorna solo la primera fila.

    Returns:
        Primera fila o None si no hay resultados.
    """
    filas = ejecutar_lectura(sql, parametros)
    return filas[0] if filas else None


def init_db() -> None:
    """
    Inicializa la base de datos creando todas las tablas.
    Es idempotente: no falla si las tablas ya existen.
    """
    from app.database.models import SCHEMA_SQL
    conn = obtener_conexion()
    try:
        conn.executescript(SCHEMA_SQL)
        conn.commit()
        print("✅ Base de datos inicializada correctamente.")
    except sqlite3.Error as e:
        logger_error.error(f"Error al inicializar la base de datos: {e}")
        raise
    finally:
        conn.close()
