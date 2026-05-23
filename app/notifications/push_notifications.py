# ============================================================
# app/notifications/push_notifications.py — Envío vía Firebase FCM
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.database import queries
from app.utils.helpers import logger_notif, logger_error


def enviar_push(id_usuario: int, mensaje: str) -> bool:
    """
    Envía una notificación push al dispositivo del usuario via Firebase FCM.

    Args:
        id_usuario: ID del usuario destinatario.
        mensaje:    Texto de la notificación.

    Returns:
        True si el envío fue exitoso, False en caso contrario.
    """
    token = queries.obtener_token_fcm(id_usuario)

    if not token:
        logger_notif.debug(f"Sin token FCM para usuario {id_usuario}.")
        return False

    try:
        # Importación perezosa: Firebase solo se inicializa si está configurado
        import firebase_admin.messaging as fcm_messaging

        mensaje_fcm = fcm_messaging.Message(
            notification=fcm_messaging.Notification(
                title="🏈 NFL Countdown with Daniel",
                body=mensaje,
            ),
            data={"tipo": "nfl_event"},
            token=token,
        )
        fcm_messaging.send(mensaje_fcm)
        logger_notif.info(f"Push enviado a usuario {id_usuario}.")
        return True

    except ImportError:
        logger_notif.warning("Firebase no configurado — push no enviado.")
        return False

    except Exception as e:
        logger_error.error(f"Error FCM para usuario {id_usuario}: {e}")
        return False


# ============================================================
# app/notifications/notification_history.py — Historial
# ============================================================

from app.database import queries


def guardar_notificacion(id_usuario: int, tipo: str, mensaje: str) -> int:
    """
    Persiste una notificación en el historial del usuario.

    Returns:
        ID de la notificación insertada.
    """
    return queries.insertar_notificacion(id_usuario, tipo, mensaje)


def obtener_historial(id_usuario: int, limite: int = 50) -> list:
    """
    Retorna el historial de notificaciones de un usuario.

    Args:
        id_usuario: ID del usuario.
        limite:     Máximo de registros a retornar.

    Returns:
        Lista de notificaciones (más recientes primero).
    """
    filas = queries.obtener_notificaciones_usuario(id_usuario, limite)
    return [dict(fila) for fila in filas]


def marcar_leida(id_notificacion: int, id_usuario: int) -> None:
    """Marca una notificación como leída."""
    queries.marcar_notificacion_leida(id_notificacion, id_usuario)


def contar_no_leidas(id_usuario: int) -> int:
    """Retorna el conteo de notificaciones no leídas."""
    return queries.contar_notificaciones_no_leidas(id_usuario)
