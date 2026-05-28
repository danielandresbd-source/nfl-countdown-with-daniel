# ============================================================
# tests/test_api.py — Tests del cliente API (modo mock)
# ============================================================
import sys, os, importlib.util

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

spec = importlib.util.spec_from_file_location(
    "main_app", os.path.join(os.path.dirname(__file__), "..", "app.py")
)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

import pytest


@pytest.fixture
def app_ctx():
    app = mod.create_app("testing")
    with app.app_context():
        yield app


def test_api_mock_live(app_ctx):
    from app.api.api_client import _datos_mock

    data = _datos_mock("games/live")
    assert "games" in data
    assert len(data["games"]) > 0


def test_api_mock_schedule(app_ctx):
    from app.api.api_client import _datos_mock

    data = _datos_mock("schedule")
    assert "games" in data


def test_api_mock_teams(app_ctx):
    from app.api.api_client import _datos_mock

    data = _datos_mock("teams")
    assert "teams" in data
    assert len(data["teams"]) == 32


def test_get_data_sin_api_key_retorna_mock(app_ctx):
    from app.api.api_client import get_data

    # Sin API key configurada debe retornar mock sin lanzar error
    data = get_data("games/live")
    assert isinstance(data, dict)
