from flask import Blueprint, render_template, jsonify
from app.auth.session_manager import login_required
from app.countdown.nfl_countdown import calcular_countdown

countdown_bp = Blueprint("countdown", __name__)


@countdown_bp.route("/")
@countdown_bp.route("/index")
@login_required
def index():
    return render_template("index.html", countdown=calcular_countdown())


@countdown_bp.route("/api/datos")
@login_required
def api_datos():
    return jsonify(calcular_countdown())
