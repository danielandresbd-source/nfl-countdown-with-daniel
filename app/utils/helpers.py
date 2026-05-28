import logging
import os
from app.utils.constants import MAPA_ESTADOS_API, ESTADO_PROGRAMADO


def configurar_logger(nombre, archivo):
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger(nombre)
    if logger.handlers:
        return logger
    logger.setLevel(logging.DEBUG)
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    fh = logging.FileHandler(f"logs/{archivo}", encoding="utf-8")
    fh.setFormatter(fmt)
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(fh)
    logger.addHandler(ch)
    return logger


logger_api = configurar_logger("nfl.api", "api_logs.txt")
logger_error = configurar_logger("nfl.error", "error_logs.txt")
logger_notif = configurar_logger("nfl.notif", "notification_logs.txt")


def respuesta_exito(msg, datos=None):
    r = {"exito": True, "mensaje": msg}
    if datos:
        r["datos"] = datos
    return r


def respuesta_error(msg, codigo=400):
    return {"exito": False, "mensaje": msg, "codigo": codigo}


def mapear_estado_partido(estado_api):
    return MAPA_ESTADOS_API.get((estado_api or "").lower(), ESTADO_PROGRAMADO)


def construir_clave_cache(endpoint, params=None):
    if not params:
        return endpoint
    return endpoint + ":" + "_".join(f"{k}={v}" for k, v in sorted(params.items()))


def formatear_marcador(local, visitante):
    if local is None or visitante is None:
        return "— : —"
    return f"{local} - {visitante}"


def get_mock_teams():
    return [
        {"id": 1, "nombre": "Kansas City Chiefs", "conferencia": "AFC", "division": "AFC West"},
        {"id": 2, "nombre": "Buffalo Bills", "conferencia": "AFC", "division": "AFC East"},
        {"id": 3, "nombre": "Miami Dolphins", "conferencia": "AFC", "division": "AFC East"},
        {"id": 4, "nombre": "New England Patriots", "conferencia": "AFC", "division": "AFC East"},
        {"id": 5, "nombre": "New York Jets", "conferencia": "AFC", "division": "AFC East"},
        {"id": 6, "nombre": "Baltimore Ravens", "conferencia": "AFC", "division": "AFC North"},
        {"id": 7, "nombre": "Cincinnati Bengals", "conferencia": "AFC", "division": "AFC North"},
        {"id": 8, "nombre": "Cleveland Browns", "conferencia": "AFC", "division": "AFC North"},
        {"id": 9, "nombre": "Pittsburgh Steelers", "conferencia": "AFC", "division": "AFC North"},
        {"id": 10, "nombre": "Houston Texans", "conferencia": "AFC", "division": "AFC South"},
        {"id": 11, "nombre": "Indianapolis Colts", "conferencia": "AFC", "division": "AFC South"},
        {"id": 12, "nombre": "Jacksonville Jaguars", "conferencia": "AFC", "division": "AFC South"},
        {"id": 13, "nombre": "Tennessee Titans", "conferencia": "AFC", "division": "AFC South"},
        {"id": 14, "nombre": "Denver Broncos", "conferencia": "AFC", "division": "AFC West"},
        {"id": 15, "nombre": "Las Vegas Raiders", "conferencia": "AFC", "division": "AFC West"},
        {"id": 16, "nombre": "Los Angeles Chargers", "conferencia": "AFC", "division": "AFC West"},
        {"id": 17, "nombre": "Dallas Cowboys", "conferencia": "NFC", "division": "NFC East"},
        {"id": 18, "nombre": "New York Giants", "conferencia": "NFC", "division": "NFC East"},
        {"id": 19, "nombre": "Philadelphia Eagles", "conferencia": "NFC", "division": "NFC East"},
        {"id": 20, "nombre": "Washington Commanders", "conferencia": "NFC", "division": "NFC East"},
        {"id": 21, "nombre": "Chicago Bears", "conferencia": "NFC", "division": "NFC North"},
        {"id": 22, "nombre": "Detroit Lions", "conferencia": "NFC", "division": "NFC North"},
        {"id": 23, "nombre": "Green Bay Packers", "conferencia": "NFC", "division": "NFC North"},
        {"id": 24, "nombre": "Minnesota Vikings", "conferencia": "NFC", "division": "NFC North"},
        {"id": 25, "nombre": "Atlanta Falcons", "conferencia": "NFC", "division": "NFC South"},
        {"id": 26, "nombre": "Carolina Panthers", "conferencia": "NFC", "division": "NFC South"},
        {"id": 27, "nombre": "New Orleans Saints", "conferencia": "NFC", "division": "NFC South"},
        {"id": 28, "nombre": "Tampa Bay Buccaneers", "conferencia": "NFC", "division": "NFC South"},
        {"id": 29, "nombre": "Arizona Cardinals", "conferencia": "NFC", "division": "NFC West"},
        {"id": 30, "nombre": "Los Angeles Rams", "conferencia": "NFC", "division": "NFC West"},
        {"id": 31, "nombre": "San Francisco 49ers", "conferencia": "NFC", "division": "NFC West"},
        {"id": 32, "nombre": "Seattle Seahawks", "conferencia": "NFC", "division": "NFC West"},
    ]
