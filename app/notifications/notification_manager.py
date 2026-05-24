# ============================================================
# app/notifications/notification_manager.py — Orquestador
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.database import database_manager as db

from app.utils.constants import (
    NOTIF_TOUCHDOWN,
    NOTIF_INTERCEPTION,
    NOTIF_FUMBLE_TD,
    NOTIF_FIELD_GOAL,
    NOTIF_LESION,
    NOTIF_INICIO,
    NOTIF_FIN,
)
from app.utils.helpers import logger_notif


def notificar_evento_critico(id_partido: str, evento: dict) -> None:
    """
    Orquesta el envío de notificaciones para un evento crítico de partido.

    Flujo:
        1. Buscar usuarios que tengan activadas las notificaciones
           y que sigan a alguno de los equipos del partido.
        2. Construir mensaje personalizado.
        3. Enviar push notification vía FCM.
        4. Guardar en historial.

    Args:
        id_partido: ID del partido en curso.
        evento:     Diccionario con tipo, descripcion, equipo, etc.
    """
    # Obtener equipos del partido desde la caché de live scores
    from app.live_games.live_scores import obtener_marcadores_en_vivo

    partidos = obtener_marcadores_en_vivo()
    partido_info = next((p for p in partidos if p["id_partido"] == id_partido), None)

    if partido_info is None:
        return

    # Buscar IDs de equipos involucrados en la DB
    equipo_local_row = db.ejecutar_lectura_uno(
        "SELECT id_equipo FROM equipos WHERE nombre LIKE ?", (f"%{partido_info['equipo_local']}%",)
    )
    equipo_visitante_row = db.ejecutar_lectura_uno(
        "SELECT id_equipo FROM equipos WHERE nombre LIKE ?",
        (f"%{partido_info['equipo_visitante']}%",),
    )

    id_local = equipo_local_row["id_equipo"] if equipo_local_row else None
    id_visitante = equipo_visitante_row["id_equipo"] if equipo_visitante_row else None

    # Buscar usuarios suscritos a estos equipos con notificaciones activas
    condiciones = []
    params = []
    if id_local:
        condiciones.append("p.id_equipo_favorito = ?")
        params.append(id_local)
    if id_visitante:
        condiciones.append("p.id_equipo_favorito = ?")
        params.append(id_visitante)

    if not condiciones:
        return

    where = " OR ".join(condiciones)
    usuarios = db.ejecutar_lectura(
        f"""SELECT u.id_usuario
            FROM preferencias p
            JOIN usuarios u ON p.id_usuario = u.id_usuario
            WHERE p.notificaciones_activas = 1 AND ({where})""",
        tuple(params),
    )

    # Construir y enviar notificación
    mensaje = _construir_mensaje(evento, partido_info)

    for fila in usuarios:
        id_usuario = fila["id_usuario"]
        _enviar_y_guardar(id_usuario, evento["tipo"], mensaje)

    logger_notif.info(f"Evento {evento['tipo']} notificado a {len(usuarios)} usuarios.")


def _construir_mensaje(evento: dict, partido_info: dict) -> str:
    """Genera el texto de la notificación según el tipo de evento."""
    tipo = evento.get("tipo", "")
    equipo = evento.get("equipo", "")
    desc = evento.get("descripcion", "")

    mensajes = {
        NOTIF_TOUCHDOWN: f"🏈 ¡TOUCHDOWN! {equipo} — {desc}",
        NOTIF_INTERCEPTION: f"🚨 ¡INTERCEPCIÓN! {equipo} — {desc}",
        NOTIF_FUMBLE_TD: f"💥 ¡FUMBLE RETURN TD! {equipo}",
        NOTIF_FIELD_GOAL: f"🎯 Field Goal: {equipo} suma 3 puntos",
        NOTIF_LESION: f"🏥 Reporte de lesión: {desc}",
        NOTIF_INICIO: (
            f"🏟 KICKOFF: {partido_info.get('equipo_local')}"
            f" vs {partido_info.get('equipo_visitante')}"
        ),
        NOTIF_FIN: (
            f"🏁 Final: {partido_info.get('equipo_local')}"
            f" {partido_info.get('marcador_local')}"
            f" - {partido_info.get('marcador_visitante')}"
            f" {partido_info.get('equipo_visitante')}"
        ),
    }
    return mensajes.get(tipo, desc)


def _enviar_y_guardar(id_usuario: int, tipo: str, mensaje: str) -> None:
    """Envía push y guarda en historial de forma independiente."""
    from app.notifications.push_notifications import enviar_push
    from app.notifications.notification_history import guardar_notificacion

    try:
        enviar_push(id_usuario, mensaje)
    except Exception as e:
        logger_notif.error(f"Error enviando push a usuario {id_usuario}: {e}")

    guardar_notificacion(id_usuario, tipo, mensaje)
