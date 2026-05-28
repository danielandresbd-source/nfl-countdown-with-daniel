# app/live_games/injuries.py — Lesiones en vivo
# app/live_games/injuries.py — Gestión de lesiones en vivo
from app.api import api_client
from app.cache.cache_manager import cache
from app.database import database_manager as db


def obtener_lesionados_partido(id_partido: str) -> list:
    """Retorna el reporte de lesiones para un partido en curso."""
    clave = f"injuries:{id_partido}"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    datos_api = api_client.get_data(f"games/{id_partido}/injuries")
    lesionados = []
    for jugador in datos_api.get("players", []):
        lesionados.append(
            {
                "nombre": jugador.get("full_name", ""),
                "equipo": jugador.get("team", {}).get("alias", ""),
                "posicion": jugador.get("position", ""),
                "estado": jugador.get("injury_status", "Questionable"),
                "tipo": jugador.get("injury_desc", ""),
            }
        )
    cache.set(clave, lesionados, ttl=300)
    return lesionados


def actualizar_estado_lesion(id_jugador: int, estado: str) -> None:
    """Actualiza el estado de lesión de un jugador en la base de datos."""
    estados_validos = {"activo", "IR", "day-to-day", "PUP", "NFI", "doubtful", "questionable"}
    if estado not in estados_validos:
        return
    db.ejecutar_consulta(
        "UPDATE jugadores SET estado_lesion = ? WHERE id_jugador = ?",
        (estado, id_jugador),
    )
    cache.invalidar(f"injuries:jugador:{id_jugador}")
