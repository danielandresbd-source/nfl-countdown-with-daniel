# ============================================================
# tests/test_notifications.py — Tests de notificaciones
# ============================================================
# tests/test_notifications.py
import pytest
from app.notifications.notification_history import (
    guardar_notificacion, obtener_historial, contar_no_leidas
)

def test_historial_usuario_inexistente(app):
    with app.app_context():
        r = obtener_historial(9999)
        assert r == []

def test_no_leidas_usuario_inexistente(app):
    with app.app_context():
        assert contar_no_leidas(9999) == 0

def test_guardar_y_obtener_notificacion(app):
    with app.app_context():
        from app.database import database_manager as dm
        # Crear usuario usando el sistema de registro (no insertar directo)
        from werkzeug.security import generate_password_hash
        pw = generate_password_hash("Test1234")
        dm.ejecutar_consulta(
            "INSERT INTO usuarios (nombre, correo, password_hash) VALUES (?, ?, ?)",
            ("Daniel Test", "notif@test.com", pw)
        )
        fila = dm.ejecutar_lectura_uno(
            "SELECT id_usuario FROM usuarios WHERE correo=?",
            ("notif@test.com",)
        )
        uid = fila["id_usuario"]
        guardar_notificacion(uid, "touchdown", "¡Touchdown!")
        historial = obtener_historial(uid)
        assert len(historial) == 1
        assert historial[0]["tipo"] == "touchdown"

def test_contar_no_leidas(app):
    with app.app_context():
        from app.database import database_manager as dm
        from werkzeug.security import generate_password_hash
        pw = generate_password_hash("Test1234")
        dm.ejecutar_consulta(
            "INSERT INTO usuarios (nombre, correo, password_hash) VALUES (?, ?, ?)",
            ("Daniel Test2", "notif2@test.com", pw)
        )
        fila = dm.ejecutar_lectura_uno(
            "SELECT id_usuario FROM usuarios WHERE correo=?",
            ("notif2@test.com",)
        )
        uid = fila["id_usuario"]
        guardar_notificacion(uid, "trade", "Nuevo trade")
        guardar_notificacion(uid, "lesion", "Lesión reportada")
        assert contar_no_leidas(uid) == 2

def test_notifications_page_carga(authenticated_client):
    r = authenticated_client.get('/notifications/')
    assert r.status_code == 200