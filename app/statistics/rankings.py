# ============================================================
# app/statistics/rankings.py — Rankings y líderes estadísticos
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.database import queries
from app.cache.cache_manager import cache
from app.utils.constants import TTL_SEASON_STATS

# Mapa de categoría legible → nombre de columna SQL (whitelist de seguridad)
CATEGORIAS_VALIDAS = {
    "pase":         "yardas_pase",
    "carrera":      "yardas_terrestre",
    "recepcion":    "yardas_recepcion",
    "touchdowns":   "touchdowns",
    "sacks":        "sacks",
    "intercepciones": "intercepciones",
    "tackles":      "tackles",
    "recepciones":  "recepciones",
    "field_goals":  "field_goals_anotados",
}


def obtener_lideres(categoria: str, limite: int = 10) -> list:
    """
    Retorna el ranking de líderes para una categoría estadística.

    Args:
        categoria: Categoría estadística (ver CATEGORIAS_VALIDAS).
        limite:    Número máximo de resultados (default: 10, max: 50).

    Returns:
        Lista ordenada de jugadores con sus totales.
    """
    # Validar y limitar parámetros
    columna = CATEGORIAS_VALIDAS.get(categoria.lower())
    if not columna:
        return []

    limite = max(1, min(limite, 50))

    clave = f"lideres:{categoria}:{limite}"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    lideres = queries.obtener_lideres_categoria(columna, limite)
    resultado = [dict(fila) for fila in lideres]

    cache.set(clave, resultado, ttl=TTL_SEASON_STATS)
    return resultado


def obtener_categorias_disponibles() -> list:
    """Retorna la lista de categorías disponibles para ranking."""
    return list(CATEGORIAS_VALIDAS.keys())
