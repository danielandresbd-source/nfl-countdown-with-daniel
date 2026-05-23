# ============================================================
# app/countdown/nfl_countdown.py — Cuenta regresiva NFL 2025
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# ============================================================
from datetime import datetime, timezone
from app.countdown.season_dates import obtener_fechas_temporada_actual
from app.utils.date_utils import formatear_countdown


def calcular_countdown() -> dict:
    ahora  = datetime.now(timezone.utc)
    fechas = obtener_fechas_temporada_actual()

    if ahora < fechas["inicio_pretemporada"]:
        fase     = "OFFSEASON"
        objetivo = fechas["inicio_pretemporada"]
        etiqueta = "Inicio de Pretemporada NFL 2025"
        subtitulo = "Hall of Fame Game · LA Chargers vs Detroit Lions"
        icono    = "🏈"
        en_curso = False

    elif ahora < fechas["inicio_regular"]:
        fase     = "PRETEMPORADA"
        objetivo = fechas["primer_kickoff"]
        etiqueta = "Primer Kickoff · Temporada Regular 2025"
        subtitulo = fechas.get("kickoff_descripcion", "")
        icono    = "🎉"
        en_curso = True

    elif ahora < fechas["inicio_playoffs"]:
        fase     = "TEMPORADA_REGULAR"
        objetivo = fechas["inicio_playoffs"]
        etiqueta = "Inicio de Playoffs NFL 2025"
        subtitulo = "¡Wild Card Weekend!"
        icono    = "🏆"
        en_curso = True

    elif ahora < fechas["super_bowl"]:
        fase     = "PLAYOFFS"
        objetivo = fechas["super_bowl"]
        etiqueta = "Super Bowl LX"
        subtitulo = fechas.get("super_bowl_sede", "")
        icono    = "🦅"
        en_curso = True

    else:
        from app.countdown.season_dates import TEMPORADAS
        anio_sig = ahora.year + (1 if ahora.month >= 7 else 0)
        sig = TEMPORADAS.get(anio_sig, TEMPORADAS[2026])
        fase     = "POST_SUPERBOWL"
        objetivo = sig["inicio_pretemporada"]
        etiqueta = f"Temporada NFL {anio_sig}"
        subtitulo = "¡Nos vemos la próxima temporada!"
        icono    = "🔄"
        en_curso = False

    diferencia = objetivo - ahora
    tiempo = formatear_countdown(diferencia)

    return {
        "fase":        fase,
        "etiqueta":    etiqueta,
        "subtitulo":   subtitulo,
        "icono":       icono,
        "objetivo_str": objetivo.strftime("%d %b %Y — %H:%M UTC"),
        "tiempo":      tiempo,
        "en_curso":    en_curso,
    }
