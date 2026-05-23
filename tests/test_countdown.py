# ============================================================
# tests/test_countdown.py — Tests del módulo countdown
# ============================================================
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.countdown.nfl_countdown  import calcular_countdown
from app.countdown.season_dates   import obtener_fechas_temporada_actual
from app.utils.date_utils         import formatear_countdown
from datetime import timedelta

def test_calcular_countdown_retorna_dict():
    cd = calcular_countdown()
    assert isinstance(cd, dict)
    assert 'fase'     in cd
    assert 'etiqueta' in cd
    assert 'tiempo'   in cd

def test_tiempo_tiene_campos():
    cd = calcular_countdown()
    t  = cd['tiempo']
    for campo in ['dias','horas','minutos','segundos','total_segundos']:
        assert campo in t, f"Falta campo: {campo}"

def test_tiempo_positivo():
    cd = calcular_countdown()
    assert cd['tiempo']['total_segundos'] >= 0

def test_fase_valida():
    fases_validas = {'OFFSEASON','PRETEMPORADA','TEMPORADA_REGULAR','PLAYOFFS','POST_SUPERBOWL'}
    cd = calcular_countdown()
    assert cd['fase'] in fases_validas

def test_formatear_countdown_basico():
    t = formatear_countdown(timedelta(days=10, hours=5, minutes=30, seconds=15))
    assert t['dias']    == 10
    assert t['horas']   == 5
    assert t['minutos'] == 30
    assert t['segundos'] == 15

def test_fechas_temporada_2025():
    fechas = obtener_fechas_temporada_actual()
    assert 'inicio_regular'  in fechas
    assert 'super_bowl'      in fechas
    assert 'inicio_playoffs' in fechas
