# ============================================================
# app/database/queries.py — Consultas SQL parametrizadas
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.database import database_manager as db

# ── Usuarios ─────────────────────────────────────────────────


def insertar_usuario(
    nombre: str, correo: str, password_hash: str, proveedor_oauth: str = None
) -> int:
    """Inserta un nuevo usuario y retorna su ID."""
    return db.ejecutar_consulta(
        """INSERT INTO usuarios (nombre, correo, password_hash, proveedor_oauth)
           VALUES (?, ?, ?, ?)""",
        (nombre, correo.lower().strip(), password_hash, proveedor_oauth),
    )


def actualizar_sesion_usuario(id_usuario: int, activa: bool) -> None:
    """Marca la sesión del usuario como activa o inactiva."""
    db.ejecutar_consulta(
        "UPDATE usuarios SET sesion_activa = ? WHERE id_usuario = ?",
        (1 if activa else 0, id_usuario),
    )


def correo_existe(correo: str) -> bool:
    """Retorna True si el correo ya está registrado."""
    fila = db.ejecutar_lectura_uno(
        "SELECT id_usuario FROM usuarios WHERE correo = ?", (correo.lower().strip(),)
    )
    return fila is not None


# ── Preferencias ─────────────────────────────────────────────


def crear_preferencias_defecto(id_usuario: int) -> None:
    """Crea el registro de preferencias por defecto para un usuario nuevo."""
    db.ejecutar_consulta(
        """INSERT OR IGNORE INTO preferencias (id_usuario, notificaciones_activas)
           VALUES (?, 1)""",
        (id_usuario,),
    )


def obtener_preferencias(id_usuario: int):
    """Retorna las preferencias de un usuario."""
    return db.ejecutar_lectura_uno("SELECT * FROM preferencias WHERE id_usuario = ?", (id_usuario,))


def actualizar_equipo_favorito(id_usuario: int, id_equipo: int) -> None:
    db.ejecutar_consulta(
        "UPDATE preferencias SET id_equipo_favorito = ? WHERE id_usuario = ?",
        (id_equipo, id_usuario),
    )


def actualizar_jugador_favorito(id_usuario: int, id_jugador: int) -> None:
    db.ejecutar_consulta(
        "UPDATE preferencias SET id_jugador_favorito = ? WHERE id_usuario = ?",
        (id_jugador, id_usuario),
    )


def alternar_notificaciones(id_usuario: int, activas: bool) -> None:
    db.ejecutar_consulta(
        "UPDATE preferencias SET notificaciones_activas = ? WHERE id_usuario = ?",
        (1 if activas else 0, id_usuario),
    )


# ── Notificaciones ────────────────────────────────────────────


def insertar_notificacion(id_usuario: int, tipo: str, mensaje: str) -> int:
    """Guarda una notificación en el historial del usuario."""
    return db.ejecutar_consulta(
        """INSERT INTO notificaciones (id_usuario, tipo, mensaje)
           VALUES (?, ?, ?)""",
        (id_usuario, tipo, mensaje),
    )


def obtener_notificaciones_usuario(id_usuario: int, limite: int = 50):
    """Retorna el historial de notificaciones de un usuario, más recientes primero."""
    return db.ejecutar_lectura(
        """SELECT * FROM notificaciones
           WHERE id_usuario = ?
           ORDER BY fecha_envio DESC
           LIMIT ?""",
        (id_usuario, limite),
    )


def marcar_notificacion_leida(id_notificacion: int, id_usuario: int) -> None:
    """Marca una notificación como leída (valida que pertenezca al usuario)."""
    db.ejecutar_consulta(
        """UPDATE notificaciones SET leida = 1
           WHERE id_notificacion = ? AND id_usuario = ?""",
        (id_notificacion, id_usuario),
    )


def contar_notificaciones_no_leidas(id_usuario: int) -> int:
    """Retorna el número de notificaciones sin leer del usuario."""
    fila = db.ejecutar_lectura_uno(
        "SELECT COUNT(*) AS total FROM notificaciones WHERE id_usuario = ? AND leida = 0",
        (id_usuario,),
    )
    return fila["total"] if fila else 0


# ── Tokens FCM ────────────────────────────────────────────────


def guardar_token_fcm(id_usuario: int, token: str) -> None:
    """Guarda o actualiza el token FCM de un usuario."""
    db.ejecutar_consulta(
        """INSERT INTO fcm_tokens (id_usuario, token, actualizado)
           VALUES (?, ?, datetime('now'))
           ON CONFLICT(id_usuario) DO UPDATE
           SET token=excluded.token,
           actualizado=excluded.actualizado""",
        (id_usuario, token),
    )


def obtener_token_fcm(id_usuario: int) -> str | None:
    """Retorna el token FCM de un usuario."""
    fila = db.ejecutar_lectura_uno(
        "SELECT token FROM fcm_tokens WHERE id_usuario = ?", (id_usuario,)
    )
    return fila["token"] if fila else None


# ── Estadísticas ──────────────────────────────────────────────


def obtener_stats_jugador_temporada(id_jugador: int) -> dict:
    """
    Retorna las estadísticas acumuladas de temporada para un jugador.
    """
    fila = db.ejecutar_lectura_uno(
        """SELECT
             id_jugador,
             SUM(yardas_pase)          AS total_yardas_pase,
             SUM(yardas_terrestre)     AS total_yardas_terrestre,
             SUM(yardas_recepcion)     AS total_yardas_recepcion,
             SUM(touchdowns)           AS total_touchdowns,
             SUM(intercepciones)       AS total_intercepciones,
             SUM(recepciones)          AS total_recepciones,
             SUM(acarreos)             AS total_acarreos,
             SUM(sacks)                AS total_sacks,
             SUM(tackles)              AS total_tackles,
             SUM(field_goals_anotados) AS total_fg_anotados,
             SUM(field_goals_fallados) AS total_fg_fallados,
             COUNT(id_partido)         AS partidos_jugados
           FROM estadisticas_jugador
           WHERE id_jugador = ?
           GROUP BY id_jugador""",
        (id_jugador,),
    )
    return dict(fila) if fila else {}


def obtener_lideres_categoria(columna: str, limite: int = 10) -> list:
    """
    Retorna el ranking de líderes para una categoría estadística.

    Args:
        columna: Nombre de la columna a sumar (ej. 'touchdowns').
        limite:  Número máximo de resultados.
    """
    # Validar columna (whitelist para evitar SQL injection)
    columnas_permitidas = {
        "yardas_pase",
        "yardas_terrestre",
        "yardas_recepcion",
        "touchdowns",
        "intercepciones",
        "sacks",
        "tackles",
        "recepciones",
        "field_goals_anotados",
    }
    if columna not in columnas_permitidas:
        return []

    return db.ejecutar_lectura(
        f"""SELECT
              j.nombre        AS jugador,
              j.posicion      AS posicion,
              e.nombre        AS equipo,
              SUM(ej.{columna}) AS total
            FROM estadisticas_jugador ej
            JOIN jugadores j ON ej.id_jugador = j.id_jugador
            JOIN equipos   e ON j.id_equipo   = e.id_equipo
            GROUP BY ej.id_jugador
            ORDER BY total DESC
            LIMIT ?""",
        (limite,),
    )
