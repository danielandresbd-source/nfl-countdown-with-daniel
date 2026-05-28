# app/statistics/stat_filters.py — Filtros de estadísticas
def filtrar_por_posicion(stats, posicion):
    return [s for s in stats if s.get("posicion", "").upper() == posicion.upper()]


def filtrar_por_equipo_stats(stats, equipo):
    return [s for s in stats if equipo.lower() in s.get("equipo", "").lower()]
