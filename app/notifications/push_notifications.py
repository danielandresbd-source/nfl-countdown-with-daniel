# ============================================================
# app/notifications/push_notifications.py — Envío vía Firebase FCM
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

# app/notifications/push_notifications.py — Envío vía Firebase FCM
from app.database import queries
from app.utils.helpers import logger_notif, logger_error


def enviar_push(id_usuario: int, mensaje: str) -> bool:
    """Envía una notificación push al dispositivo del usuario via Firebase FCM."""
    token = queries.obtener_token_fcm(id_usuario)

    if not token:
        logger_notif.debug(f"Sin token FCM para usuario {id_usuario}.")
        return False

    try:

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
