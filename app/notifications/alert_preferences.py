# app/notifications/alert_preferences.py — Preferencias de alerta
from app.database import queries


def obtener_preferencias_alerta(id_usuario):
    return queries.obtener_preferencias(id_usuario)
