# ============================================================
# app/utils/date_utils.py — Manejo de fechas y zonas horarias
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from datetime import datetime, timezone, timedelta
from typing import Optional


def tiempo_actual_utc() -> datetime:
    """Retorna la fecha/hora actual en UTC."""
    return datetime.now(timezone.utc)


def parsear_fecha_iso(cadena: str) -> Optional[datetime]:
    """
    Convierte una cadena ISO 8601 a datetime.
    Soporta formatos: '2024-09-05T20:20:00Z', '2024-09-05T20:20:00+00:00'

    Args:
        cadena: String en formato ISO 8601.

    Returns:
        Objeto datetime con timezone, o None si falla el parseo.
    """
    if not cadena:
        return None
    try:
        # Python 3.11+ soporta 'Z' directamente; para compatibilidad:
        cadena_limpia = cadena.replace("Z", "+00:00")
        return datetime.fromisoformat(cadena_limpia)
    except (ValueError, AttributeError):
        return None


def formatear_countdown(diferencia: timedelta) -> dict:
    """
    Descompone un timedelta en días, horas, minutos y segundos.

    Args:
        diferencia: timedelta positivo (tiempo restante).

    Returns:
        Dict con claves: dias, horas, minutos, segundos, total_segundos.
    """
    if diferencia.total_seconds() <= 0:
        return {"dias": 0, "horas": 0, "minutos": 0, "segundos": 0, "total_segundos": 0}

    total_segundos = int(diferencia.total_seconds())
    dias    = total_segundos // 86400
    resto   = total_segundos % 86400
    horas   = resto // 3600
    resto   = resto % 3600
    minutos = resto // 60
    segundos = resto % 60

    return {
        "dias":          dias,
        "horas":         horas,
        "minutos":       minutos,
        "segundos":      segundos,
        "total_segundos": total_segundos,
    }


def formatear_fecha_legible(dt: Optional[datetime], zona: str = "UTC") -> str:
    """
    Formatea un datetime a cadena legible para el usuario.
    Ejemplo: "Jueves, 5 Sep 2024 — 20:20"

    Args:
        dt:   Objeto datetime.
        zona: Nombre de zona horaria (ej. 'America/New_York').

    Returns:
        Cadena formateada, o cadena vacía si dt es None.
    """
    if dt is None:
        return ""
    try:
        return dt.strftime("%A, %d %b %Y — %H:%M")
    except Exception:
        return str(dt)


def calcular_semana_nfl(fecha_inicio_temporada: datetime) -> int:
    """
    Calcula la semana NFL actual comparando con el inicio de temporada regular.

    Args:
        fecha_inicio_temporada: Datetime del primer partido de la temporada.

    Returns:
        Número de semana (1-18), mínimo 1.
    """
    ahora = tiempo_actual_utc()
    if ahora < fecha_inicio_temporada:
        return 1
    dias_transcurridos = (ahora - fecha_inicio_temporada).days
    semana = (dias_transcurridos // 7) + 1
    return max(1, min(semana, 22))  # 18 regular + 4 playoff
