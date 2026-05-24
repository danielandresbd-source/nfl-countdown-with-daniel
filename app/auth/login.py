from werkzeug.security import check_password_hash
from flask import session
from app.database import queries, database_manager as db
from app.utils.validators import validar_correo


def iniciar_sesion(correo, contrasena):
    ok, _ = validar_correo(correo)
    if not ok:
        return {"exito": False, "mensaje": "Credenciales incorrectas."}
    fila = db.ejecutar_lectura_uno(
        "SELECT * FROM usuarios WHERE correo=?", (correo.lower().strip(),)
    )
    if not fila:
        return {"exito": False, "mensaje": "Credenciales incorrectas."}
    usuario = dict(fila)
    if usuario.get("proveedor_oauth"):
        return {
            "exito": False,
            "mensaje": f"Usa 'Iniciar sesión con {usuario['proveedor_oauth'].capitalize()}'.",
        }
    if not check_password_hash(usuario["password_hash"], contrasena):
        return {"exito": False, "mensaje": "Credenciales incorrectas."}
    queries.actualizar_sesion_usuario(usuario["id_usuario"], True)
    session["id_usuario"] = usuario["id_usuario"]
    session["nombre"] = usuario["nombre"]
    session.permanent = True
    return {"exito": True}


def cerrar_sesion(id_usuario):
    queries.actualizar_sesion_usuario(id_usuario, False)
    session.clear()
