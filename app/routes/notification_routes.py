from flask import Blueprint, render_template, request, jsonify, session
from app.auth.session_manager import login_required
from app.notifications.notification_history import obtener_historial, marcar_leida, contar_no_leidas
from app.database import queries

notification_bp = Blueprint("notifications", __name__)


@notification_bp.route("/")
@login_required
def index():
    uid = session["id_usuario"]
    return render_template(
        "notifications.html", notificaciones=obtener_historial(uid), no_leidas=contar_no_leidas(uid)
    )


@notification_bp.route("/<int:id_notif>/leer", methods=["POST"])
@login_required
def marcar_leida_view(id_notif):
    marcar_leida(id_notif, session["id_usuario"])
    return jsonify({"exito": True})


@notification_bp.route("/api/no-leidas")
@login_required
def api_no_leidas():
    return jsonify({"total": contar_no_leidas(session["id_usuario"])})


@notification_bp.route("/registrar-token", methods=["POST"])
@login_required
def registrar_token():
    token = (request.json or {}).get("token", "")
    if token:
        queries.guardar_token_fcm(session["id_usuario"], token)
        return jsonify({"exito": True})
    return jsonify({"exito": False}), 400
