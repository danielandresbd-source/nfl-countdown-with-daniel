# ============================================================
# app/statistics/player_stats.py — Estadísticas individuales
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from typing import Optional
from app.api import api_client
from app.cache.cache_manager import cache
from app.database import queries
from app.utils.constants import TTL_SEASON_STATS, TTL_GAME_STATS


def obtener_estadisticas_jugador(id_jugador: int,
                                  id_partido: Optional[int] = None) -> dict:
    """
    Retorna estadísticas de un jugador.
    Si se indica id_partido, devuelve solo las de ese partido.
    Sin id_partido, devuelve los totales acumulados de temporada.

    Args:
        id_jugador: ID interno del jugador.
        id_partido: ID del partido (opcional).

    Returns:
        Diccionario con estadísticas, o {} si no hay datos.
    """
    if id_partido is not None:
        clave = f"player_stats:{id_jugador}:partido:{id_partido}"
        ttl   = TTL_GAME_STATS
    else:
        clave = f"player_stats:{id_jugador}:temporada"
        ttl   = TTL_SEASON_STATS

    # Intentar caché
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    # Consultar base de datos local
    stats = queries.obtener_stats_jugador_temporada(id_jugador)
    if stats:
        cache.set(clave, stats, ttl=ttl)
        return stats

    return {}


def guardar_estadisticas_jugador(id_jugador: int, id_partido: int,
                                   datos: dict) -> None:
    """
    Persiste o actualiza las estadísticas de un jugador en un partido.

    Args:
        id_jugador: ID del jugador.
        id_partido: ID del partido.
        datos:      Diccionario con los campos estadísticos.
    """
    from app.database import database_manager as db

    # Verificar si ya existe el registro
    existente = db.ejecutar_lectura_uno(
        "SELECT id_estadistica FROM estadisticas_jugador WHERE id_jugador = ? AND id_partido = ?",
        (id_jugador, id_partido)
    )

    if existente:
        db.ejecutar_consulta(
            """UPDATE estadisticas_jugador SET
                 yardas_pase = ?, yardas_terrestre = ?, yardas_recepcion = ?,
                 touchdowns = ?, intercepciones = ?, sacks = ?,
                 tackles = ?, acarreos = ?, recepciones = ?,
                 field_goals_anotados = ?, field_goals_fallados = ?
               WHERE id_jugador = ? AND id_partido = ?""",
            (
                datos.get("yardas_pase", 0),
                datos.get("yardas_terrestre", 0),
                datos.get("yardas_recepcion", 0),
                datos.get("touchdowns", 0),
                datos.get("intercepciones", 0),
                datos.get("sacks", 0),
                datos.get("tackles", 0),
                datos.get("acarreos", 0),
                datos.get("recepciones", 0),
                datos.get("field_goals_anotados", 0),
                datos.get("field_goals_fallados", 0),
                id_jugador, id_partido
            )
        )
    else:
        db.ejecutar_consulta(
            """INSERT INTO estadisticas_jugador
                 (id_jugador, id_partido, yardas_pase, yardas_terrestre,
                  yardas_recepcion, touchdowns, intercepciones, sacks,
                  tackles, acarreos, recepciones,
                  field_goals_anotados, field_goals_fallados)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
            (
                id_jugador, id_partido,
                datos.get("yardas_pase", 0),
                datos.get("yardas_terrestre", 0),
                datos.get("yardas_recepcion", 0),
                datos.get("touchdowns", 0),
                datos.get("intercepciones", 0),
                datos.get("sacks", 0),
                datos.get("tackles", 0),
                datos.get("acarreos", 0),
                datos.get("recepciones", 0),
                datos.get("field_goals_anotados", 0),
                datos.get("field_goals_fallados", 0),
            )
        )

    # Invalidar caché del jugador
    cache.invalidar_patron(f"player_stats:{id_jugador}")
