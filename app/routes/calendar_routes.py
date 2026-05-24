from flask import Blueprint, render_template, request, redirect, url_for
from app.auth.session_manager import login_required
from app.calendar.schedule import obtener_calendario_semanal, obtener_semana_actual
from app.calendar.filters import filtrar_por_equipo, filtrar_por_estado
from app.calendar.weekly_navigation import obtener_info_semana, semana_siguiente, semana_anterior
from app.utils.constants import TEMPORADA_ACTUAL

calendar_bp = Blueprint("calendar", __name__)


@calendar_bp.route("/")
@login_required
def index():
    return redirect(url_for("calendar.semana", semana=obtener_semana_actual()))


@calendar_bp.route("/<int:semana>")
@login_required
def semana(semana):
    anio = request.args.get("anio", TEMPORADA_ACTUAL, type=int)
    partidos = obtener_calendario_semanal(semana, anio)
    filtro_equipo = request.args.get("equipo")
    filtro_estado = request.args.get("estado")
    if filtro_equipo:
        partidos = filtrar_por_equipo(partidos, filtro_equipo)
    if filtro_estado:
        partidos = filtrar_por_estado(partidos, filtro_estado)
    return render_template(
        "calendar.html",
        partidos=partidos,
        info_semana=obtener_info_semana(semana),
        semana_sig=semana_siguiente(semana),
        semana_ant=semana_anterior(semana),
        semana_actual_num=semana,
        filtro_equipo=filtro_equipo or "",
        anio=anio,
    )


@calendar_bp.route("/partido/<string:id_partido>")
@login_required
def detalle_partido(id_partido):
    from app.api import api_client
    from app.live_games.game_events import obtener_eventos_partido
    from app.live_games.game_status import obtener_estado_partido

    return render_template(
        "game_detail.html",
        partido=api_client.get_data(f"games/{id_partido}/summary"),
        eventos=obtener_eventos_partido(id_partido),
        estado=obtener_estado_partido(id_partido),
    )
