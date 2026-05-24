# ============================================================
# app/live_games/game_status.py — Estado detallado de un partido
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

# app/live_games/game_status.py — Estado detallado de un partido
from app.api import api_client
from app.utils.helpers import mapear_estado_partido


def obtener_estado_partido(id_partido: str) -> dict:
    """Retorna el estado actual de un partido (cuarto, tiempo, posesión)."""
    datos = api_client.get_data(f"games/{id_partido}/summary")
    game = datos.get("game", datos)
    cuarto = game.get("quarter", 0)

    return {
        "id": id_partido,
        "estado": mapear_estado_partido(game.get("status", "scheduled")),
        "cuarto_actual": cuarto,
        "cuarto_texto": _cuarto_a_texto(cuarto),
        "tiempo_restante": game.get("clock", ""),
        "posesion": game.get("possession", ""),
        "down": game.get("down", 0),
        "yardas_para_1st": game.get("yfd", 10),
    }


def _cuarto_a_texto(cuarto: int) -> str:
    MAPA = {
        1: "1er Cuarto",
        2: "2do Cuarto",
        3: "3er Cuarto",
        4: "4to Cuarto",
        5: "OT",
        6: "2OT",
    }
    return MAPA.get(cuarto, f"Cuarto {cuarto}")
