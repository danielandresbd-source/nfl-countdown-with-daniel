# Módulo de registro — revisado y validado
from werkzeug.security import generate_password_hash
from app.utils.validators import validar_correo, validar_contrasena, validar_nombre
from app.database import queries


def registrar_usuario(nombre, correo, contrasena):
    ok, msg = validar_nombre(nombre)
    if not ok:
        return {"exito": False, "mensaje": msg}
    ok, msg = validar_correo(correo)
    if not ok:
        return {"exito": False, "mensaje": msg}
    ok, msg = validar_contrasena(contrasena)
    if not ok:
        return {"exito": False, "mensaje": msg}
    if queries.correo_existe(correo):
        return {"exito": False, "mensaje": "Este correo ya está registrado."}
    pw_hash = generate_password_hash(contrasena, method="pbkdf2:sha256", salt_length=16)
    id_nuevo = queries.insertar_usuario(nombre.strip(), correo, pw_hash)
    queries.crear_preferencias_defecto(id_nuevo)
    return {"exito": True, "id_usuario": id_nuevo}
