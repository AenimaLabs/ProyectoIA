# ProyectoIA — Motor de Auditoría y Feedback Pedagógico para Bootcamps de Programación

Proyecto de la Especialización en Desarrollo con IA Generativa (Accenture).

## Problema de negocio

**A quién ayuda:** a coordinadores técnicos y relatores de bootcamps de programación, que hoy dedican mucho tiempo a corregir y diagnosticar los proyectos de sus estudiantes.

**Qué resuelve:** detecta errores conceptuales en el código entregado y genera retroalimentación formativa personalizada, cruzando el avance individual de cada estudiante con las pautas de evaluación del curso. En lugar de entregar la solución, el modelo formula preguntas guía para que la persona descubra sus propios errores y casos borde.

**Con qué información cuenta:**

- El código fuente entregado por los estudiantes.
- Las rúbricas técnicas del curso, en formato documental.
- Una base de datos relacional con el historial académico.

## Estado actual y hoja de ruta por Gates

El proyecto se construye por capas: lo que se entrega en cada Gate es la base del siguiente, no se descarta ni se reescribe.

| Gate | Foco | Estado |
|---|---|---|
| **1. Habilitación técnica** | Motor transaccional y estructura de datos: cliente de la API de IA, API en Python, endpoints de ingesta de código, persistencia relacional del historial académico, lectura local de rúbricas | En curso. Hecho: cliente de Gemini, respuestas JSON validadas, medición de latencia y costo, prueba de consistencia. Pendiente: API de ingesta, persistencia relacional, lectura de rúbricas |
| **2. Integración y orquestación** | Pipeline analítico y de IA (RAG / embeddings sobre las rúbricas) para que el servicio procese, entienda y genere el diagnóstico pedagógico contextualizado | Planificado |
| **3. Integración profesional (Capstone)** | Flujo de punta a punta: interfaces (vistas de retroalimentación para el alumno y métricas para el relator), robustez operativa, pruebas y despliegue | Planificado |

### Criterios críticos no compensables (hipótesis inicial)

Condiciones que, si no se cumplen, hacen fallar la entrega aunque el resto esté bien resuelto:

- **Gate 1:** el backend no se ejecuta localmente desde una instalación limpia de dependencias (`requirements.txt`), o el endpoint principal de recepción de código falla al persistir el registro en la base de datos relacional.
- **Gate 2:** el pipeline de IA falla al procesar el código frente a la rúbrica (no genera respuesta, devuelve un JSON inválido o no aplica el cruce con las pautas), interrumpiendo la auditoría sin persistir el feedback.
- **Gate 3:** el flujo de punta a punta falla ante el usuario final (al cargar el código desde la interfaz no se obtiene el diagnóstico), o el servicio no está desplegado y accesible con su documentación de ejecución.

## Qué hace hoy el proyecto

Miniaplicación en Python que usa la API de Gemini para dar retroalimentación formativa sobre código de estudiantes:

- **Consume la API de Gemini** con `requests`: petición autenticada, `systemInstruction`, tiempo de espera y manejo de errores de conexión, cuota y respuesta.
- **Devuelve respuestas estructuradas en JSON** mediante `response_schema`, y las valida (claves requeridas, JSON bien formado).
- **Mide latencia y costo** por petición y compara tres modelos (`src/evaluacion_modelos.py`).
- **Evalúa la consistencia** de un banco de prompts: ejecuta cada uno varias veces y registra cuántas respuestas fueron válidas (`src/consistencia.py`).

La elección del modelo y su justificación están en [`docs/decision-arquitectura.md`](docs/decision-arquitectura.md). El diagrama de arquitectura está en [`docs/diagrama.png`](docs/diagrama.png) y la evidencia de una petición autenticada en [`docs/evidencia_peticion_autenticada.png`](docs/evidencia_peticion_autenticada.png).

## Requisitos

- Python 3.10 o superior (comprueba con `python3 --version` en macOS/Linux/WSL o `python --version` en Windows).
- Git.
- Una API key de Gemini, gratuita, desde [Google AI Studio](https://aistudio.google.com/apikey).

## Cómo empezar

Los comandos cambian según tu sistema operativo. Ejecútalos en una terminal, en el orden indicado.

**macOS / Linux / WSL**

```bash
git clone https://github.com/AenimaLabs/ProyectoIA.git
cd ProyectoIA
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/AenimaLabs/ProyectoIA.git
cd ProyectoIA
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Después, configura tu API key:

1. Abre el archivo `.env` que acabas de crear.
2. Escribe tu API key real, con este nombre de variable exacto:

   ```
   GEMINI_API_KEY=tu_llave_real
   ```

3. Guarda el archivo. El `.env` nunca se sube al repositorio: ya está excluido en `.gitignore`.

## Ejecución

Siempre desde la raíz del proyecto y con el entorno virtual activado (debe verse `(venv)` al inicio de la línea de tu terminal).

| Qué quieres hacer | macOS / Linux / WSL | Windows |
|---|---|---|
| Probar la conexión con la API | `python3 src/consumir_gemini.py` | `python src/consumir_gemini.py` |
| Comparar modelos (latencia y costo) | `python3 src/evaluacion_modelos.py` | `python src/evaluacion_modelos.py` |
| Medir la consistencia del banco de prompts | `python3 src/consistencia.py` | `python src/consistencia.py` |

### Resultado esperado

Al ejecutar `consumir_gemini.py` deberías ver algo como:

```
Modelo utilizado: gemini-3.1-flash-lite
Tiempo de respuesta (latencia): 2.31 segundos
Costo estimado de la solicitud: $0.000xxx USD
{'categoria': '...', 'confianza': 0.9}
```

Lo importante: el programa termina sin un `Traceback` y la última línea es un diccionario con la respuesta real del modelo. `consistencia.py` imprime las respuestas exitosas por prompt y actualiza `src/prompts/registro_resultados.json`.

> **Cuota del nivel gratuito:** `evaluacion_modelos.py` hace 12 peticiones en total (3 modelos × 4 repeticiones). Con la cuota gratuita puedes recibir un error 429; si ocurre, espera el tiempo que indica el mensaje y vuelve a ejecutar.

## Estructura de carpetas

- `src/` : todo el código fuente del proyecto.
  - `consumir_gemini.py` : cliente de la API (petición, errores, costo, parseo de JSON).
  - `evaluacion_modelos.py` : comparación de modelos por latencia y costo.
  - `consistencia.py` : prueba de consistencia del banco de prompts.
  - `prompts/banco.py` : prompts, schemas de respuesta y claves esperadas.
  - `prompts/registro_resultados.json` : resultado de la última prueba de consistencia.
- `docs/` : documentación técnica del proyecto (decisión de arquitectura, diagrama, evidencias).
- `tests/` : pruebas del código (se usarán más adelante en el programa, cuando el proyecto lo requiera).
- `requirements.txt` : dependencias de Python del proyecto, para que cualquier otra persona pueda reconstruir el entorno con un solo comando.
- `.env.example` : plantilla de las variables de entorno que el proyecto necesita, sin valores reales. El archivo `.env` real (con tus credenciales) nunca se commitea.
- `.gitignore` : le dice a Git qué archivos y carpetas ignorar (entre ellos, el entorno virtual y el archivo `.env`).

## Problemas frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| `La clave de API no está configurada` | No existe el `.env`, o la variable no se llama `GEMINI_API_KEY` | Revisa que el `.env` esté en la raíz y que el nombre sea exacto |
| `Error en la petición: 400` o `403` | API key inválida | Genera una nueva en Google AI Studio y actualiza el `.env` |
| `Error en la petición: 429` | Superaste la cuota del nivel gratuito | Espera el tiempo indicado en el mensaje, o prueba con otro modelo |
| `Error en la petición: 503` | Servicio saturado | Reintenta en unos minutos |
| `ModuleNotFoundError` | El entorno virtual no está activo o faltó instalar dependencias | Activa el venv y repite `pip install -r requirements.txt` |
| `Activate.ps1` bloqueado en Windows | Política de ejecución de PowerShell | Ejecuta `Set-ExecutionPolicy -Scope Process RemoteSigned` y reintenta |

## Reglas que se mantienen durante todo el programa

- Ningún secreto (contraseña, llave de API, token) va escrito directamente en el código ni en ningún archivo que se suba al repositorio.
- Cada proyecto nuevo tiene su propio entorno virtual: no se comparten dependencias entre proyectos distintos.
- Todo el trabajo que se entrega en este programa vive en un repositorio de GitHub, sin excepción.
- Antes de cada `git push`, comprueba con `git status` que `.env` no aparece listado. Si alguna vez subes una llave por error, revócala y genera una nueva: borrarla del último commit no basta, queda en el historial.

## Registro del ensayo de instalación limpia

- Fecha: 27-11-2026
- Entorno: carpeta nueva en mi equipo
- Encontrado: "sin hallazgos"
- Corregido: sin nuevas correcciones
- Resultado final: el proyecto se clona, instala y ejecuta siguiendo solo este README.
