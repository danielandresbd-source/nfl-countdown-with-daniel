from app.database import queries


def guardar_notificacion(id_usuario, tipo, mensaje):
    return queries.insertar_notificacion(id_usuario, tipo, mensaje)


def obtener_historial(id_usuario, limite=50):
    filas = queries.obtener_notificaciones_usuario(id_usuario, limite)
    return [dict(f) for f in filas]


def marcar_leida(id_notificacion, id_usuario):
    queries.marcar_notificacion_leida(id_notificacion, id_usuario)


def contar_no_leidas(id_usuario):
    return queries.contar_notificaciones_no_leidas(id_usuario)
