# ============================================================
# tests/test_calendar.py — Tests del calendario
# ============================================================
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.calendar.filters import filtrar_por_equipo, filtrar_por_estado
from app.calendar.weekly_navigation import obtener_info_semana, semana_siguiente, semana_anterior
from app.utils.constants import ESTADO_EN_VIVO, ESTADO_PROGRAMADO

PARTIDOS_MOCK = [
    {
        "equipo_local": "Kansas City Chiefs",
        "alias_local": "KC",
        "equipo_visitante": "Buffalo Bills",
        "alias_visitante": "BUF",
        "estado": ESTADO_EN_VIVO,
        "marcador_local": 21,
        "marcador_visitante": 17,
        "estadio": "Arrowhead Stadium",
        "id_partido": "001",
        "fecha_str": "2025-09-04",
        "tipo": "regular",
    },
    {
        "equipo_local": "Philadelphia Eagles",
        "alias_local": "PHI",
        "equipo_visitante": "Dallas Cowboys",
        "alias_visitante": "DAL",
        "estado": ESTADO_PROGRAMADO,
        "marcador_local": None,
        "marcador_visitante": None,
        "estadio": "Lincoln Financial Field",
        "id_partido": "002",
        "fecha_str": "2025-09-04",
        "tipo": "regular",
    },
]


def test_filtrar_por_equipo_nombre_completo():
    r = filtrar_por_equipo(PARTIDOS_MOCK, "Kansas City Chiefs")
    assert len(r) == 1
    assert r[0]["equipo_local"] == "Kansas City Chiefs"


def test_filtrar_por_equipo_alias():
    r = filtrar_por_equipo(PARTIDOS_MOCK, "DAL")
    assert len(r) == 1


def test_filtrar_por_equipo_sin_resultados():
    r = filtrar_por_equipo(PARTIDOS_MOCK, "New York Giants")
    assert len(r) == 0


def test_filtrar_por_estado_en_vivo():
    r = filtrar_por_estado(PARTIDOS_MOCK, ESTADO_EN_VIVO)
    assert len(r) == 1


def test_semana_siguiente():
    assert semana_siguiente(1) == 2
    assert semana_siguiente(18) == 19
    assert semana_siguiente(22) == 22  # Máximo


def test_semana_anterior():
    assert semana_anterior(5) == 4
    assert semana_anterior(1) == 1  # Mínimo


def test_info_semana_regular():
    info = obtener_info_semana(1)
    assert info["numero"] == 1
    assert info["etiqueta"] == "Semana 1"
    assert info["es_playoffs"] is False


def test_info_semana_playoffs():
    info = obtener_info_semana(19)
    assert info["etiqueta"] == "Wild Card"
    assert info["es_playoffs"] is True
