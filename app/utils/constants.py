# ============================================================
# app/utils/constants.py — Constantes globales del sistema
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

# ── TTL de caché por tipo de dato (en segundos) ─────────────
TTL_LIVE_SCORE    = 20       # Marcador en vivo: cambia cada ~20s
TTL_GAME_EVENTS   = 15       # Jugadas/eventos: tiempo real
TTL_GAME_STATS    = 60       # Estadísticas de partido: semi-real
TTL_SCHEDULE      = 1800     # Calendario semanal: 30 minutos
TTL_SEASON_STATS  = 21600    # Estadísticas de temporada: 6 horas
TTL_NEWS          = 900      # Noticias/movimientos: 15 minutos
TTL_TEAM_DATA     = 86400    # Datos de equipo: 24 horas
TTL_PLAYER_DATA   = 86400    # Datos de jugador: 24 horas

# ── Mapa endpoint → TTL (usado por api_client) ───────────────
TTL_MAP = {
    "games/live"   : TTL_LIVE_SCORE,
    "plays"        : TTL_GAME_EVENTS,
    "game_stats"   : TTL_GAME_STATS,
    "schedule"     : TTL_SCHEDULE,
    "season_stats" : TTL_SEASON_STATS,
    "news"         : TTL_NEWS,
    "teams"        : TTL_TEAM_DATA,
    "players"      : TTL_PLAYER_DATA,
}

# ── Estados de partido ───────────────────────────────────────
ESTADO_PROGRAMADO   = "programado"
ESTADO_EN_VIVO      = "en_vivo"
ESTADO_MEDIO_TIEMPO = "medio_tiempo"
ESTADO_FINALIZADO   = "finalizado"

# Mapa de estados API → estados internos
MAPA_ESTADOS_API = {
    "scheduled"  : ESTADO_PROGRAMADO,
    "inprogress" : ESTADO_EN_VIVO,
    "halftime"   : ESTADO_MEDIO_TIEMPO,
    "complete"   : ESTADO_FINALIZADO,
    "closed"     : ESTADO_FINALIZADO,
}

# ── Tipos de partido ─────────────────────────────────────────
TIPO_PRETEMPORADA = "pretemporada"
TIPO_REGULAR      = "regular"
TIPO_PLAYOFFS     = "playoffs"
TIPO_SUPERBOWL    = "superbowl"

# ── Tipos de notificación ────────────────────────────────────
NOTIF_TOUCHDOWN    = "touchdown"
NOTIF_INTERCEPTION = "interception"
NOTIF_FUMBLE_TD    = "fumble_return_td"
NOTIF_FIELD_GOAL   = "field_goal"
NOTIF_LESION       = "lesion"
NOTIF_TRADE        = "trade"
NOTIF_INICIO       = "inicio_partido"
NOTIF_FIN          = "fin_partido"

# Eventos que disparan notificación push inmediata
EVENTOS_CRITICOS = {
    NOTIF_TOUCHDOWN,
    NOTIF_INTERCEPTION,
    NOTIF_FUMBLE_TD,
}

# ── Conferencias y divisiones NFL ────────────────────────────
CONFERENCIAS = ["AFC", "NFC"]

DIVISIONES = {
    "AFC": ["AFC East", "AFC North", "AFC South", "AFC West"],
    "NFC": ["NFC East", "NFC North", "NFC South", "NFC West"],
}

# ── Posiciones de jugadores ──────────────────────────────────
POSICIONES = [
    "QB", "RB", "FB", "WR", "TE",   # Offense
    "OT", "OG", "C",                  # Offensive Line
    "DE", "DT", "LB", "CB", "S",     # Defense
    "K", "P", "LS",                   # Special Teams
]

# ── Paginación ───────────────────────────────────────────────
RESULTADOS_POR_PAGINA = 20
MAX_LIDERES           = 50

# ── Temporadas disponibles ───────────────────────────────────
TEMPORADA_ACTUAL = 2025
