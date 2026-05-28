# Arquitectura del Sistema 

**Autor:** Daniel Andrés Brito Durán  
**Asignatura:** Software Development Lifecycles  
**Institución:** 1º PHE Applied Computing & Artificial Intelligence

---

## 1. Visión General

#Se añade el diagrama de flujo utilizado para la realización de la aplicación: 
![imagen del diagrama de flujo](<Diagrama de flujo AB .drawio.png>)

**NFL Countdown with Daniel** sigue el patrón **Cliente-Servidor** con separación clara en tres capas lógicas: presentación, lógica de negocio y persistencia.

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

---

## 2. Principios de Diseño

| Principio | Descripción | Dónde se aplica |
|-----------|-------------|-----------------|
| **SoC** (Separación de responsabilidades) | Cada módulo gestiona exclusivamente su dominio | Cada carpeta dentro de `app/` |
| **DRY** (Don't Repeat Yourself) | Utilidades centralizadas, sin código duplicado | `app/utils/` |
| **SRP** (Single Responsibility) | Cada archivo Python tiene una única responsabilidad | Todos los módulos |
| **Cache-First** | Se priorizan datos cacheados antes de llamar a la API | `app/cache/` + `app/api/` |

---

## 3. Stack Tecnológico

| Capa | Tecnología | Versión | Justificación |
|------|-----------|---------|--------------|
| Lenguaje | Python | 3.11+ | Legible, amplio ecosistema, ideal para web |
| Framework web | Flask | 3.x | Ligero, modular, ideal para prototipos y APIs |
| Frontend | HTML5 + CSS3 + Jinja2 | — | Responsive sin dependencias pesadas |
| Base de datos | SQLite | 3.x | Motor embebido, sin servidor, ideal para desarrollo |
| Caché | Implementación propia (dict + TTL) | — | Control total sobre expiración |
| Hashing | Werkzeug pbkdf2:sha256 | — | Hashing seguro de contraseñas con salt |
| HTTP Client | Requests | 2.x | Llamadas a APIs externas con retry |
| Variables de entorno | python-dotenv | 1.x | Gestión segura de credenciales |
| CI/CD | GitHub Actions | — | Automatización de tests y despliegue |
| Control de versiones | Git + GitHub | — | Trazabilidad y colaboración |

---

## 4. Estructura de Módulos

### 4.1 Módulo de Autenticación (`app/auth/`)

Gestiona el ciclo completo de identidad del usuario.
auth/
├── login.py             # Inicio de sesión con werkzeug + Flask session
├── register.py          # Registro con validación y hashing de contraseña
├── session_manager.py   # Decorador login_required + gestión de sesión
└── password_recovery.py # Recuperación de contraseña por email (stub)

**Flujo de login:**
Usuario introduce correo/contraseña
↓
Validar formato (validators.py)
↓
Buscar usuario en SQLite
↓
Verificar hash con werkzeug.check_password_hash
↓
Crear sesión Flask (cifrada con SECRET_KEY)
↓
Redirigir a countdown

---

### 4.2 Módulo de Countdown (`app/countdown/`)

Calcula el tiempo restante hasta el próximo hito NFL.

---

### 4.2 Módulo de Countdown (`app/countdown/`)

Calcula el tiempo restante hasta el próximo hito NFL.
countdown/
├── nfl_countdown.py   # Lógica de cálculo según fase de temporada
└── season_dates.py    # Fechas oficiales NFL 2025 (verificadas)

**Fases de temporada:**

| Fase | Objetivo del countdown |
|------|----------------------|
| OFFSEASON | Inicio de pretemporada |
| PRETEMPORADA | Primer kickoff temporada regular |
| TEMPORADA_REGULAR | Inicio de playoffs |
| PLAYOFFS | Super Bowl |
| POST_SUPERBOWL | Próxima temporada |

**Fechas reales temporada 2025:**

| Evento | Fecha |
|--------|-------|
| Hall of Fame Game | 31 Jul 2025 |
| Kickoff Regular (Cowboys @ Eagles) | 4 Sep 2025 · 20:20 ET |
| Inicio Playoffs | 10 Ene 2026 |
| Super Bowl LX | 8 Feb 2026 · Levi's Stadium, CA |

---

### 4.3 Módulo de Calendario (`app/calendar/`)

Gestiona los 288 partidos reales de la temporada regular 2025.
calendar/
├── schedule.py            # Obtención de partidos (API o datos locales)
├── filters.py             # Filtrado por equipo, estado, conferencia
├── weekly_navigation.py   # Navegación entre semanas (1-22)
└── nfl_schedule_2025.py   # 288 partidos reales hardcodeados

**Estrategia de datos:**
¿Hay NFL_API_KEY configurada?
├── SÍ → Llamar a SportRadar API → Cachear 30 min
└── NO → Usar nfl_schedule_2025.py (datos reales locales)

---

### 4.4 Sistema de Caché (`app/cache/`)

Caché en memoria con TTL por tipo de dato.
cache/
└── cache_manager.py   # get / set / invalidar / purgar

**TTL por tipo de dato:**

| Dato | TTL | Razón |
|------|-----|-------|
| Marcador en vivo | 20s | Alta frecuencia de cambio |
| Eventos de partido | 15s | Tiempo real |
| Stats de partido | 60s | Semi-real |
| Calendario semanal | 30 min | Cambia poco |
| Stats de temporada | 6h | Actualizaciones diarias |
| Noticias | 15 min | Frecuencia moderada |
| Datos equipo/jugador | 24h | Muy estable |

**Flujo Cache-First:**
Solicitud de dato
↓
¿En caché y TTL vigente? → SÍ → Retornar dato (fast path)
↓ NO
Llamar API externa
↓
Guardar en caché con TTL
↓
Retornar dato

---

### 4.5 Cliente API (`app/api/`)

Gestiona todas las llamadas a APIs deportivas externas.
api/
└── api_client.py   # HTTP client con retry y backoff exponencial

**Manejo de errores:**

| Escenario | Comportamiento |
|-----------|---------------|
| Sin API key | Retornar datos mock |
| Timeout (>10s) | Reintentar hasta 3 veces con backoff |
| Rate limit (429) | Esperar 60 segundos |
| Error 4xx | No reintentar, log de error |
| Sin conexión | Retornar caché expirada (degradación elegante) |

---

### 4.6 Base de Datos (`app/database/`)

Capa de persistencia con SQLite.

database/
├── database_manager.py   # Conexión, ejecutar_consulta, ejecutar_lectura
├── models.py             # Schema SQL completo (8 tablas)
└── queries.py            # Consultas SQL parametrizadas reutilizables

---

## 5. Modelo de Datos

### Diagrama Entidad-Relación
Usuario (1) ────────── (1) Preferencias
Usuario (1) ────────── (N) Notificaciones
Equipo  (1) ────────── (N) Jugador
Equipo  (N) ────────── (M) Partido  (via equipo_local / equipo_visitante)
Partido (1) ────────── (N) Estadistica_Jugador
Partido (1) ────────── (N) Estadistica_Equipo
Jugador (1) ────────── (N) Estadistica_Jugador
Equipo  (1) ────────── (N) Estadistica_Equipo

### Tablas

| Tabla | Descripción | Campos clave |
|-------|-------------|--------------|
| `usuarios` | Cuentas de usuario | id, nombre, correo, password_hash |
| `equipos` | 32 equipos NFL | id, nombre, conferencia, division |
| `jugadores` | Roster de jugadores | id, nombre, posicion, id_equipo |
| `partidos` | Partidos temporada | id, fecha, semana, estado, marcadores |
| `estadisticas_jugador` | Stats individuales | yardas, TDs, sacks, tackles... |
| `estadisticas_equipo` | Stats colectivas | yardas_totales, tiempo_posesion... |
| `notificaciones` | Historial de alertas | tipo, mensaje, leida |
| `preferencias` | Config por usuario | equipo_favorito, notificaciones_activas |

---

## 6. Arquitectura de Rutas (Blueprints Flask)

| Blueprint | Prefijo | Responsabilidad |
|-----------|---------|-----------------|
| `auth_bp` | `/auth` | Login, registro, logout |
| `countdown_bp` | `/countdown` | Página principal y API del countdown |
| `calendar_bp` | `/calendar` | Calendario semanal y detalle de partido |
| `live_bp` | `/live` | Marcadores en vivo y eventos |
| `stats_bp` | `/stats` | Estadísticas individuales y rankings |
| `notification_bp` | `/notifications` | Historial y gestión de alertas |
| `preferences_bp` | `/preferences` | Configuración del usuario |

---

## 7. Seguridad

| Medida | Implementación |
|--------|---------------|
| Hashing de contraseñas | werkzeug pbkdf2:sha256 con salt automático |
| Sesiones seguras | Flask session cifrada con SECRET_KEY |
| Validación de entradas | `app/utils/validators.py` en todos los formularios |
| Sin credenciales en código | Variables de entorno con python-dotenv |
| Sin .env en GitHub | Incluido en .gitignore |
| SQL seguro | Consultas parametrizadas, sin concatenación |

---

## 8. CI/CD — GitHub Actions
git push / Pull Request
↓
ci.yml — Tests automáticos
├── Python 3.10 → pytest ✅
├── Python 3.11 → pytest ✅
├── Python 3.12 → pytest ✅
├── Code Quality (pyflakes) ✅
└── Security Check ✅
↓
pr_check.yml — Validación del PR
├── Formato del título (Conventional Commits) ✅
├── Descripción presente ✅
└── Tests rápidos ✅
↓
Merge aprobado → main
↓
release.yml — Resumen del release ✅

---

## 9. Escalabilidad

| Estrategia | Descripción |
|-----------|-------------|
| Caché agresiva | Reduce ~80% de llamadas API bajo carga normal |
| Arquitectura modular | Cada módulo escala de forma independiente |
| DB intercambiable | SQLite en dev → PostgreSQL en prod sin cambiar lógica |
| Async-ready | Estructura preparada para WebSockets en tiempo real |

---

*NFL Countdown with Daniel — Architecture Documentation*  
*Daniel Andrés Brito Durán · Software Development Lifecycles*

