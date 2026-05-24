from flask import Blueprint, render_template, request, jsonify
from app.auth.session_manager import login_required
from app.statistics.player_stats import obtener_estadisticas_jugador
from app.statistics.rankings import obtener_lideres, obtener_categorias_disponibles
from app.database import database_manager as db

stats_bp = Blueprint("stats", __name__)


@stats_bp.route("/")
@login_required
def index():
    categorias = obtener_categorias_disponibles()
    lideres_td = obtener_lideres("touchdowns", 5)
    return render_template(
        "statistics.html", categorias=categorias, lideres_td=lideres_td, tipo="general"
    )


@stats_bp.route("/jugador/<int:id_jugador>")
@login_required
def jugador(id_jugador):
    stats = obtener_estadisticas_jugador(id_jugador)
    info = db.ejecutar_lectura_uno(
        "SELECT j.*, e.nombre AS equipo "
        "FROM jugadores j LEFT JOIN equipos e "
        "ON j.id_equipo=e.id_equipo "
        "WHERE j.id_jugador=?",
        (id_jugador,),
    )
    return render_template(
        "statistics.html",
        tipo="jugador",
        stats=stats,
        jugador=dict(info) if info else {},
        categorias=obtener_categorias_disponibles(),
        lideres_td=[],
    )


@stats_bp.route("/api/lideres/<categoria>")
@login_required
def api_lideres(categoria):
    return jsonify(
        {
            "categoria": categoria,
            "lideres": obtener_lideres(categoria, request.args.get("limite", 10, type=int)),
        }
    )
