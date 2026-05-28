# ============================================================
# tests/test_auth.py — Tests de autenticación
# NFL Countdown with Daniel
# ============================================================
# Este archivo contiene pruebas para las funcionalidades de autenticación
def test_login_page_carga(client):
    assert client.get("/auth/login").status_code == 200


def test_register_page_carga(client):
    assert client.get("/auth/register").status_code == 200


def test_registro_exitoso(client):
    r = client.post(
        "/auth/register",
        data={"nombre": "Daniel Brito", "correo": "daniel@nfl.com", "contrasena": "Test1234"},
        follow_redirects=True,
    )
    assert r.status_code == 200


def test_login_exitoso(client):
    client.post(
        "/auth/register",
        data={"nombre": "Daniel Brito", "correo": "login@nfl.com", "contrasena": "Test1234"},
    )
    r = client.post(
        "/auth/login",
        data={"correo": "login@nfl.com", "contrasena": "Test1234"},
        follow_redirects=True,
    )
    assert r.status_code == 200


def test_login_contrasena_incorrecta(client):
    client.post(
        "/auth/register",
        data={"nombre": "Daniel Brito", "correo": "wrong@nfl.com", "contrasena": "Test1234"},
    )
    r = client.post(
        "/auth/login",
        data={"correo": "wrong@nfl.com", "contrasena": "MalaClave99"},
        follow_redirects=True,
    )
    assert r.status_code == 200
    assert b"incorrectas" in r.data


def test_redirige_sin_login(client):
    assert client.get("/countdown/").status_code == 302


def test_registro_correo_duplicado(client):
    data = {"nombre": "Daniel Brito", "correo": "dup@nfl.com", "contrasena": "Test1234"}
    client.post("/auth/register", data=data)
    r = client.post("/auth/register", data=data, follow_redirects=True)
    assert r.status_code == 200
    assert b"registrado" in r.data


def test_logout(client):
    client.post(
        "/auth/register",
        data={"nombre": "Daniel Brito", "correo": "out@nfl.com", "contrasena": "Test1234"},
    )
    client.post("/auth/login", data={"correo": "out@nfl.com", "contrasena": "Test1234"})
    r = client.get("/auth/logout", follow_redirects=True)
    assert r.status_code == 200
