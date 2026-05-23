# ============================================================
# tests/test_notifications.py — Tests de notificaciones
# ============================================================
import sys, os, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

spec = importlib.util.spec_from_file_location('main_app', os.path.join(os.path.dirname(__file__), '..', 'app.py'))
mod  = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

import pytest

@pytest.fixture
def app_ctx():
    app = mod.create_app('testing')
    with app.app_context():
        from app.database import database_manager as dm
        dm.configure(':memory:')
        from app.database.database_manager import init_db
        init_db()
        yield app

def test_historial_vacio(app_ctx):
    from app.notifications.notification_history import obtener_historial
    resultado = obtener_historial(9999)  # Usuario inexistente
    assert resultado == []

def test_contar_no_leidas_usuario_inexistente(app_ctx):
    from app.notifications.notification_history import contar_no_leidas
    assert contar_no_leidas(9999) == 0

def test_guardar_y_obtener_notificacion(app_ctx):
    from app.database import database_manager as dm
    from app.notifications.notification_history import guardar_notificacion, obtener_historial
    # Insertar usuario de prueba
    dm.ejecutar_consulta(
        "INSERT INTO usuarios (nombre,correo,password_hash) VALUES (?,?,?)",
        ("Test","notif@test.com","hash")
    )
    uid = dm.ejecutar_lectura_uno("SELECT id_usuario FROM usuarios WHERE correo=?",("notif@test.com",))["id_usuario"]
    guardar_notificacion(uid, "touchdown", "¡Touchdown de prueba!")
    historial = obtener_historial(uid)
    assert len(historial) == 1
    assert historial[0]["tipo"] == "touchdown"
