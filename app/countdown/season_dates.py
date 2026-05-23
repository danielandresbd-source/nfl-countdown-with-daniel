# ============================================================
# app/countdown/season_dates.py — Fechas OFICIALES NFL 2025
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Fechas verificadas: Hall of Fame Game 31 Jul 2025,
#   Regular Season 4 Sep 2025, Playoffs 10 Ene 2026,
#   Super Bowl LX 8 Feb 2026 (Levi's Stadium, Santa Clara)
# ============================================================
from datetime import datetime, timezone

TEMPORADAS = {
    2024: {
        "inicio_pretemporada": datetime(2024, 8,  1, 0, 0, tzinfo=timezone.utc),
        "inicio_regular":      datetime(2024, 9,  5, 0, 0, tzinfo=timezone.utc),
        "primer_kickoff":      datetime(2024, 9,  5, 20, 20, tzinfo=timezone.utc),
        "inicio_playoffs":     datetime(2025, 1, 11, 0, 0, tzinfo=timezone.utc),
        "super_bowl":          datetime(2025, 2,  9, 18, 30, tzinfo=timezone.utc),
        "kickoff_descripcion": "KC Chiefs vs Baltimore Ravens",
        "super_bowl_sede":     "Caesars Superdome, Nueva Orleans",
    },
    2025: {
        # Hall of Fame Game: Chargers vs Lions, 31 Jul 2025 (UTC-4 ET → UTC)
        "inicio_pretemporada": datetime(2025, 7, 31, 23, 0, tzinfo=timezone.utc),
        # Regular season kickoff: Cowboys @ Eagles, 4 Sep 2025, 8:20 PM ET
        "inicio_regular":      datetime(2025, 9,  4, 0,  0, tzinfo=timezone.utc),
        "primer_kickoff":      datetime(2025, 9,  4, 0, 20, tzinfo=timezone.utc),  # 20:20 ET = 00:20 UTC+1
        # Playoffs: 10 Jan 2026
        "inicio_playoffs":     datetime(2026, 1, 10, 0, 0, tzinfo=timezone.utc),
        # Super Bowl LX: 8 Feb 2026, Levi's Stadium, Santa Clara CA
        "super_bowl":          datetime(2026, 2,  8, 18, 30, tzinfo=timezone.utc),
        "kickoff_descripcion": "Dallas Cowboys vs Philadelphia Eagles",
        "super_bowl_sede":     "Levi's Stadium, Santa Clara, CA",
    },
    2026: {
        # Estimado — placeholder para post-SB
        "inicio_pretemporada": datetime(2026, 7, 30, 23, 0, tzinfo=timezone.utc),
        "inicio_regular":      datetime(2026, 9,  9, 0,  0, tzinfo=timezone.utc),
        "primer_kickoff":      datetime(2026, 9,  9, 0, 20, tzinfo=timezone.utc),
        "inicio_playoffs":     datetime(2027, 1,  9, 0,  0, tzinfo=timezone.utc),
        "super_bowl":          datetime(2027, 2,  7, 18, 30, tzinfo=timezone.utc),
        "kickoff_descripcion": "Por determinar",
        "super_bowl_sede":     "Por determinar",
    },
}


def obtener_fechas_temporada_actual() -> dict:
    from datetime import datetime, timezone
    ahora = datetime.now(timezone.utc)
    anio  = ahora.year
    # Antes de agosto → temporada del año anterior
    if ahora.month < 7:
        anio -= 1
    return TEMPORADAS.get(anio, TEMPORADAS[2025])
