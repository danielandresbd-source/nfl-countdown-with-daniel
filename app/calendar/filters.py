# ============================================================
# app/calendar/filters.py — Filtros para el calendario de partidos
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from typing import Optional


def filtrar_por_equipo(partidos: list, nombre_equipo: str) -> list:
    """
    Filtra los partidos donde participa el equipo dado.

    Args:
        partidos:      Lista de partidos normalizados.
        nombre_equipo: Nombre completo o alias del equipo.

    Returns:
        Lista de partidos filtrados.
    """
    nombre_lower = nombre_equipo.lower()
    return [
        p for p in partidos
        if nombre_lower in p["equipo_local"].lower()
        or nombre_lower in p["equipo_visitante"].lower()
        or nombre_lower in p.get("alias_local", "").lower()
        or nombre_lower in p.get("alias_visitante", "").lower()
    ]


def filtrar_por_estado(partidos: list, estado: str) -> list:
    """
    Filtra partidos por su estado actual.

    Args:
        estado: "programado" | "en_vivo" | "finalizado"
    """
    return [p for p in partidos if p.get("estado") == estado]


def filtrar_por_conferencia(partidos: list, conferencia: str,
                             equipos_conferencia: Optional[list] = None) -> list:
    """
    Filtra partidos donde al menos un equipo pertenezca a la conferencia dada.

    Args:
        partidos:           Lista de partidos.
        conferencia:        "AFC" | "NFC"
        equipos_conferencia: Lista de nombres de equipos en esa conferencia.
    """
    if equipos_conferencia is None:
        return partidos
    return [
        p for p in partidos
        if p["equipo_local"] in equipos_conferencia
        or p["equipo_visitante"] in equipos_conferencia
    ]
