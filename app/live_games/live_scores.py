# ============================================================
# app/live_games/live_scores.py — Marcadores en tiempo real
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.api import api_client
from app.cache.cache_manager import cache
from app.utils.helpers import mapear_estado_partido
from app.utils.constants import TTL_LIVE_SCORE, ESTADO_EN_VIVO


def obtener_marcadores_en_vivo() -> list:
    """
    Obtiene todos los partidos actualmente en juego.
    TTL de caché: 20 segundos (alta frecuencia de cambio).

    Returns:
        Lista de diccionarios con marcadores en vivo.
    """
    clave = "live_score:all"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    datos_api = api_client.get_data("games/live")
    partidos_vivos = []

    for partido in datos_api.get("games", []):
        if partido.get("status") == "inprogress":
            partidos_vivos.append({
                "id_partido":          partido.get("id"),
                "equipo_local":        partido.get("home", {}).get("name", ""),
                "alias_local":         partido.get("home", {}).get("alias", ""),
                "equipo_visitante":    partido.get("away", {}).get("name", ""),
                "alias_visitante":     partido.get("away", {}).get("alias", ""),
                "marcador_local":      partido.get("home_points", 0),
                "marcador_visitante":  partido.get("away_points", 0),
                "cuarto_actual":       partido.get("quarter", 1),
                "tiempo_restante":     partido.get("clock", "15:00"),
                "posesion":            partido.get("possession", ""),
                "estadio":             partido.get("venue", {}).get("name", ""),
            })

    cache.set(clave, partidos_vivos, ttl=TTL_LIVE_SCORE)
    return partidos_vivos
