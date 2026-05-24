# tests/conftest.py
import sys, os, importlib.util, pytest, tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp(suffix=".db")
    os.close(db_fd)

    from app.database import database_manager as dm

    dm.configure(db_path)

    path = os.path.join(os.path.dirname(__file__), "..", "app.py")
    spec = importlib.util.spec_from_file_location("main_app", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    application = mod.create_app("testing")
    application.config["SECRET_KEY"] = "test-secret-key-fixed-pytest"

    with application.app_context():
        yield application

    try:
        os.unlink(db_path)
    except Exception:
        pass


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c


@pytest.fixture
def authenticated_client(app):
    with app.test_client() as c:
        c.post(
            "/auth/register",
            data={"nombre": "Daniel Test", "correo": "test@nfl.com", "contrasena": "Test1234"},
            follow_redirects=True,
        )
        c.post(
            "/auth/login",
            data={"correo": "test@nfl.com", "contrasena": "Test1234"},
            follow_redirects=True,
        )
        yield c
