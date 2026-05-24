# app/auth/password_recovery.py — Recuperación de contraseña (stub)
# Para activar envío real de email: configurar Flask-Mail en config.py
def solicitar_recuperacion(correo):
    """Stub — en producción enviaría email con token."""
    from app.database import database_manager as db

    usuario = db.ejecutar_lectura_uno(
        "SELECT id_usuario FROM usuarios WHERE correo=?", (correo.lower().strip(),)
    )
    if not usuario:
        return {"exito": False, "mensaje": "Si el correo existe, recibirás un enlace."}
    # TODO: generar token, guardar en DB, enviar email
    return {"exito": True, "mensaje": "Si el correo existe, recibirás un enlace de recuperación."}
