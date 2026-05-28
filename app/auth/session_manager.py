# ============================================================
# app/auth/session_manager.py — Sesiones con Flask nativo
# ============================================================
from functools import wraps
from flask import session, redirect, url_for, request
from app.database import database_manager as db


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("id_usuario"):
            return redirect(url_for("auth.login_view", next=request.url))
        return f(*args, **kwargs)

    return decorated


def get_current_user():
    """Retorna dict del usuario en sesión o None."""
    uid = session.get("id_usuario")
    if not uid:
        return None
    fila = db.ejecutar_lectura_uno(
        "SELECT id_usuario,nombre,correo,proveedor_oauth FROM usuarios WHERE id_usuario=?", (uid,)
    )
    return dict(fila) if fila else None


def is_authenticated():
    return bool(session.get("id_usuario"))
