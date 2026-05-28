from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify, session
from app.auth.session_manager import login_required
from app.preferences.user_preferences import (
    obtener_preferencias,
    actualizar_equipo_favorito,
    actualizar_jugador_favorito,
    alternar_notificaciones,
    obtener_equipos_disponibles,
    obtener_jugadores_equipo,
)

preferences_bp = Blueprint("preferences", __name__)


@preferences_bp.route("/")
@login_required
def index():
    uid = session["id_usuario"]
    prefs = obtener_preferencias(uid)
    equipos = obtener_equipos_disponibles()
    jugadores = (
        obtener_jugadores_equipo(prefs.get("id_equipo_favorito") or 0)
        if prefs.get("id_equipo_favorito")
        else []
    )
    return render_template("preferences.html", prefs=prefs, equipos=equipos, jugadores=jugadores)


@preferences_bp.route("/equipo", methods=["POST"])
@login_required
def set_equipo():
    r = actualizar_equipo_favorito(session["id_usuario"], request.form.get("id_equipo", type=int))
    flash(r["mensaje"], "success" if r["exito"] else "danger")
    return redirect(url_for("preferences.index"))


@preferences_bp.route("/jugador", methods=["POST"])
@login_required
def set_jugador():
    r = actualizar_jugador_favorito(session["id_usuario"], request.form.get("id_jugador", type=int))
    flash(r["mensaje"], "success" if r["exito"] else "danger")
    return redirect(url_for("preferences.index"))


@preferences_bp.route("/notificaciones", methods=["POST"])
@login_required
def toggle_notificaciones():
    r = alternar_notificaciones(session["id_usuario"], request.form.get("activas") == "1")
    flash(r["mensaje"], "success")
    return redirect(url_for("preferences.index"))


@preferences_bp.route("/api/jugadores/<int:id_equipo>")
@login_required
def api_jugadores(id_equipo):
    return jsonify(obtener_jugadores_equipo(id_equipo))
