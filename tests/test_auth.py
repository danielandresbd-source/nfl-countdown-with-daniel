# ============================================================
# tests/test_auth.py — Tests de autenticación
# NFL Countdown with Daniel
# ============================================================
import sys, os, importlib.util
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

spec = importlib.util.spec_from_file_location('main_app', os.path.join(os.path.dirname(__file__), '..', 'app.py'))
mod  = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

import pytest

@pytest.fixture
def client():
    app = mod.create_app('testing')
    app.config['DATABASE_URI'] = ':memory:'
    with app.test_client() as c:
        yield c

def test_login_page_loads(client):
    r = client.get('/auth/login')
    assert r.status_code == 200

def test_register_page_loads(client):
    r = client.get('/auth/register')
    assert r.status_code == 200

def test_register_and_login(client):
    # Registro
    r = client.post('/auth/register', data={
        'nombre': 'Daniel Test',
        'correo': 'daniel@test.com',
        'contrasena': 'Test1234'
    }, follow_redirects=True)
    assert r.status_code == 200

    # Login
    r = client.post('/auth/login', data={
        'correo': 'daniel@test.com',
        'contrasena': 'Test1234'
    }, follow_redirects=True)
    assert r.status_code == 200

def test_login_bad_password(client):
    client.post('/auth/register', data={
        'nombre': 'Daniel','correo': 'x@x.com','contrasena': 'Pass1234'
    })
    r = client.post('/auth/login', data={
        'correo': 'x@x.com', 'contrasena': 'wrongpass'
    }, follow_redirects=True)
    assert r.status_code == 200

def test_redirect_sin_login(client):
    r = client.get('/countdown/')
    assert r.status_code == 302  # Redirige al login
