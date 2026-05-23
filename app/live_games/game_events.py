# ============================================================
# app/live_games/game_events.py — Eventos de partido en vivo
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.api import api_client
from app.cache.cache_manager import cache
from app.utils.constants import TTL_GAME_EVENTS, EVENTOS_CRITICOS


def obtener_eventos_partido(id_partido: str) -> list:
    """
    Retorna la secuencia de jugadas/eventos de un partido en vivo.
    TTL de caché: 15 segundos.

    Args:
        id_partido: ID del partido (string de la API).

    Returns:
        Lista de eventos ordenados cronológicamente.
    """
    clave = f"game_events:{id_partido}"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    datos_api = api_client.get_data(f"games/{id_partido}/plays")
    eventos = []

    for jugada in datos_api.get("plays", []):
        tipo = _clasificar_evento(jugada.get("play_type", ""))
        evento = {
            "tipo":        tipo,
            "descripcion": jugada.get("description", ""),
            "tiempo":      jugada.get("clock", ""),
            "cuarto":      jugada.get("quarter", 0),
            "equipo":      jugada.get("offense_team", ""),
            "yardas":      jugada.get("yards", 0),
            "es_critico":  tipo in EVENTOS_CRITICOS,
        }
        eventos.append(evento)

        # Disparar notificación si es evento crítico
        if evento["es_critico"]:
            _notificar_evento_critico(id_partido, evento)

    cache.set(clave, eventos, ttl=TTL_GAME_EVENTS)
    return eventos


def _clasificar_evento(play_type: str) -> str:
    """Mapea el tipo de jugada de la API a un tipo de evento interno."""
    MAPA = {
        "passing_touchdown":   "touchdown",
        "rushing_touchdown":   "touchdown",
        "kick_return_td":      "touchdown",
        "punt_return_td":      "touchdown",
        "fumble_recovery_td":  "fumble_return_td",
        "field_goal_good":     "field_goal",
        "field_goal_missed":   "field_goal_fallado",
        "interception_return": "interception",
        "sack":                "sack",
        "fumble":              "fumble",
        "punt":                "punt",
        "kickoff":             "kickoff",
    }
    return MAPA.get(play_type.lower(), "jugada")


def _notificar_evento_critico(id_partido: str, evento: dict) -> None:
    """
    Delega la notificación al módulo de notificaciones.
    Importación tardía para evitar dependencias circulares.
    """
    try:
        from app.notifications.notification_manager import notificar_evento_critico
        notificar_evento_critico(id_partido, evento)
    except Exception:
        pass  # Las notificaciones no deben interrumpir el flujo principal
