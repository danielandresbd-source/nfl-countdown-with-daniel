# ============================================================
# app/api/api_client.py — Cliente HTTP base para APIs deportivas
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

import time
import requests
from typing import Any, Optional
from flask import current_app

from app.cache.cache_manager import cache
from app.utils.helpers import logger_api, logger_error, construir_clave_cache
from app.utils.constants import TTL_MAP


def get_data(endpoint: str, params: Optional[dict] = None) -> dict:
    """
    Obtiene datos de la API deportiva con estrategia Cache-First.

    Flujo:
        1. Consultar caché — si hay dato vigente, retornarlo.
        2. Llamar a la API con reintentos y backoff exponencial.
        3. Guardar el resultado en caché con el TTL correspondiente.
        4. En caso de fallo total, retornar caché expirada (degradación).

    Args:
        endpoint: Ruta del recurso API (ej. "games/live").
        params:   Parámetros de query opcionales.

    Returns:
        Diccionario con los datos, o {} si todo falla.
    """
    # ── 1. Intentar desde caché ──────────────────────────────
    clave = construir_clave_cache(endpoint, params)
    dato_cacheado = cache.get(clave)
    if dato_cacheado is not None:
        logger_api.debug(f"[CACHÉ HIT] {clave}")
        return dato_cacheado

    # ── 2. Verificar si tenemos API key configurada ──────────
    api_key  = current_app.config.get("NFL_API_KEY", "")
    base_url = current_app.config.get("NFL_API_BASE_URL", "")
    timeout  = current_app.config.get("NFL_API_TIMEOUT", 10)
    max_ret  = current_app.config.get("NFL_API_MAX_RETRIES", 3)

    if not api_key:
        logger_api.warning("NFL_API_KEY no configurada. Retornando datos mock.")
        return _datos_mock(endpoint)

    # ── 3. Llamar a la API con reintentos ────────────────────
    url = f"{base_url}/{endpoint}"
    headers = {"Authorization": f"Bearer {api_key}"}

    for intento in range(max_ret):
        try:
            logger_api.info(f"[API REQUEST] {url} (intento {intento + 1}/{max_ret})")

            respuesta = requests.get(
                url,
                headers=headers,
                params=params or {},
                timeout=timeout
            )
            respuesta.raise_for_status()  # Lanza excepción si status >= 400

            dato = respuesta.json()

            # ── 4. Guardar en caché con TTL adecuado ─────────
            # Buscar TTL por endpoint (match parcial)
            ttl = 60  # Valor por defecto
            for clave_ttl, valor_ttl in TTL_MAP.items():
                if clave_ttl in endpoint:
                    ttl = valor_ttl
                    break

            cache.set(clave, dato, ttl=ttl)
            logger_api.info(f"[API OK] {endpoint} — TTL: {ttl}s")
            return dato

        except requests.exceptions.Timeout:
            espera = 2 ** (intento + 1)
            logger_error.warning(f"[TIMEOUT] {endpoint} — Reintentando en {espera}s")
            time.sleep(espera)

        except requests.exceptions.HTTPError as e:
            codigo = e.response.status_code if e.response else "?"
            if codigo == 429:
                # Rate limit — esperar más tiempo
                logger_error.warning(f"[RATE LIMIT] {endpoint} — Esperando 60s")
                time.sleep(60)
            else:
                logger_error.error(f"[HTTP ERROR {codigo}] {endpoint}: {e}")
                break  # Errores 4xx no se reintentan

        except requests.exceptions.ConnectionError as e:
            espera = 2 ** (intento + 1)
            logger_error.warning(f"[CONEXIÓN] {endpoint}: {e} — Reintentando en {espera}s")
            time.sleep(espera)

        except requests.exceptions.JSONDecodeError as e:
            logger_error.error(f"[JSON INVÁLIDO] {endpoint}: {e}")
            break

    # ── 5. Degradación elegante: retornar caché expirada ─────
    dato_expirado = cache.get_expirado(clave)
    if dato_expirado:
        logger_error.warning(f"[DEGRADACIÓN] {endpoint} — Usando caché expirada")
        return dato_expirado

    logger_error.error(f"[FALLO TOTAL] {endpoint} — Sin datos disponibles")
    return {}


def _datos_mock(endpoint: str) -> dict:
    """
    Retorna datos de ejemplo cuando no hay API key configurada.
    Permite desarrollar y probar la UI sin necesidad de credenciales.
    """
    from app.utils.helpers import get_mock_teams

    if "teams" in endpoint:
        return {"teams": get_mock_teams()}

    if "games/live" in endpoint:
        return {
            "games": [
                {
                    "id": "mock-001",
                    "status": "inprogress",
                    "home": {"name": "Kansas City Chiefs", "alias": "KC"},
                    "away": {"name": "Buffalo Bills", "alias": "BUF"},
                    "home_points": 21,
                    "away_points": 17,
                    "quarter": 3,
                    "clock": "8:42",
                    "possession": "KC",
                    "venue": {"name": "Arrowhead Stadium"}
                }
            ]
        }

    if "schedule" in endpoint:
        return {
            "games": [
                {
                    "id": f"mock-{i:03d}",
                    "scheduled": "2024-09-05T20:20:00Z",
                    "status": "scheduled",
                    "home": {"name": "Kansas City Chiefs"},
                    "away": {"name": "Baltimore Ravens"},
                    "home_points": None,
                    "away_points": None,
                    "venue": {"name": "Arrowhead Stadium"}
                }
                for i in range(1, 9)
            ]
        }

    return {}
