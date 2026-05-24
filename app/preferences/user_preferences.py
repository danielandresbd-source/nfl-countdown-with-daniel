# ============================================================
# app/preferences/user_preferences.py — Preferencias de usuario
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

from app.database import queries, database_manager as db
from app.cache.cache_manager import cache
from app.utils.validators import validar_id_entero


def obtener_preferencias(id_usuario: int) -> dict:
    """
    Retorna las preferencias de un usuario.

    Returns:
        Diccionario con las preferencias, o valores por defecto si no existen.
    """
    clave = f"prefs:{id_usuario}"
    datos_cache = cache.get(clave)
    if datos_cache is not None:
        return datos_cache

    fila = queries.obtener_preferencias(id_usuario)
    if fila:
        prefs = dict(fila)
        cache.set(clave, prefs, ttl=3600)
        return prefs

    # Si no existen (no debería pasar), crearlas por defecto
    queries.crear_preferencias_defecto(id_usuario)
    return {
        "notificaciones_activas": 1,
        "id_equipo_favorito": None,
        "id_jugador_favorito": None,
    }


def actualizar_equipo_favorito(id_usuario: int, id_equipo: int) -> dict:
    """
    Actualiza el equipo favorito del usuario.

    Returns:
        {"exito": True} o {"exito": False, "mensaje": str}
    """
    ok, msg = validar_id_entero(id_equipo, "ID de equipo")
    if not ok:
        return {"exito": False, "mensaje": msg}

    # Verificar que el equipo existe
    equipo = db.ejecutar_lectura_uno(
        "SELECT id_equipo FROM equipos WHERE id_equipo = ?", (id_equipo,)
    )
    if equipo is None:
        return {"exito": False, "mensaje": "Equipo no encontrado."}

    queries.actualizar_equipo_favorito(id_usuario, id_equipo)
    cache.invalidar(f"prefs:{id_usuario}")
    return {"exito": True, "mensaje": "Equipo favorito actualizado."}


def actualizar_jugador_favorito(id_usuario: int, id_jugador: int) -> dict:
    """Actualiza el jugador favorito del usuario."""
    ok, msg = validar_id_entero(id_jugador, "ID de jugador")
    if not ok:
        return {"exito": False, "mensaje": msg}

    jugador = db.ejecutar_lectura_uno(
        "SELECT id_jugador FROM jugadores WHERE id_jugador = ?", (id_jugador,)
    )
    if jugador is None:
        return {"exito": False, "mensaje": "Jugador no encontrado."}

    queries.actualizar_jugador_favorito(id_usuario, id_jugador)
    cache.invalidar(f"prefs:{id_usuario}")
    return {"exito": True, "mensaje": "Jugador favorito actualizado."}


def alternar_notificaciones(id_usuario: int, activas: bool) -> dict:
    """Activa o desactiva las notificaciones push del usuario."""
    queries.alternar_notificaciones(id_usuario, activas)
    cache.invalidar(f"prefs:{id_usuario}")
    estado = "activadas" if activas else "desactivadas"
    return {"exito": True, "mensaje": f"Notificaciones {estado}."}


def obtener_equipos_disponibles() -> list:
    """Retorna todos los equipos para el selector de favoritos."""
    filas = db.ejecutar_lectura(
        "SELECT id_equipo, nombre, conferencia, division FROM equipos ORDER BY conferencia, nombre"
    )
    return [dict(f) for f in filas]


def obtener_jugadores_equipo(id_equipo: int) -> list:
    """Retorna los jugadores de un equipo para el selector de favoritos."""
    filas = db.ejecutar_lectura(
        "SELECT id_jugador, nombre, posicion, numero "
        "FROM jugadores WHERE id_equipo = ? "
        "ORDER BY posicion, nombre",
        (id_equipo,),
    )
    return [dict(f) for f in filas]
