# 📘 Documentación de Workflows — NFL Countdown with Daniel

**Autor:** Daniel Andrés Brito Durán  
**Asignatura:** Software Development Lifecycles  
**Institución:** 1º PHE Applied Computing & Artificial Intelligence

---

## 1. ¿Qué es un Workflow de GitHub Actions?

Un **workflow** es un proceso automatizado que GitHub ejecuta en sus servidores cada vez que ocurre un evento en el repositorio (un push, un pull request, etc.). Está definido en archivos `.yml` dentro de la carpeta `.github/workflows/`.

En este proyecto se usan para garantizar que **ningún código roto llega a la rama principal** sin haber pasado por una serie de verificaciones automáticas.

---

## 2. Estrategia de Ramas (Branch Strategy)

Este proyecto usa el modelo **Git Flow simplificado**:

```
main
 │
 ├── develop          ← Rama de integración (código listo para testar)
 │    │
 │    ├── feature/calendario    ← Nueva funcionalidad
 │    ├── feature/live-scores   ← Nueva funcionalidad
 │    └── fix/countdown-bug     ← Corrección de bug
```

### Reglas de cada rama

| Rama | Propósito | ¿Quién puede subir directamente? |
|------|-----------|----------------------------------|
| `main` | Código en producción, siempre estable | **Nadie** — solo via Pull Request aprobado |
| `develop` | Integración y pruebas | **Nadie** — solo via Pull Request |
| `feature/*` | Nueva funcionalidad | El desarrollador responsable |
| `fix/*` | Corrección de bug | El desarrollador responsable |

---

## 3. Workflows configurados

### 3.1 CI — Integración Continua (`ci.yml`)

**Archivo:** `.github/workflows/ci.yml`  
**Se ejecuta cuando:** Se hace un `push` a `main`, `develop` o cualquier rama `feature/*`, o cuando se abre un Pull Request hacia `main` o `develop`.

#### ¿Qué hace?

```
Push/PR detectado
      │
      ├── JOB 1: test (matriz Python 3.10, 3.11, 3.12)
      │     ├── Paso 1: Descarga el código (checkout)
      │     ├── Paso 2: Instala Python
      │     ├── Paso 3: Instala dependencias (pip install)
      │     ├── Paso 4: Smoke test — verifica imports
      │     ├── Paso 5: Test del countdown NFL 2025
      │     ├── Paso 6: Test del calendario (18 semanas)
      │     ├── Paso 7: Suite completa de pytest
      │     └── Paso 8: Sube reporte de cobertura
      │
      ├── JOB 2: lint (análisis de calidad de código)
      │     └── pyflakes — detecta errores de sintaxis
      │
      └── JOB 3: security (seguridad)
            ├── Verifica que no hay API keys en el código
            └── Verifica que .env no está trackeado
```

#### Resultado visible en GitHub
Aparece un ✅ o ❌ junto a cada commit y Pull Request.

---

### 3.2 PR Validation — Validación de Pull Requests (`pr_check.yml`)

**Archivo:** `.github/workflows/pr_check.yml`  
**Se ejecuta cuando:** Se abre, edita o actualiza un Pull Request hacia `main` o `develop`.

#### ¿Qué verifica?

**1. Formato del título del PR — Conventional Commits**

El título debe seguir este formato:
```
tipo(scope): descripción breve
```

| Tipo | Cuándo usarlo |
|------|--------------|
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de bug |
| `docs` | Solo cambios en documentación |
| `refactor` | Refactorización sin cambiar comportamiento |
| `test` | Añadir o modificar tests |
| `chore` | Mantenimiento, actualizar dependencias |

✅ Ejemplos válidos:
```
feat(calendar): agregar filtro por conferencia AFC/NFC
fix(countdown): corregir cálculo de semana cuando es offseason
docs: actualizar README con guía de instalación
test(auth): añadir tests de recuperación de contraseña
```

❌ Ejemplos inválidos:
```
cambios varios
update
arreglé cosas del calendario
```

**2. Descripción del PR**  
El PR debe tener una descripción de al menos 20 caracteres explicando qué se hizo.

**3. Tests rápidos**  
Se ejecuta `pytest tests/ -x` (para en el primer fallo).

---

### 3.3 Release (`release.yml`)

**Archivo:** `.github/workflows/release.yml`  
**Se ejecuta cuando:** Llega código a `main` (via merge de un PR aprobado).

#### ¿Qué hace?
1. Ejecuta todos los tests una última vez.
2. Genera un resumen con el SHA del commit, el autor y los últimos 5 commits.
3. Confirma que el código está listo para producción.

---

## 4. Branch Protection Rules — Configuración manual en GitHub

Las **Branch Protection Rules** son reglas que GitHub impone para proteger ramas importantes. Se configuran manualmente en la web de GitHub (no en código).

### Cómo configurarlas paso a paso

1. Entra a tu repositorio en GitHub
2. Ve a **Settings** (pestaña superior)
3. En el menú izquierdo: **Branches**
4. Clic en **Add branch protection rule**
5. En **Branch name pattern** escribe: `main`

#### Opciones que debes activar:

| Opción | Qué hace | Activar |
|--------|----------|---------|
| **Require a pull request before merging** | Nadie puede subir directo a main, obligatorio PR | ✅ SÍ |
| **Require status checks to pass** | Los workflows de CI deben pasar antes del merge | ✅ SÍ |
| **Require branches to be up to date** | La rama debe estar actualizada con main antes del merge | ✅ SÍ |
| **Do not allow bypassing the above settings** | Ni el admin puede saltarse las reglas | ✅ SÍ |

#### Status checks requeridos (dentro de "Require status checks"):
Busca y añade estos checks (son los nombres de los jobs en los workflows):
- `🧪 Run Tests (Python 3.12)`
- `🔎 Code Quality Check`
- `🔒 Security Check`
- `✅ Validar título del Pull Request`

6. Clic en **Create** para guardar.

Haz lo mismo para la rama `develop`.

---

## 5. Flujo de trabajo completo — Del código al merge

Este es el proceso que debe seguir cualquier cambio en el proyecto:

```
1. CREAR RAMA
   git checkout develop
   git pull origin develop
   git checkout -b feature/nueva-funcionalidad

2. DESARROLLAR
   # ... escribir código ...
   git add .
   git commit -m "feat(modulo): descripción del cambio"

3. SUBIR RAMA
   git push origin feature/nueva-funcionalidad

4. ABRIR PULL REQUEST
   → GitHub.com → tu repo → "Compare & pull request"
   → Título: "feat(modulo): descripción del cambio"
   → Descripción: rellenar la plantilla
   → Base: develop (no main)

5. CHECKS AUTOMÁTICOS
   GitHub Actions ejecuta automáticamente:
   ✅ Formato del título
   ✅ Descripción presente
   ✅ Tests pasan en Python 3.10, 3.11 y 3.12
   ✅ Sin credenciales expuestas
   ✅ Sin errores de sintaxis

6. MERGE A DEVELOP
   → Si todos los checks pasan → merge

7. MERGE A MAIN (cuando hay una versión lista)
   → Abrir PR de develop → main
   → Los mismos checks se ejecutan de nuevo
   → Si pasan → merge → se activa el workflow de Release
```

---

## 6. Commits — Convención de mensajes

Todos los commits de este proyecto siguen el estándar **Conventional Commits**:

```
tipo(scope): descripción corta en imperativo

[cuerpo opcional: más detalle]

[footer opcional: referencias]
```

### Ejemplos reales del proyecto

```bash
# Nueva funcionalidad
git commit -m "feat(calendar): añadir calendario completo NFL 2025 con 288 partidos"

# Corrección de bug
git commit -m "fix(calendar): corregir TEMPORADA_ACTUAL de 2024 a 2025"

# Documentación
git commit -m "docs: añadir documentación de workflows de GitHub Actions"

# Tests
git commit -m "test(countdown): añadir verificación de fase POST_SUPERBOWL"

# Refactorización
git commit -m "refactor(api): centralizar manejo de errores en api_client"

# Mantenimiento
git commit -m "chore: actualizar requirements.txt con versiones exactas"
```

---

## 7. Comandos Git más usados en el día a día

```bash
# Ver el estado de tus archivos
git status

# Ver el historial de commits
git log --oneline

# Crear y cambiar a una nueva rama
git checkout -b feature/nombre-de-la-feature

# Guardar cambios
git add .
git commit -m "feat(scope): descripción"

# Subir tu rama a GitHub
git push origin feature/nombre-de-la-feature

# Traer los últimos cambios de main
git checkout main
git pull origin main

# Volver a develop y actualizarla
git checkout develop
git pull origin develop

# Mergear develop en tu feature (para estar al día)
git checkout feature/nombre-de-la-feature
git merge develop
```

---

## 8. Resumen visual de la arquitectura CI/CD

```
Desarrollador
     │
     │  git push feature/xxx
     ▼
GitHub Repository
     │
     ├─ Trigger: push a feature/*
     │     └─► ci.yml
     │              ├─ test (3.10, 3.11, 3.12)
     │              ├─ lint
     │              └─ security
     │
     ├─ Trigger: pull_request → develop/main
     │     ├─► ci.yml         (tests completos)
     │     └─► pr_check.yml   (título, descripción, tests rápidos)
     │
     └─ Trigger: push → main (merge aprobado)
           └─► release.yml   (tests finales + resumen)
```

---

*NFL Countdown with Daniel — Documentación de Workflows*  
*Daniel Andrés Brito Durán · Software Development Lifecycles*
