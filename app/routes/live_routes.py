from flask import Blueprint, render_template, jsonify
from app.auth.session_manager import login_required
from app.live_games.live_scores  import obtener_marcadores_en_vivo
from app.live_games.game_events  import obtener_eventos_partido
from app.live_games.game_status  import obtener_estado_partido

live_bp = Blueprint("live", __name__)

@live_bp.route("/")
@login_required
def index():
    return render_template("live.html", partidos=obtener_marcadores_en_vivo())

@live_bp.route("/api/scores")
@login_required
def api_scores():
    return jsonify(obtener_marcadores_en_vivo())

@live_bp.route("/api/events/<string:id_partido>")
@login_required
def api_events(id_partido):
    return jsonify(obtener_eventos_partido(id_partido))
