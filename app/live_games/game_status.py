# ============================================================
# app/live_games/game_status.py — Estado detallado de un partido
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.api import api_client
from app.utils.helpers import mapear_estado_partido
from app.utils.constants import TTL_LIVE_SCORE


def obtener_estado_partido(id_partido: str) -> dict:
    """
    Retorna el estado actual de un partido (cuarto, tiempo, posesión).

    Args:
        id_partido: ID del partido.

    Returns:
        Diccionario con el estado detallado.
    """
    datos = api_client.get_data(f"games/{id_partido}/summary")
    game  = datos.get("game", datos)  # Dependiendo del endpoint

    cuarto = game.get("quarter", 0)
    cuarto_str = _cuarto_a_texto(cuarto)

    return {
        "id":             id_partido,
        "estado":         mapear_estado_partido(game.get("status", "scheduled")),
        "cuarto_actual":  cuarto,
        "cuarto_texto":   cuarto_str,
        "tiempo_restante": game.get("clock", ""),
        "posesion":       game.get("possession", ""),
        "down":           game.get("down", 0),
        "yardas_para_1st": game.get("yfd", 10),
    }


def _cuarto_a_texto(cuarto: int) -> str:
    MAPA = {1: "1er Cuarto", 2: "2do Cuarto", 3: "3er Cuarto",
            4: "4to Cuarto", 5: "OT", 6: "2OT"}
    return MAPA.get(cuarto, f"Cuarto {cuarto}")


# ============================================================
# app/live_games/injuries.py — Gestión de lesiones en vivo
# ============================================================

from app.api import api_client
from app.cache.cache_manager import cache
from app.utils.constants import TTL_TEAM_DATA
from app.database import database_manager as db


def obtener_lesionados_partido(id_partido: str) -> list:
    """
    Retorna el reporte de lesiones para un partido en curso.

    Returns:
        Lista de jugadores lesionados con su estado.
    """
    clave = f"injuries:{id_partido}"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    datos_api = api_client.get_data(f"games/{id_partido}/injuries")
    lesionados = []

    for jugador in datos_api.get("players", []):
        lesionados.append({
            "nombre":  jugador.get("full_name", ""),
            "equipo":  jugador.get("team", {}).get("alias", ""),
            "posicion": jugador.get("position", ""),
            "estado":  jugador.get("injury_status", "Questionable"),
            "tipo":    jugador.get("injury_desc", ""),
        })

    cache.set(clave, lesionados, ttl=300)  # 5 minutos
    return lesionados


def actualizar_estado_lesion_jugador(id_jugador: int, estado: str) -> None:
    """Actualiza el estado de lesión de un jugador en la base de datos."""
    estados_validos = {"activo", "IR", "day-to-day", "PUP", "NFI", "doubtful", "questionable"}
    if estado not in estados_validos:
        return
    db.ejecutar_consulta(
        "UPDATE jugadores SET estado_lesion = ? WHERE id_jugador = ?",
        (estado, id_jugador)
    )
    cache.invalidar(f"injuries:jugador:{id_jugador}")
