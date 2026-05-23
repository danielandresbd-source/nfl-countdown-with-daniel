# ============================================================
# app/cache/cache_manager.py — Caché en memoria con TTL
# NFL Countdown with Daniel
# Autor: Daniel Andrés Brito Durán
# Asignatura: Software Development Lifecycles
# ============================================================

import time
import threading
from typing import Any, Optional
from flask import Flask


class CacheManager:
    """
    Gestor de caché en memoria con soporte de TTL por entrada.

    Implementación: diccionario Python protegido por un Lock para
    acceso seguro en entornos multi-hilo (Flask dev server).

    Estrategia:
        - Cache-First: se sirven datos cacheados si están vigentes.
        - Graceful degradation: si la API falla, se pueden retornar
          datos expirados como último recurso.
    """

    def __init__(self):
        # almacen: { clave → {"dato": Any, "expira_en": float} }
        self._almacen: dict = {}
        self._lock = threading.Lock()

    def init_app(self, app: Flask) -> None:
        """Integración con el patrón Flask App Factory."""
        app.extensions["cache_manager"] = self

    # ── Operaciones principales ──────────────────────────────

    def get(self, clave: str) -> Optional[Any]:
        """
        Recupera un dato del caché si existe y no ha expirado.

        Args:
            clave: Identificador del dato.

        Returns:
            El dato almacenado, o None si no existe o está expirado.
        """
        with self._lock:
            entrada = self._almacen.get(clave)
            if entrada is None:
                return None

            if time.time() > entrada["expira_en"]:
                # Entrada expirada — eliminar del almacén
                del self._almacen[clave]
                return None

            return entrada["dato"]

    def set(self, clave: str, dato: Any, ttl: int = 60) -> None:
        """
        Almacena un dato en caché con un TTL determinado.

        Args:
            clave: Identificador del dato.
            dato:  Valor a almacenar.
            ttl:   Tiempo de vida en segundos.
        """
        with self._lock:
            self._almacen[clave] = {
                "dato":      dato,
                "expira_en": time.time() + ttl,
            }

    def invalidar(self, clave: str) -> bool:
        """
        Elimina una entrada específica del caché.

        Returns:
            True si existía y fue eliminada, False si no existía.
        """
        with self._lock:
            if clave in self._almacen:
                del self._almacen[clave]
                return True
            return False

    def invalidar_patron(self, prefijo: str) -> int:
        """
        Elimina todas las entradas cuya clave comienza con 'prefijo'.

        Returns:
            Número de entradas eliminadas.
        """
        with self._lock:
            claves_a_borrar = [k for k in self._almacen if k.startswith(prefijo)]
            for k in claves_a_borrar:
                del self._almacen[k]
            return len(claves_a_borrar)

    def get_expirado(self, clave: str) -> Optional[Any]:
        """
        Recupera un dato aunque haya expirado (graceful degradation).
        Usado cuando la API falla y preferimos datos viejos a nada.

        Returns:
            El dato almacenado (posiblemente expirado) o None.
        """
        with self._lock:
            entrada = self._almacen.get(clave)
            return entrada["dato"] if entrada else None

    def purgar_expiradas(self) -> int:
        """
        Elimina todas las entradas expiradas para liberar memoria.
        Se puede llamar periódicamente desde un scheduler.

        Returns:
            Número de entradas eliminadas.
        """
        ahora = time.time()
        with self._lock:
            claves_expiradas = [
                k for k, v in self._almacen.items()
                if v["expira_en"] < ahora
            ]
            for k in claves_expiradas:
                del self._almacen[k]
            return len(claves_expiradas)

    def limpiar_todo(self) -> None:
        """Vacía completamente el caché (útil en tests)."""
        with self._lock:
            self._almacen.clear()

    def estadisticas(self) -> dict:
        """Retorna estadísticas básicas del caché (para depuración)."""
        ahora = time.time()
        with self._lock:
            total     = len(self._almacen)
            vigentes  = sum(1 for v in self._almacen.values() if v["expira_en"] > ahora)
            expiradas = total - vigentes
            return {
                "total":     total,
                "vigentes":  vigentes,
                "expiradas": expiradas,
            }

    def __repr__(self) -> str:
        stats = self.estadisticas()
        return f"<CacheManager total={stats['total']} vigentes={stats['vigentes']}>"


# ── Instancia singleton (importada por otros módulos) ────────
cache = CacheManager()
