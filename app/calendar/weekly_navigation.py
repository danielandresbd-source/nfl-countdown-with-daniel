# ============================================================
# app/calendar/weekly_navigation.py — Navegación semanal NFL
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from datetime import datetime, timedelta
from app.countdown.season_dates import obtener_fechas_temporada_actual


# Etiquetas especiales para semanas de postemporada
ETIQUETAS_SEMANA = {
    19: "Wild Card",
    20: "Divisional Round",
    21: "Championship Games",
    22: "Super Bowl",
}


def semana_siguiente(semana_actual: int) -> int:
    """Retorna el número de la semana siguiente (máximo 22)."""
    return min(semana_actual + 1, 22)


def semana_anterior(semana_actual: int) -> int:
    """Retorna el número de la semana anterior (mínimo 1)."""
    return max(semana_actual - 1, 1)


def obtener_info_semana(semana: int) -> dict:
    """
    Retorna metadatos de una semana NFL.

    Args:
        semana: Número de semana (1-22).

    Returns:
        Diccionario con numero, etiqueta, fecha_inicio, fecha_fin.
    """
    fechas = obtener_fechas_temporada_actual()
    inicio_temporada = fechas["inicio_regular"]

    # Calcular fecha de inicio de la semana (jueves de cada semana NFL)
    fecha_inicio = inicio_temporada + timedelta(weeks=(semana - 1))
    fecha_fin    = fecha_inicio + timedelta(days=6)

    if semana <= 18:
        etiqueta = f"Semana {semana}"
    else:
        etiqueta = ETIQUETAS_SEMANA.get(semana, f"Semana {semana}")

    return {
        "numero":       semana,
        "etiqueta":     etiqueta,
        "fecha_inicio": fecha_inicio.strftime("%d %b"),
        "fecha_fin":    fecha_fin.strftime("%d %b %Y"),
        "es_playoffs":  semana > 18,
    }
