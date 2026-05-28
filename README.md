# NFL Countdown with Daniel — README Técnico

> **Versión:** 1.0.0-alpha  
> **Estado:** v1.0.0 — Desarrollo completado de la aplicación 
> **Desarollador:** Daniel Andrés Brito Durán  
> **Asignatura:** Software Development Lifecycles  
> **Institución:** 1º PHE Applied Computing & Artificial Intelligence (Software Engineering)



## Tabla de Contenidos

1. [Descripción del Sistema](#1-descripción-del-sistema)
2. [Arquitectura del Sistema](#2-arquitectura-del-sistema)
3. [Stack Tecnológico](#3-stack-tecnológico)
4. [Estructura del Proyecto](#4-estructura-del-proyecto)
5. [Modelo de Datos](#5-modelo-de-datos)
6. [Arquitectura Modular](#6-arquitectura-modular)
7. [Sistema de Caché](#7-sistema-de-caché)
8. [Integración con APIs Deportivas](#8-integración-con-apis-deportivas)
9. [Sistema de Seguridad](#9-sistema-de-seguridad)
10. [Instalación y Configuración](#10-instalación-y-configuración)
11. [Ejecución del Sistema](#11-ejecución-del-sistema)
12. [Testing](#12-testing)
13. [Escalabilidad y Rendimiento](#13-escalabilidad-y-rendimiento)
14. [Metodología de Desarrollo](#14-metodología-de-desarrollo)
15. [Roadmap](#15-roadmap)



## 1. Descripción del Sistema

**NFL Countdown with Daniel** es una aplicación web multiplataforma orientada a aficionados de la NFL, diseñada bajo una arquitectura cliente-servidor modular con Python/Flask en el backend, SQLite como motor de persistencia y un sistema de caché local para optimizar el consumo de APIs deportivas externas.

### Funcionalidades principales

| Módulo                 | Descripción |
|------------------------|-------------|
| Cuenta regresiva       | Contador en tiempo real para pretemporada, temporada regular y primer kickoff |
| Calendario de partidos | Consulta, filtrado por equipo y navegación semanal |
| Partidos en vivo       | Marcador, eventos y estadísticas actualizadas en tiempo real |
| Estadísticas           | Individuales (jugador) y colectivas (equipo), por partido y por temporada |
| Notificaciones         | Push ante eventos críticos: touchdowns, trades, lesiones, inicio/fin de partido |
| Preferencias           | Equipos y jugadores favoritos, personalización de alertas |
| Autenticación          | Registro, login, OAuth (Google/Apple), recuperación de contraseña |



## 2. Arquitectura del Sistema

La aplicación sigue el patrón **Cliente-Servidor** con separación clara en tres capas lógicas:


┌─────────────────────────────────────────────────────────┐
│                     CLIENTE (Browser)                   │
│              HTML5 · CSS3 · JavaScript                  │
│         Flask Templates (Jinja2) / Responsive UI        │
└──────────────────────┬──────────────────────────────────┘
                       │ HTTP/HTTPS
┌──────────────────────▼─────────────────────────────────┐
│                  BACKEND (Flask / Python)              │
│                                                        │
│  ┌───────────┐ ┌───────────┐ ┌──────────┐ ┌──────────┐ │
│  │   Auth    │ │ Countdown │ │Calendar  │ │  Stats   │ │
│  │  Module   │ │  Module   │ │ Module   │ │  Module  │ │
│  └───────────┘ └───────────┘ └──────────┘ └──────────┘ │
│  ┌───────────┐ ┌───────────┐ ┌──────────┐ ┌──────────┐ │
│  │Live Games │ │  Notifs   │ │  Prefs   │ │  Cache   │ │
│  │  Module   │ │  Module   │ │  Module  │ │  Layer   │ │
│  └───────────┘ └───────────┘ └──────────┘ └──────────┘ │
│                                                        │
│              API Client · DB Manager · Utils           │
└────────────┬─────────────────────┬─────────────────────┘
             │                     │
┌────────────▼──────┐   ┌──────────▼──────────────────────┐
│   SQLite DB       │   │     APIs Deportivas Externas    │
│  (persistencia)   │   │  NFL Data · SportRadar · ESPN   │
└───────────────────┘   └─────────────────────────────────┘


### Principios de diseño aplicados

- **Separación de responsabilidades (SoC):** cada módulo gestiona exclusivamente su dominio funcional.
- **DRY (Don't Repeat Yourself):** utilidades y helpers centralizados en `app/utils/`.
- **Single Responsibility Principle (SRP):** cada archivo Python tiene una única responsabilidad.
- **Caché-First:** el sistema prioriza datos cacheados antes de realizar llamadas a APIs externas.



## 3. Stack Tecnológico

| Capa | Tecnología | Versión | Justificación |
|------|-----------|---------|--------------|
| Lenguaje principal | Python | 3.12+ | Facilidad de uso, soporte REST, prototipado rápido |
| Framework backend | Flask | 3.x | Ligero, modular, ideal para APIs y prototipos |
| Frontend | HTML5 + CSS3 + Jinja2 | — | Interfaz web responsive sin dependencias pesadas |
| Base de datos | SQLite | 3.x | Motor embebido, sin servidor, ideal para desarrollo |
| Sistema de caché | Implementación propia (dict + TTL) | — | Control total sobre expiración y estrategia |
| Notificaciones push | Firebase Cloud Messaging (FCM) | — | Servicio estable y multiplataforma de Google |
| Autenticación OAuth | Google OAuth 2.0 / Apple Sign-In | — | Estándar de la industria para SSO |
| Control de versiones | Git + GitHub | — | Trazabilidad, colaboración, CI/CD futuro |
| Entorno de desarrollo | Visual Studio Code | — | Depuración, extensiones Python, terminal integrada |
| Encriptación | Werkzeug pbkdf2:sha256 (Python) | — | Hashing seguro de contraseñas |



## 4. Estructura del Proyecto


NFL-Countdown-With-Daniel/
│
├── app/                            # Núcleo de la aplicación
│   │
│   ├── auth/                       # Módulo de autenticación
│   │   ├── login.py                #   Lógica de inicio de sesión
│   │   ├── register.py             #   Registro de nuevos usuarios
│   │   ├── session_manager.py      #   Gestión y persistencia de sesiones
│   │   └── password_recovery.py   #   Recuperación de contraseña por email
│   │
│   ├── countdown/                  # Módulo de cuenta regresiva
│   │   ├── nfl_countdown.py        #   Cálculo del tiempo restante
│   │   └── season_dates.py         #   Fechas oficiales de la temporada NFL
│   │
│   ├── calendar/                   # Módulo de calendario de partidos
│   │   ├── schedule.py             #   Obtención y presentación del calendario
│   │   ├── filters.py              #   Filtrado por equipo, semana, estado
│   │   └── weekly_navigation.py   #   Navegación entre semanas NFL
│   │
│   ├── statistics/                 # Módulo de estadísticas
│   │   ├── player_stats.py         #   Estadísticas individuales por jugador
│   │   ├── team_stats.py           #   Estadísticas colectivas por equipo
│   │   ├── rankings.py             #   Líderes por categoría estadística
│   │   └── stat_filters.py         #   Filtros: por partido, por temporada
│   │
│   ├── live_games/                 # Módulo de partidos en vivo
│   │   ├── live_scores.py          #   Marcador en tiempo real
│   │   ├── game_events.py          #   Detección de eventos (TD, FG, sacks…)
│   │   ├── injuries.py             #   Gestión de lesiones en vivo
│   │   └── game_status.py          #   Estado del partido (cuarto, tiempo)
│   │
│   ├── notifications/              # Módulo de notificaciones
│   │   ├── notification_manager.py #   Orquestador de alertas
│   │   ├── push_notifications.py   #   Envío vía Firebase FCM
│   │   ├── notification_history.py #   Historial persistente
│   │   └── alert_preferences.py   #   Preferencias de alerta por usuario
│   │
│   ├── preferences/                # Módulo de preferencias de usuario
│   │   ├── favorite_teams.py       #   Gestión de equipos favoritos
│   │   ├── favorite_players.py     #   Gestión de jugadores favoritos
│   │   ├── settings.py             #   Configuración general de la app
│   │   └── user_preferences.py    #   CRUD de preferencias en DB
│   │
│   ├── api/                        # Cliente de APIs deportivas
│   │   ├── api_client.py           #   Cliente HTTP base (requests + retry)
│   │   ├── nfl_api_service.py      #   Endpoints específicos NFL
│   │   ├── api_requests.py         #   Construcción de peticiones
│   │   └── api_response_handler.py #   Validación y mapeo de respuestas
│   │
│   ├── cache/                      # Sistema de caché local
│   │   ├── cache_manager.py        #   Gestor central: get/set/invalidate
│   │   ├── game_cache.py           #   Caché de partidos y marcadores
│   │   ├── stats_cache.py          #   Caché de estadísticas
│   │   ├── news_cache.py           #   Caché de noticias NFL
│   │   └── notification_cache.py  #   Caché de eventos recientes
│   │
│   ├── database/                   # Capa de persistencia
│   │   ├── database_manager.py     #   Conexión y pool SQLite
│   │   ├── models.py               #   Definición de entidades/tablas
│   │   ├── queries.py              #   Consultas SQL parametrizadas
│   │   └── migrations.py           #   Scripts de migración de esquema
│   │
│   ├── utils/                      # Utilidades transversales
│   │   ├── validators.py           #   Validación de entradas del usuario
│   │   ├── helpers.py              #   Funciones auxiliares generales
│   │   ├── date_utils.py           #   Manejo de fechas y zonas horarias
│   │   └── constants.py            #   Constantes del sistema (TTL, endpoints…)
│   │
│   └── routes/                     # Definición de rutas Flask (Blueprint)
│       ├── auth_routes.py          #   /auth/*
│       ├── calendar_routes.py      #   /calendar/*
│       ├── stats_routes.py         #   /stats/*
│       ├── live_routes.py          #   /live/*
│       └── notification_routes.py  #   /notifications/*
│
├── static/                         # Assets estáticos
│   ├── css/styles.css
│   ├── js/app.js
│   ├── images/
│   │   ├── nfl_logo.png
│   │   └── team_logos/
│   └── icons/
│
├── templates/                      # Plantillas Jinja2
│   ├── base.html                   #   Layout base (herencia)
│   ├── index.html                  #   Home — cuenta regresiva
│   ├── login.html
│   ├── register.html
│   ├── calendar.html
│   ├── game_detail.html
│   ├── statistics.html
│   ├── notifications.html
│   ├── preferences.html
│   └── favorite_team.html
│
├── database/
│   ├── nfl_countdown.db            # Base de datos SQLite
│   └── backups/
│
├── logs/
│   ├── api_logs.txt
│   ├── error_logs.txt
│   └── notification_logs.txt
│
├── tests/                          # Suite de pruebas
│   ├── test_auth.py
│   ├── test_calendar.py
│   ├── test_statistics.py
│   ├── test_notifications.py
│   └── test_api.py
│
├── config.py                       # Configuración por entorno (dev/prod)
├── requirements.txt                # Dependencias Python
├── app.py                          # Punto de entrada — Flask app factory
├── .gitignore
├── README_TECNICO.md
└── README_USUARIO.md


---

## 5. Modelo de Datos

### Entidad-Relación (descripción)

```
Usuario ──────────────── Preferencias      (1:1)
Usuario ──────────────── Notificaciones    (1:N)
Equipo  ──────────────── Jugador           (1:N)
Equipo  ──────────────── Partido           (N:M — vía equipo_local/visitante)
Partido ──────────────── Estadistica_Jugador (1:N)
Partido ──────────────── Estadistica_Equipo  (1:N)
Jugador ──────────────── Estadistica_Jugador (1:N)
Equipo  ──────────────── Estadistica_Equipo  (1:N)


### Tablas principales

**`usuarios`**

| Campo | Tipo | Restricción | Descripción |
|-------|------|------------|-------------|
| id_usuario | INTEGER | PK, AUTOINCREMENT | Identificador único |
| nombre | TEXT | NOT NULL | Nombre completo |
| correo | TEXT | UNIQUE, NOT NULL | Correo electrónico |
| password_hash | TEXT | NOT NULL | Contraseña con bcrypt |
| fecha_registro | DATETIME | DEFAULT NOW | Timestamp de creación |
| sesion_activa | BOOLEAN | DEFAULT FALSE | Estado de la sesión |
| proveedor_oauth | TEXT | NULLABLE | 'google', 'apple' o NULL |

**`equipos`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_equipo | INTEGER PK | Identificador |
| nombre | TEXT | Nombre del equipo |
| conferencia | TEXT | 'AFC' o 'NFC' |
| division | TEXT | División geográfica |
| entrenador_principal | TEXT | Head coach actual |
| record_victorias | INTEGER | Partidos ganados |
| record_derrotas | INTEGER | Partidos perdidos |

**`jugadores`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_jugador | INTEGER PK | Identificador |
| nombre | TEXT | Nombre completo |
| posicion | TEXT | QB, WR, RB, CB… |
| numero | INTEGER | Número de camiseta |
| estado_lesion | TEXT | 'activo', 'IR', 'day-to-day'… |
| id_equipo | INTEGER FK | Referencia a `equipos` |

**`partidos`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_partido | INTEGER PK | Identificador |
| fecha | DATETIME | Fecha y hora del partido |
| semana | INTEGER | Semana NFL (1–18 + playoffs) |
| estadio | TEXT | Estadio del juego |
| estado | TEXT | 'programado', 'en_vivo', 'finalizado' |
| marcador_local | INTEGER | Puntos local |
| marcador_visitante | INTEGER | Puntos visitante |
| id_equipo_local | INTEGER FK | Referencia a `equipos` |
| id_equipo_visitante | INTEGER FK | Referencia a `equipos` |
| cuarto_actual | INTEGER | 1-4, OT |
| tiempo_restante | TEXT | Ej. "2:34" |
| tipo_partido | TEXT | 'pretemporada', 'regular', 'playoffs', 'superbowl' |

**`estadisticas_jugador`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_estadistica | INTEGER PK | Identificador |
| id_jugador | INTEGER FK | Jugador |
| id_partido | INTEGER FK | Partido |
| yardas_pase | INTEGER | Passing yards |
| yardas_terrestre | INTEGER | Rushing yards |
| yardas_recepcion | INTEGER | Receiving yards |
| touchdowns | INTEGER | TDs anotados |
| intercepciones | INTEGER | INTs lanzadas/capturadas |
| sacks | INTEGER | Sacks realizados |
| tackles | INTEGER | Tackles totales |
| tackles_for_loss | INTEGER | TFL |
| pases_defendidos | INTEGER | PDs |
| fumbles_forzados | INTEGER | FF |
| acarreos | INTEGER | Intentos de carrera |
| recepciones | INTEGER | Pases atrapados |
| field_goals_anotados | INTEGER | FGs buenos |
| field_goals_fallados | INTEGER | FGs malos |

**`estadisticas_equipo`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_estadistica | INTEGER PK | Identificador |
| id_equipo | INTEGER FK | Equipo |
| id_partido | INTEGER FK | Partido |
| yardas_totales | INTEGER | Total yardas |
| yardas_pase | INTEGER | Por aire |
| yardas_terrestre | INTEGER | Por tierra |
| primeros_downs | INTEGER | First downs |
| conversiones_3rd_down | INTEGER | Eficiencia 3rd down |
| tiempo_posesion | TEXT | Ej. "32:14" |
| turnovers | INTEGER | Balones perdidos |
| sacks_permitidos | INTEGER | Sacks recibidos |
| penalizaciones | INTEGER | Flags |
| puntos_totales | INTEGER | Score final |

**`notificaciones`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_notificacion | INTEGER PK | Identificador |
| id_usuario | INTEGER FK | Usuario destinatario |
| tipo | TEXT | 'touchdown', 'trade', 'lesion', 'inicio_partido'… |
| mensaje | TEXT | Contenido de la alerta |
| fecha_envio | DATETIME | Timestamp |
| leida | BOOLEAN | Estado de lectura |

**`preferencias`**

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id_preferencia | INTEGER PK | Identificador |
| id_usuario | INTEGER FK UNIQUE | Un registro por usuario |
| notificaciones_activas | BOOLEAN | ON/OFF global |
| id_equipo_favorito | INTEGER FK | Equipo favorito |
| id_jugador_favorito | INTEGER FK | Jugador favorito |



## 6. Arquitectura Modular

Cada módulo es un componente independiente con responsabilidad única. El diagrama de dependencias entre módulos es el siguiente:


                    ┌─────────────────┐
                    │   app.py        │  Punto de entrada
                    │  (Flask App)    │
                    └────────┬────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
        ┌─────────┐   ┌───────────┐  ┌──────────┐
        │  Auth   │   │ Countdown │  │ Calendar │
        └────┬────┘   └─────┬─────┘  └────┬─────┘
             │              │              │
             ▼              ▼              ▼
        ┌─────────────────────────────────────────┐
        │           API Integration Layer          │
        │       (api_client + nfl_api_service)     │
        └──────────────┬──────────────────────────┘
                       │
              ┌────────▼────────┐
              │   Cache Layer   │  ← Intercepta todas las llamadas API
              │  (cache_mgr)    │
              └────────┬────────┘
                       │
              ┌────────▼────────┐
              │   Database      │  ← Persistencia final
              │   (SQLite)      │
              └─────────────────┘

Módulos cruzados (consumen API + Cache + DB):
  Statistics ──► API / Cache / DB
  Live Games ──► API / Cache / Notifications
  Notifications ──► API / Cache / DB / User Preferences
  Preferences ──► DB / Auth


---

## 7. Sistema de Caché

El sistema implementa una caché en memoria con soporte de TTL (Time To Live) por tipo de dato.

### Estrategia de expiración por tipo de dato

| Tipo de dato | TTL recomendado | Justificación |
|--------------|----------------|---------------|
| Partidos en vivo (marcador) | 20 segundos | Alta frecuencia de cambio |
| Eventos de partido (TD, FG…) | 15 segundos | Tiempo real |
| Estadísticas de partido | 60 segundos | Semi-tiempo real |
| Calendario semanal | 30 minutos | Cambia poco |
| Estadísticas de temporada | 6 horas | Actualizaciones diarias |
| Noticias / movimientos | 15 minutos | Moderada frecuencia |
| Datos de equipos/jugadores | 24 horas | Muy estable |

### Flujo de decisión del caché


Solicitud de dato
        │
        ▼
¿Existe en caché?
     ├─ NO ──► Consultar API ──► Guardar en caché con TTL ──► Retornar dato
     │
     └─ SÍ ──► ¿TTL vigente?
                    ├─ SÍ ──► Retornar dato cacheado (fast path)
                    └─ NO ──► Invalidar ──► Consultar API ──► Renovar caché







## 8. Integración con APIs Deportivas

La aplicación consume datos NFL desde APIs deportivas externas mediante HTTP/HTTPS.

### Datos que se consumen

- Calendario completo de partidos (pretemporada, regular, playoffs)
- Marcadores y estado en tiempo real
- Estadísticas individuales y colectivas
- Roster activo e historial de lesiones
- Movimientos de agencia libre, trades y jugadores cortados
- Noticias y movimientos de coaching staff

### Patrón de consumo

```python
# Ejemplo de patrón implementado en api_client.py
def get_data(endpoint: str, params: dict) -> dict:
    cached = cache_manager.get(endpoint)
    if cached:
        return cached
    
    response = requests.get(
        f"{BASE_URL}/{endpoint}",
        headers={"Authorization": f"Bearer {API_KEY}"},
        params=params,
        timeout=10
    )
    response.raise_for_status()
    data = response.json()
    cache_manager.set(endpoint, data, ttl=TTL_MAP.get(endpoint, 60))
    return data
```

### Manejo de errores de API

| Escenario | Comportamiento |
|-----------|---------------|
| API no disponible | Usar datos en caché aunque estén expirados (graceful degradation) |
| Timeout (>10s) | Retornar datos locales + log de error |
| Rate limit alcanzado | Backoff exponencial + datos cacheados |
| Datos malformados | Log de error + skip del dato corrupto |

---

## 9. Sistema de Seguridad

### Medidas implementadas

- **Hashing de contraseñas:** bcrypt con salt automático (factor de costo ≥ 12).
- **Sesiones seguras:** Flask session con secret_key aleatoria, expiración configurable.
- **HTTPS obligatorio:** todas las comunicaciones con APIs externas usan TLS 1.2+.
- **Validación de entradas:** sanitización de todos los inputs del usuario antes de persistirlos.
- **Protección CSRF:** Flask-WTF para formularios HTML.
- **Variables de entorno:** API keys y credenciales nunca hardcodeadas, gestionadas con `.env` y `python-dotenv`.

### Ejemplo de configuración segura

```python
# config.py
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY')   # Nunca en código fuente
    NFL_API_KEY = os.environ.get('NFL_API_KEY')
    DATABASE_URI = os.environ.get('DATABASE_URI', 'database/nfl_countdown.db')
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
```

---

## 10. Instalación y Configuración

### Requisitos previos

- Python 3.12 o superior
- Git
- Visual Studio Code (recomendado)
- Cuenta Firebase (para notificaciones push)
- API Key de un proveedor de datos NFL

### Paso a paso

```bash
# 1. Clonar el repositorio
git clone https://github.com/danielandresbd-source/NFL-Countdown-With-Daniel.git
cd nfl-countdown-with-daniel

# 2. Crear entorno virtual
python -m venv venv

# 3. Activar entorno virtual
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 4. Instalar dependencias
pip install -r requirements.txt

# 5. Configurar variables de entorno
cp .env.example .env
# Editar .env con las credenciales:
#   SECRET_KEY=tu_clave_secreta
#   NFL_API_KEY=tu_api_key
#   FIREBASE_CONFIG=ruta/a/firebase.json

# 6. Inicializar la base de datos
python -c "from app.database.database_manager import init_db; init_db()"


### Dependencias principales (`requirements.txt`)

```
Flask>=3.0.0
Werkzeug>=3.0.0
requests>=2.31.0
black>=26.0.0
python-dotenv>=1.0.0
firebase-admin>=6.4.0
flake8>=7.0.0
pytest>=8.0.0
```

---

## 11. Ejecución del Sistema

```bash
# Modo desarrollo (con hot-reload)
flask --app app.py run --debug

# O directamente:
python app.py
```

La aplicación estará disponible en: `http://localhost:5000`

---

## 12. Testing

En el proyecto se implementa una carpeta destinada a pruebas unitarias e integración bajo `tests/`.

```bash
# Ejecutar todos los tests
pytest tests/ -v

# Ejecutar módulo específico
pytest tests/test_auth.py -v

# Con cobertura
pytest tests/ --cov=app --cov-report=html
```

### Cobertura de pruebas planificada

| Módulo | Tipo de test | Prioridad |
|--------|-------------|-----------|
| Autenticación | Unitario + Integración | Alta |
| Calendario | Unitario + Mock API | Alta |
| Estadísticas | Unitario | Media |
| Notificaciones | Integración | Alta |
| API Client | Unitario + Mock HTTP | Alta |

---

## 13. Escalabilidad y Rendimiento

### Requisitos no funcionales clave

| Parámetro | Objetivo |
|-----------|----------|
| Tiempo de carga inicial | < 2 segundos |
| Latencia en eventos en vivo | ≤ 20 segundos |
| Disponibilidad | 99.9% (24/7) |
| Compatibilidad móvil | Android 10+ / iOS 13+ |

### Estrategias de escalabilidad

- **Caché agresiva:** reduce hasta un 80% de las llamadas API bajo carga normal.
- **Arquitectura modular:** permite escalar módulos de forma independiente en el futuro.
- **Base de datos:** SQLite en desarrollo; migratable a PostgreSQL en producción sin cambios en la lógica.
- **Async-ready:** estructura preparada para migrar a Flask async + WebSockets para datos en tiempo real.

---

## 14. Metodología de Desarrollo

Se aplica **Scrum** con sprints de 2 semanas.

| Sprint | Objetivo | Módulos |
|--------|----------|---------|
| Sprint 1 | Base del sistema | Auth, DB setup, arquitectura inicial |
| Sprint 2 | Funcionalidad principal | Countdown, API integration, Calendario básico |
| Sprint 3 | Estadísticas | Player stats, Team stats, Rankings |
| Sprint 4 | Tiempo real | Live games, Notificaciones push |
| Sprint 5 | QA y lanzamiento | Testing, corrección de bugs, optimización |

---

## 15. Roadmap

### Versión actual (v1.0.0)
- Cuenta regresiva, calendario, estadísticas, notificaciones, autenticación

### Versiones futuras

| Versión | Funcionalidad |
|---------|--------------|
| v1.1.0  | Widgets en pantalla de inicio (Android/iOS) |
| v1.2.0  | Integración con ESPN API |
| v1.3.0  | Estadísticas avanzadas (PFF grades, EPA, DVOA) |
| v2.0.0  | App nativa React Native / Flutter |

---

*Documento generado como parte del proyecto académico - AB FINAL — Software Development Lifecycles*  
*Daniel Andrés Brito Durán · 1º PHE Applied Computing & AI*