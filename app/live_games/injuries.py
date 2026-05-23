# app/live_games/injuries.py — Lesiones en vivo
from app.api import api_client
from app.cache.cache_manager import cache
from app.database import database_manager as db

def obtener_lesionados_partido(id_partido):
    clave = f"injuries:{id_partido}"
    cached = cache.get(clave)
    if cached: return cached
    datos = api_client.get_data(f"games/{id_partido}/injuries")
    lesionados = [{"nombre": p.get("full_name",""), "equipo": p.get("team",{}).get("alias",""),
                   "posicion": p.get("position",""), "estado": p.get("injury_status",""),
                   "tipo": p.get("injury_desc","")} for p in datos.get("players",[])]
    cache.set(clave, lesionados, ttl=300)
    return lesionados

def actualizar_estado_lesion(id_jugador, estado):
    estados_ok = {"activo","IR","day-to-day","PUP","NFI","doubtful","questionable"}
    if estado not in estados_ok: return
    db.ejecutar_consulta("UPDATE jugadores SET estado_lesion=? WHERE id_jugador=?", (estado, id_jugador))
    cache.invalidar(f"injuries:jugador:{id_jugador}")
