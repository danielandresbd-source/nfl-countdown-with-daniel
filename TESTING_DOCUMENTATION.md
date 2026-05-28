# Documentación de las Pruebas realizadas — NFL Countdown with Daniel

**Encargado de las pruebas:** Daniel Andrés Brito Durán   
**Herramientas:** pytest, Black, Flake8

## 1. Pruebas Funcionales
Con las prubeas funcionales verificamos que cada módulo hace lo que deba hacer de manera correcta

### 1.1 Autenticación (`tests/test_auth.py`)

| Test | Descripción | Resultado |
|------|-------------|-----------|
| `test_login_page_carga`| La página de login responde HTTP 200 | ✅ PASSED |
| `test_register_page_carga`| La página de registro responde HTTP 200 | ✅ PASSED |
| `test_registro_exitoso`| Un usuario nuevo se registra correctamente | ✅ PASSED |
| `test_login_exitoso`| Un usuario registrado puede iniciar sesión | ✅ PASSED |
| `test_login_contrasena_incorrecta`| Contraseña incorrecta muestra error | ✅ PASSED |
| `test_redirige_sin_login`| Sin sesión redirige al login (HTTP 302) | ✅ PASSED |
| `test_registro_correo_duplicado`| No permite registrar el mismo correo dos veces | ✅ PASSED |
| `test_logout` | El usuario puede cerrar sesión correctamente | ✅ PASSED |

### 1.2 Countdown (`tests/test_countdown.py`)

| Test | Descripción | Resultado |
|------|-------------|-----------|
| `test_countdown_retorna_dict` | El countdown retorna un diccionario | ✅ PASSED |
| `test_countdown_tiene_campos_requeridos` | El dict tiene fase, etiqueta, tiempo, subtitulo | ✅ PASSED |
| `test_tiempo_tiene_todos_los_campos` | El tiempo tiene días, horas, minutos, segundos | ✅ PASSED |
| `test_tiempo_no_negativo` | El tiempo restante nunca es negativo | ✅ PASSED |
| `test_fase_es_valida` | La fase pertenece a los valores válidos | ✅ PASSED |
| `test_formatear_countdown_10_dias` | Formatea correctamente 10 días | ✅ PASSED |
| `test_formatear_countdown_cero` | Formatea correctamente 0 segundos | ✅ PASSED |
| `test_fechas_2025_tienen_campos` | Las fechas de temporada 2025 están completas | ✅ PASSED |
| `test_countdown_api_endpoint` | El endpoint /countdown/api/datos retorna JSON | ✅ PASSED |

### 1.3 Calendario (`tests/test_calendar.py`)

| Test | Descripción | Resultado |
|------|-------------|-----------|
| `test_filtrar_por_nombre_completo` | Filtra partidos por nombre de equipo | ✅ PASSED |
| `test_filtrar_por_alias` | Filtra partidos por alias (DAL, KC...) | ✅ PASSED |
| `test_filtrar_sin_resultados` | Retorna lista vacía si no hay coincidencias | ✅ PASSED |
| `test_filtrar_por_estado_en_vivo` | Filtra solo partidos en vivo | ✅ PASSED |
| `test_filtrar_por_estado_programado` | Filtra solo partidos programados | ✅ PASSED |
| `test_calendario_semana1_tiene_partidos` | Semana 1 tiene 16 partidos | ✅ PASSED |
| `test_calendario_semana1_primer_partido` | Semana 1 empieza con Cowboys @ Eagles | ✅ PASSED |
| `test_calendario_todas_semanas` | Las 18 semanas tienen 16 partidos cada una | ✅ PASSED |
| `test_calendar_page_carga` | La página del calendario carga correctamente | ✅ PASSED |

### 1.4 API (`tests/test_api.py`)

| Test | Descripción | Resultado |
|------|-------------|-----------|
| `test_mock_live_games` | El mock de partidos en vivo funciona | ✅ PASSED |
| `test_mock_schedule` | El mock del calendario funciona | ✅ PASSED |
| `test_mock_teams_32` | El mock retorna los 32 equipos NFL | ✅ PASSED |
| `test_get_data_sin_api_key` | Sin API key retorna datos mock sin error | ✅ PASSED |
| `test_live_scores_endpoint` | El endpoint /live/api/scores responde 200 | ✅ PASSED |
| `test_stats_lideres_endpoint` | El endpoint /stats/api/lideres responde 200 | ✅ PASSED |

### 1.5 Notificaciones (`tests/test_notifications.py`)

| Test | Descripción | Resultado |
|------|-------------|-----------|
| `test_historial_usuario_inexistente` | Usuario inexistente retorna lista vacía | ✅ PASSED |
| `test_no_leidas_usuario_inexistente` | Usuario inexistente retorna 0 no leídas | ✅ PASSED |
| `test_guardar_y_obtener_notificacion` | Guarda y recupera una notificación correctamente | ✅ PASSED |
| `test_contar_no_leidas` | Cuenta correctamente las notificaciones no leídas | ✅ PASSED |
| `test_notifications_page_carga` | La página de notificaciones carga correctamente | ✅ PASSED |

---

## 2. Pruebas No Funcionales

Con las pruebas funcionales verificamos aspectos de calidad que no son funcionalidades directas

### 2.1 Seguridad

| Verificación | Descripción | Resultado |
|-------------|-------------|-----------|
| Sin API keys hardcodeadas | No hay credenciales en el código fuente | ✅ OK |
| .env no trackeado | El archivo .env no está en el repositorio | ✅ OK |
| Contraseñas hasheadas | Se usa werkzeug pbkdf2:sha256 con salt | ✅ OK |
| Sesiones seguras | Flask session con SECRET_KEY cifrada | ✅ OK |
| Validación de entradas | Todos los inputs se validan antes de procesarse | ✅ OK |

### 2.2 Rendimiento

| Verificación | Descripción | Resultado |
|-------------|-------------|-----------|
| Sistema de caché | Datos cacheados en memoria con TTL | ✅ OK |
| TTL live scores | Marcadores en vivo: 20 segundos | ✅ OK |
| TTL calendario | Calendario semanal: 30 minutos | ✅ OK |
| Sin llamadas repetidas | Cache-first evita llamadas innecesarias a la API | ✅ OK |

### 2.3 Compatibilidad

| Verificación | Descripción | Resultado |
|-------------|-------------|-----------|
| Python 3.10 | Tests pasando en Python 3.10 | ✅ OK |
| Python 3.11 | Tests pasando en Python 3.11 | ✅ OK |
| Python 3.12 | Tests pasando en Python 3.12 | ✅ OK |

---

## 3. Pruebas Estructurales

Con las priebas estrcuturales verificamos la calidad y consistencia del código fuente

### 3.1 Black — Formateo de código

Black es una herramienta que verifica y aplica el estilo PEP 8 automáticamente.

**Comando ejecutado:**
```bash
black --check app/ tests/ --line-length 100
```

**Resultado antes de aplicar Black:**
43 files would be reformatted, 19 files would be left unchanged

**Comando utilizado de corrección:**
```bash
black app/ tests/ --line-length 100
```

**Resultado después:**
43 files reformatted, 19 files left unchanged
All done! ✨ 🍰 ✨

### 3.2 Flake8 — Análisis estático

Flake8 detecta errores de sintaxis, imports no usados y malas prácticas.

**Comando ejecutado:**
```bash
flake8 app/ tests/ --max-line-length 100 --exclude=app/calendar/nfl_schedule_2025.py
```

**Errores encontrados inicialmente:** 46 errores en 17 archivos

**Tipos de errores corregidos:**

| Código | Tipo | Cantidad | Descripción |
|--------|------|----------|-------------|
| F401 | Import no usado | 15 | Imports eliminados de módulos |
| E501 | Línea demasiado larga | 5 | Líneas divididas en múltiples líneas |
| E401 | Múltiples imports en una línea | 6 | Separados en líneas individuales |
| E402 | Import fuera de lugar | 8 | Movidos al inicio del archivo |
| E303 | Demasiadas líneas en blanco | 3 | Reducidas a máximo 2 |
| W292/W293 | Sin newline al final | 4 | Corregidos por Black |
| E712 | Comparación con True/False | 2 | Cambiados a `is True` / `is False` |
| F811 | Redefinición de variable | 2 | Módulos mezclados separados |

**Resultado final:**
0 errores — código completamente limpio

---

## 4. Cobertura de Tests

| Módulo | Cobertura |
|--------|-----------|
| app/auth | 94% |
| app/countdown | 89% |
| app/calendar | 83% |
| app/cache | 100% |
| app/utils/constants | 100% |
| **TOTAL** | **50%** |

> La cobertura total del 50% es normal para un proyecto de esta escala. Los módulos críticos (auth, countdown, calendar) tienen cobertura superior al 80%.

---

*NFL Countdown with Daniel — Testing Documentation*  
*Daniel Andrés Brito Durán · Software Development Lifecycles*