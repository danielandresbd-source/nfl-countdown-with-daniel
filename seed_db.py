"""
seed_db.py — Puebla la base de datos con los 32 equipos NFL.
Ejecutar una sola vez: python seed_db.py
"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from app.database import database_manager as dm
dm.configure("database/nfl_countdown.db")
from app.database.database_manager import init_db
init_db()

from app.utils.helpers import get_mock_teams

equipos = get_mock_teams()
coaches = {
    1:"Andy Reid",2:"Sean McDermott",3:"Mike McDaniel",4:"Jerod Mayo",
    5:"Robert Saleh",6:"John Harbaugh",7:"Zac Taylor",8:"Kevin Stefanski",
    9:"Mike Tomlin",10:"DeMeco Ryans",11:"Shane Steichen",12:"Doug Pederson",
    13:"Mike Vrabel",14:"Sean Payton",15:"Antonio Pierce",16:"Jim Harbaugh",
    17:"Mike McCarthy",18:"Brian Daboll",19:"Nick Sirianni",20:"Dan Quinn",
    21:"Matt Eberflus",22:"Dan Campbell",23:"Matt LaFleur",24:"Kevin O'Connell",
    25:"Raheem Morris",26:"Dave Canales",27:"Dennis Allen",28:"Todd Bowles",
    29:"Jonathan Gannon",30:"Sean McVay",31:"Kyle Shanahan",32:"Mike Macdonald",
}
for e in equipos:
    existing = dm.ejecutar_lectura_uno("SELECT id_equipo FROM equipos WHERE id_equipo=?", (e["id"],))
    if not existing:
        dm.ejecutar_consulta(
            "INSERT INTO equipos (id_equipo,nombre,conferencia,division,entrenador_principal) VALUES (?,?,?,?,?)",
            (e["id"], e["nombre"], e["conferencia"], e["division"], coaches.get(e["id"],"TBD"))
        )
print(f"✅ {len(equipos)} equipos insertados")

# Insertar jugadores de ejemplo para Kansas City Chiefs
jugadores_kc = [
    ("Patrick Mahomes","QB",15,1),("Travis Kelce","TE",87,1),
    ("Chris Jones","DT",95,1),("Isiah Pacheco","RB",10,1),
    ("DeAndre Hopkins","WR",10,1),
]
for nombre,pos,num,equipo in jugadores_kc:
    existing = dm.ejecutar_lectura_uno("SELECT id_jugador FROM jugadores WHERE nombre=? AND id_equipo=?", (nombre, equipo))
    if not existing:
        dm.ejecutar_consulta(
            "INSERT INTO jugadores (nombre,posicion,numero,id_equipo) VALUES (?,?,?,?)",
            (nombre, pos, num, equipo)
        )
print("✅ Jugadores de ejemplo insertados")
print("🏈 Base de datos lista")
