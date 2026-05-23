# ============================================================
# app/statistics/team_stats.py — Estadísticas colectivas de equipo
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from typing import Optional
from app.database import database_manager as db
from app.cache.cache_manager import cache
from app.utils.constants import TTL_SEASON_STATS


def obtener_estadisticas_equipo(id_equipo: int,
                                  id_partido: Optional[int] = None) -> dict:
    """
    Retorna estadísticas de un equipo.
    Sin id_partido, retorna los totales acumulados de temporada.

    Args:
        id_equipo:  ID interno del equipo.
        id_partido: ID del partido (opcional).

    Returns:
        Diccionario con estadísticas acumuladas.
    """
    clave = f"team_stats:{id_equipo}:{'partido:' + str(id_partido) if id_partido else 'temporada'}"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    if id_partido:
        fila = db.ejecutar_lectura_uno(
            "SELECT * FROM estadisticas_equipo WHERE id_equipo = ? AND id_partido = ?",
            (id_equipo, id_partido)
        )
        stats = dict(fila) if fila else {}
    else:
        fila = db.ejecutar_lectura_uno(
            """SELECT
                 id_equipo,
                 SUM(yardas_totales)    AS total_yardas,
                 SUM(yardas_pase)       AS total_yardas_pase,
                 SUM(yardas_terrestre)  AS total_yardas_terrestre,
                 SUM(primeros_downs)    AS total_primeros_downs,
                 SUM(turnovers)         AS total_turnovers,
                 SUM(puntos_totales)    AS total_puntos,
                 COUNT(id_partido)      AS partidos_jugados
               FROM estadisticas_equipo
               WHERE id_equipo = ?
               GROUP BY id_equipo""",
            (id_equipo,)
        )
        stats = dict(fila) if fila else {}

    if stats:
        cache.set(clave, stats, ttl=TTL_SEASON_STATS)
    return stats
