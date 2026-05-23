# ============================================================
# app/database/models.py — Schema SQL + clase User
# NFL Countdown with Daniel — Sin Flask-Login
# ============================================================
from app.database import database_manager as db

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario      INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre          TEXT    NOT NULL,
    correo          TEXT    UNIQUE NOT NULL,
    password_hash   TEXT    NOT NULL,
    fecha_registro  TEXT    DEFAULT (datetime('now')),
    sesion_activa   INTEGER DEFAULT 0,
    proveedor_oauth TEXT    DEFAULT NULL
);
CREATE TABLE IF NOT EXISTS equipos (
    id_equipo            INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre               TEXT NOT NULL,
    conferencia          TEXT NOT NULL,
    division             TEXT NOT NULL,
    entrenador_principal TEXT,
    record_victorias     INTEGER DEFAULT 0,
    record_derrotas      INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS jugadores (
    id_jugador    INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre        TEXT NOT NULL,
    posicion      TEXT,
    numero        INTEGER,
    estado_lesion TEXT DEFAULT 'activo',
    id_equipo     INTEGER REFERENCES equipos(id_equipo)
);
CREATE TABLE IF NOT EXISTS partidos (
    id_partido          INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha               TEXT NOT NULL,
    semana              INTEGER,
    estadio             TEXT,
    estado              TEXT DEFAULT 'programado',
    marcador_local      INTEGER DEFAULT 0,
    marcador_visitante  INTEGER DEFAULT 0,
    id_equipo_local     INTEGER REFERENCES equipos(id_equipo),
    id_equipo_visitante INTEGER REFERENCES equipos(id_equipo),
    cuarto_actual       INTEGER DEFAULT 0,
    tiempo_restante     TEXT DEFAULT '15:00',
    tipo_partido        TEXT DEFAULT 'regular'
);
CREATE TABLE IF NOT EXISTS estadisticas_jugador (
    id_estadistica       INTEGER PRIMARY KEY AUTOINCREMENT,
    id_jugador           INTEGER REFERENCES jugadores(id_jugador),
    id_partido           INTEGER REFERENCES partidos(id_partido),
    yardas_pase          INTEGER DEFAULT 0,
    yardas_terrestre     INTEGER DEFAULT 0,
    yardas_recepcion     INTEGER DEFAULT 0,
    touchdowns           INTEGER DEFAULT 0,
    intercepciones       INTEGER DEFAULT 0,
    sacks                INTEGER DEFAULT 0,
    tackles              INTEGER DEFAULT 0,
    tackles_for_loss     INTEGER DEFAULT 0,
    pases_defendidos     INTEGER DEFAULT 0,
    fumbles_forzados     INTEGER DEFAULT 0,
    acarreos             INTEGER DEFAULT 0,
    recepciones          INTEGER DEFAULT 0,
    field_goals_anotados INTEGER DEFAULT 0,
    field_goals_fallados INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS estadisticas_equipo (
    id_estadistica    INTEGER PRIMARY KEY AUTOINCREMENT,
    id_equipo         INTEGER REFERENCES equipos(id_equipo),
    id_partido        INTEGER REFERENCES partidos(id_partido),
    yardas_totales    INTEGER DEFAULT 0,
    yardas_pase       INTEGER DEFAULT 0,
    yardas_terrestre  INTEGER DEFAULT 0,
    primeros_downs    INTEGER DEFAULT 0,
    conversiones_3rd  INTEGER DEFAULT 0,
    tiempo_posesion   TEXT DEFAULT '00:00',
    turnovers         INTEGER DEFAULT 0,
    sacks_permitidos  INTEGER DEFAULT 0,
    penalizaciones    INTEGER DEFAULT 0,
    puntos_totales    INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS notificaciones (
    id_notificacion INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario      INTEGER REFERENCES usuarios(id_usuario),
    tipo            TEXT NOT NULL,
    mensaje         TEXT NOT NULL,
    fecha_envio     TEXT DEFAULT (datetime('now')),
    leida           INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS preferencias (
    id_preferencia         INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario             INTEGER UNIQUE REFERENCES usuarios(id_usuario),
    notificaciones_activas INTEGER DEFAULT 1,
    id_equipo_favorito     INTEGER DEFAULT NULL REFERENCES equipos(id_equipo),
    id_jugador_favorito    INTEGER DEFAULT NULL REFERENCES jugadores(id_jugador)
);
CREATE TABLE IF NOT EXISTS fcm_tokens (
    id_token    INTEGER PRIMARY KEY AUTOINCREMENT,
    id_usuario  INTEGER UNIQUE REFERENCES usuarios(id_usuario),
    token       TEXT NOT NULL,
    actualizado TEXT DEFAULT (datetime('now'))
);
"""

class User:
    """Modelo de usuario simple (sin Flask-Login)."""
    def __init__(self, row):
        self.id              = row["id_usuario"]
        self.nombre          = row["nombre"]
        self.correo          = row["correo"]
        self.password_hash   = row["password_hash"]
        self.proveedor_oauth = row["proveedor_oauth"]

    @classmethod
    def get_by_id(cls, user_id):
        fila = db.ejecutar_lectura_uno("SELECT * FROM usuarios WHERE id_usuario=?", (user_id,))
        return cls(fila) if fila else None

    @classmethod
    def get_by_correo(cls, correo):
        fila = db.ejecutar_lectura_uno("SELECT * FROM usuarios WHERE correo=?", (correo.lower().strip(),))
        return cls(fila) if fila else None
