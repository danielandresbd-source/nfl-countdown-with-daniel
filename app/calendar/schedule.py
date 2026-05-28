# ============================================================
# app/calendar/schedule.py — Calendario de partidos NFL 2025
# Usa datos reales hardcodeados cuando no hay API key.
# Con API key (SportRadar) obtiene datos en tiempo real.
# ============================================================
from datetime import datetime, timezone

from app.api import api_client
from app.utils.helpers import mapear_estado_partido
from app.utils.date_utils import parsear_fecha_iso, calcular_semana_nfl
from app.utils.constants import TTL_SCHEDULE
from app.countdown.season_dates import obtener_fechas_temporada_actual


def obtener_calendario_semanal(semana: int, anio: int = 2025) -> list:
    """
    Obtiene los partidos de una semana NFL.
    Prioridad:
      1. Caché en memoria
      2. API deportiva (si NFL_API_KEY está configurada)
      3. Datos reales hardcodeados de la temporada 2025
    """
    from app.cache.cache_manager import cache
    from flask import current_app

    semana = max(1, min(int(semana), 22))
    clave = f"schedule:{anio}:semana:{semana}"

    dato_cache = cache.get(clave)
    if dato_cache is not None:
        return dato_cache

    # Intentar API si hay key
    api_key = current_app.config.get("NFL_API_KEY", "")
    if api_key:
        datos_api = api_client.get_data(
            f"games/{anio}/REG/{semana}/schedule", params={"format": "json"}
        )
        if datos_api.get("games"):
            partidos = _normalizar_desde_api(datos_api["games"])
            cache.set(clave, partidos, ttl=TTL_SCHEDULE)
            return partidos

    # Sin API key → usar datos reales hardcodeados
    partidos = _obtener_datos_locales(semana, anio)
    cache.set(clave, partidos, ttl=TTL_SCHEDULE)
    return partidos


def _obtener_datos_locales(semana: int, anio: int) -> list:
    """Retorna los partidos reales de la temporada 2025 desde el módulo local."""
    from app.calendar.nfl_schedule_2025 import NFL_SCHEDULE_2025

    if anio != 2025 or semana not in NFL_SCHEDULE_2025:
        return []

    ahora = datetime.now(timezone.utc)
    resultado = []

    for p in NFL_SCHEDULE_2025[semana]:
        fecha_str = p["date"] + "T" + p["time"] + ":00"
        fecha_dt = parsear_fecha_iso(fecha_str + "-05:00")  # ET → UTC aprox.

        # Determinar estado real basado en fecha actual
        if fecha_dt is None:
            estado = "programado"
        elif ahora > fecha_dt:
            estado = "finalizado"
        else:
            estado = "programado"

        # Construir nombre de estadio legible con nota internacional
        estadio = p.get("stadium", "")
        es_intl = any(x in estadio for x in ["Brasil", "Londres", "Múnich", "Dublín", "Madrid"])

        resultado.append(
            {
                "id_partido": f"2025-{semana}-{p['away'][:3].upper()}-{p['home'][:3].upper()}",
                "fecha": fecha_dt,
                "fecha_str": p["date"],
                "hora_et": p["time"] + " ET",
                "equipo_local": p["home"],
                "alias_local": _abreviatura(p["home"]),
                "equipo_visitante": p["away"],
                "alias_visitante": _abreviatura(p["away"]),
                "marcador_local": None,
                "marcador_visitante": None,
                "estado": estado,
                "estadio": estadio,
                "tv": p.get("tv", ""),
                "es_internacional": es_intl,
                "tipo": "regular",
            }
        )

    return resultado


def _normalizar_desde_api(partidos_api: list) -> list:
    """Normaliza respuesta de SportRadar al formato interno."""
    resultado = []
    for p in partidos_api:
        resultado.append(
            {
                "id_partido": p.get("id", ""),
                "fecha": parsear_fecha_iso(p.get("scheduled")),
                "fecha_str": p.get("scheduled", "")[:10],
                "hora_et": "",
                "equipo_local": p.get("home", {}).get("name", "TBD"),
                "alias_local": p.get("home", {}).get("alias", ""),
                "equipo_visitante": p.get("away", {}).get("name", "TBD"),
                "alias_visitante": p.get("away", {}).get("alias", ""),
                "marcador_local": p.get("home_points"),
                "marcador_visitante": p.get("away_points"),
                "estado": mapear_estado_partido(p.get("status", "scheduled")),
                "estadio": p.get("venue", {}).get("name", ""),
                "tv": "",
                "es_internacional": False,
                "tipo": "regular",
            }
        )
    return resultado


# Mapa de abreviaturas NFL
_ABREVIATURAS = {
    "Arizona Cardinals": "ARI",
    "Atlanta Falcons": "ATL",
    "Baltimore Ravens": "BAL",
    "Buffalo Bills": "BUF",
    "Carolina Panthers": "CAR",
    "Chicago Bears": "CHI",
    "Cincinnati Bengals": "CIN",
    "Cleveland Browns": "CLE",
    "Dallas Cowboys": "DAL",
    "Denver Broncos": "DEN",
    "Detroit Lions": "DET",
    "Green Bay Packers": "GB",
    "Houston Texans": "HOU",
    "Indianapolis Colts": "IND",
    "Jacksonville Jaguars": "JAX",
    "Kansas City Chiefs": "KC",
    "Las Vegas Raiders": "LV",
    "Los Angeles Chargers": "LAC",
    "Los Angeles Rams": "LAR",
    "Miami Dolphins": "MIA",
    "Minnesota Vikings": "MIN",
    "New England Patriots": "NE",
    "New Orleans Saints": "NO",
    "New York Giants": "NYG",
    "New York Jets": "NYJ",
    "Philadelphia Eagles": "PHI",
    "Pittsburgh Steelers": "PIT",
    "San Francisco 49ers": "SF",
    "Seattle Seahawks": "SEA",
    "Tampa Bay Buccaneers": "TB",
    "Tennessee Titans": "TEN",
    "Washington Commanders": "WSH",
}


def _abreviatura(nombre: str) -> str:
    return _ABREVIATURAS.get(nombre, nombre[:3].upper())


def obtener_semana_actual() -> int:
    """Calcula la semana NFL actual. Si es offseason, retorna 1."""
    fechas = obtener_fechas_temporada_actual()
    semana = calcular_semana_nfl(fechas["inicio_regular"])
    return max(1, min(semana, 18))
