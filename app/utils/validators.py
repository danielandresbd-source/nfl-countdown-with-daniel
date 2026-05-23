# ============================================================
# app/utils/validators.py — Validación de entradas del usuario
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

import re
import html
from typing import Tuple


def validar_correo(correo: str) -> Tuple[bool, str]:
    """
    Valida el formato de un correo electrónico.

    Returns:
        (True, "") si válido, (False, mensaje_error) si no.
    """
    if not correo or not isinstance(correo, str):
        return False, "El correo es obligatorio."

    correo = correo.strip().lower()
    patron = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$"

    if not re.match(patron, correo):
        return False, "El formato del correo no es válido."

    if len(correo) > 254:
        return False, "El correo es demasiado largo."

    return True, ""


def validar_contrasena(contrasena: str) -> Tuple[bool, str]:
    """
    Valida la fortaleza de una contraseña.
    Requisitos: mínimo 8 caracteres, al menos una letra y un número.

    Returns:
        (True, "") si válida, (False, mensaje_error) si no.
    """
    if not contrasena:
        return False, "La contraseña es obligatoria."

    if len(contrasena) < 8:
        return False, "La contraseña debe tener al menos 8 caracteres."

    if len(contrasena) > 128:
        return False, "La contraseña es demasiado larga."

    if not re.search(r"[A-Za-z]", contrasena):
        return False, "La contraseña debe contener al menos una letra."

    if not re.search(r"\d", contrasena):
        return False, "La contraseña debe contener al menos un número."

    return True, ""


def validar_nombre(nombre: str) -> Tuple[bool, str]:
    """
    Valida que el nombre de usuario sea adecuado.

    Returns:
        (True, "") si válido, (False, mensaje_error) si no.
    """
    if not nombre or not isinstance(nombre, str):
        return False, "El nombre es obligatorio."

    nombre = nombre.strip()

    if len(nombre) < 2:
        return False, "El nombre debe tener al menos 2 caracteres."

    if len(nombre) > 100:
        return False, "El nombre es demasiado largo."

    return True, ""


def sanitizar_entrada(texto: str) -> str:
    """
    Escapa caracteres HTML peligrosos para prevenir XSS.
    SQLite parametrizado previene SQL injection; esta función
    añade una capa extra de limpieza en entradas de texto libre.

    Args:
        texto: Cadena de entrada del usuario.

    Returns:
        Cadena saneada.
    """
    if not texto or not isinstance(texto, str):
        return ""
    return html.escape(texto.strip())


def validar_id_entero(valor, nombre_campo: str = "ID") -> Tuple[bool, str]:
    """
    Valida que un valor sea un entero positivo.

    Returns:
        (True, "") si válido, (False, mensaje_error) si no.
    """
    try:
        entero = int(valor)
        if entero <= 0:
            return False, f"{nombre_campo} debe ser un número positivo."
        return True, ""
    except (TypeError, ValueError):
        return False, f"{nombre_campo} no es un número válido."
