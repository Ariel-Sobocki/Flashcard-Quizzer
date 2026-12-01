# AI Edit Log

**Instructions:** Use this document to track all your interactions with AI assistants during the project. This log will help you reflect on your AI collaboration process and demonstrate your learning journey.

## How to Use This Log

For each AI interaction, create a new entry with the following structure:

### Entry Template
```
## [Date] - [Brief Description]

**Context:** What were you trying to accomplish?
**AI Tool Used:** Claude/ChatGPT/Copilot/etc.
**Prompt/Request:** What exactly did you ask the AI?
**AI Response:** Summary of what the AI generated (don't copy entire code blocks)
**Changes Made:** What modifications did you make to the AI's suggestions?
**Reasoning:** Why did you make those changes?
**Outcome:** What was the final result?
**Lessons Learned:** What did you learn from this interaction?
```

---

## Example Entry

> This entry shows the expected level of detail. It does **not** count toward your five required entries. Delete it before you submit.

### 2024-01-15 - Flashcard Loader Validation

**Context:** I needed a module that loads flashcards from a JSON file and rejects bad data with a clear message instead of a traceback.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Create `data_loader.py` with a function that loads flashcards from a JSON file. Support both a plain list of `{"front", "back"}` objects and a `{"cards": [...]}` wrapper. Raise a custom exception with a helpful message if the file is missing, the JSON is malformed, or a card has no `back`. Use type hints."

**AI Response:** Claude generated a `load_flashcards()` function and a `FlashcardLoadError` exception. It handled both JSON formats and a missing file, but it caught every exception with a bare `except:` and only checked for `front`.

**Changes Made:** 
- Replaced the bare `except:` with specific `FileNotFoundError` and `json.JSONDecodeError` handlers
- Added validation that every card has non-empty `front` and `back` strings
- Added the card's position to the error message so the user can find the bad entry

**Reasoning:** 
- A bare `except:` hides real bugs, including `KeyboardInterrupt`
- A card without a `back` would break the quiz loop later, far from the cause
- A message that names the bad card is far easier to act on

**Outcome:** The loader now rejects bad decks with one readable line, and `test_load_missing_required_field` passes.

**Lessons Learned:** 
- AI covered the happy path well but under-specified the error handling
- Naming the exact failure cases in the prompt produced better code than asking for "error handling"
- Each requirement in the prompt should map to a test

---

## Your Log Entries

### 2026-12-01 - Repositorio en GitHub, entorno virtual y dependencias

**Context:** Versionar el proyecto en GitHub desde el inicio y dejar un entorno virtual reproducible con las dependencias de requirements.txt, sin subir archivos generados ni credenciales.

**AI Tool Used:** Claude Code

**Prompt/Request:** "Vamos a preparar el repositorio y el entorno del proyecto Flashcard Quizzer. La raíz del repositorio es project/starter/. Trabajá solo dentro de esa carpeta y no escribas código de aplicación. El repositorio de GitHub se va a llamar Flashcard-Quizzer y va a ser público. gh ya está autenticado: no me pidas tokens ni contraseñas, no los escribas en ningún archivo ni en la URL del remoto, y no ejecutes gh auth login ni cambies la configuración de autenticación.

Hacé lo siguiente en orden, mostrándome el comando y su salida en cada paso:

1. Verificaciones previas: que python3 --version sea 3.10 o superior, que python3 -m venv esté disponible, que git esté instalado y que gh auth status muestre una sesión activa. Si algo falla, frená y explicame cómo resolverlo, sin instalar paquetes del sistema por tu cuenta.
2. .gitignore: revisá el actual y agregá solo lo que falte de esta lista, sin borrar nada: .venv/, .env, .env.*, .claude/settings.local.json, .mypy_cache/ y coverage.xml. Mostrame el diff.
3. Entorno virtual: creá .venv con python3 -m venv .venv, actualizá pip dentro del venv y corré pip install -r requirements.txt usando el pip del venv (.venv/bin/pip), nunca el pip global ni sudo. No modifiques requirements.txt. Si un paquete falla, mostrame el error completo y proponé una solución antes de aplicarla.
4. Verificación del entorno: corré .venv/bin/python -m pytest --version, .venv/bin/flake8 --version, .venv/bin/mypy --version y .venv/bin/bandit --version. Después corré .venv/bin/pip check para detectar conflictos entre dependencias.
5. README: agregá a la sección de instalación del README.md los comandos para recrear el entorno (clonar, crear el venv, activarlo e instalar los requisitos), sin tocar el resto del README.
6. Git: git init -b main (si todavía no es un repositorio), git status y luego listame exactamente los archivos que se van a commitear. Confirmá que no aparezcan .venv/, \_\_pycache\_\_/ ni archivos .env, y revisá que ninguno contenga credenciales (por ejemplo, revisando .claude/mcp.json).
7. Antes de crear el repositorio en GitHub, commitear y pushear, esperá mi confirmación explícita. Mostrame primero el comando exacto de gh que vas a usar.
8. Con mi OK: primer commit con el mensaje chore: estructura inicial del starter y configuración del entorno, y después gh repo create Flashcard-Quizzer --public --source=. --remote=origin --push. Al final mostrame git remote -v, git log --oneline y la URL del repositorio (gh repo view --json url -q .url)."

**AI Response:** Antes del push, la IA se detuvo y pidió confirmación con este resumen:

- Verificaciones previas: todas pasaron. Python 3.10.12, venv disponible, git 2.34.1 y gh con sesión activa como Ariel-Sobocki.
- .gitignore: faltaban las seis entradas y las agregó al final sin borrar nada (mostró el diff). .claude/settings.local.json quedó cubierto, aunque ese archivo todavía no existe.
- Entorno virtual: creó .venv, actualizó pip de 22.0.2 a 26.3 y todos los requisitos se instalaron sin errores con .venv/bin/pip. No tocó requirements.txt.
- Verificación del entorno: pytest 9.2.0, flake8 7.4.1, mypy 2.4.1 y bandit 1.9.4 responden. `.venv/bin/pip check` dice "No broken requirements found."
- README: en "Getting started", paso 1, agregó un bloque para recrear el entorno (`git clone https://github.com/Ariel-Sobocki/Flashcard-Quizzer.git`, creación y activación de .venv, instalación de requisitos). El resto del README quedó igual.
- Git: inicializó el repositorio con git init -b main dentro de project/starter/ y listó los 20 archivos a commitear. No aparecen .venv/, \_\_pycache\_\_/ ni archivos .env. Revisó .claude/mcp.json (solo comandos y PYTHONPATH/PATH) y buscó patrones de tokens y claves en todos los archivos: las dos coincidencias son texto descriptivo, no secretos.
- Señaló una diferencia con la configuración del proyecto: .claude/CLAUDE.md dice que en el workspace provisto de Udacity se instala directo, sin venv. Usó .venv porque se lo pedí y porque esto corre en mi WSL, no en ese workspace.
- Mostró los comandos exactos que iba a ejecutar (git add -A, git commit, gh repo create Flashcard-Quizzer --public --source=. --remote=origin --push, y las verificaciones finales) y avisó que el commit fallaría si git config user.name/user.email no estaban configurados.

Con mi confirmación: commit `7e7fbaf` con 20 archivos y `gh repo create Flashcard-Quizzer --public --source=. --remote=origin --push`. El remoto quedó como `https://github.com/Ariel-Sobocki/Flashcard-Quizzer.git`.

**Changes Made:** No hice cambios: revisé el diff del .gitignore, la lista de archivos a commitear y el comando de gh, y di el OK.

**Reasoning:**

- Sección 3 (seguridad): la URL del remoto no contiene un token, porque la autenticación pasa por `gh auth git-credential`. Ningún archivo commiteado tiene credenciales (revisó .claude/mcp.json y buscó patrones de tokens). .env, .env.\*, .venv/ y .claude/settings.local.json quedaron en el .gitignore, sin borrar las entradas originales.
- Sección 6 (dependencias): instaló con el pip del venv (`which pip` → `.venv/bin/pip`), no modificó requirements.txt y `pip check` no reportó conflictos.
- Pendiente para la revisión global del paso 8 (sección 6, "¿Las dependencias son adecuadas y necesarias?"): requirements.txt incluye requests, click, pydantic y sphinx, que este proyecto no usa.

**Outcome:** Repositorio público en <https://github.com/Ariel-Sobocki/Flashcard-Quizzer> con el commit inicial `7e7fbaf`. En GitHub no aparecen .venv/ ni \_\_pycache\_\_/. El venv funciona con Python 3.10.12, pytest 9.2.0, flake8 7.4.1, mypy 2.4.1 y bandit 1.9.4.

**Lessons Learned:**

- Pedir en el prompt una confirmación explícita antes de las acciones irreversibles (crear el repositorio y hacer el push) funcionó: la IA se detuvo, mostró los comandos exactos y esperó el OK.
- Pedir el diff y la lista de archivos antes del commit permite revisar la seguridad antes de publicar.
- La IA avisó que .claude/CLAUDE.md dice que se instala sin venv. Conviene actualizar ese archivo o tenerlo en cuenta en las próximas tareas.

---

### 2026-12-01 - Plan de arquitectura y modelo de datos

**Context:** Acordar la estructura de módulos y las firmas públicas antes de escribir código, para usarlas como base de los tests (TDD).

**AI Tool Used:** Claude Code

**Prompt/Request:**

Prompt 1.2 (configuración de las herramientas):

> "En este repo (el starter de Flashcard Quizzer) creá la configuración de las herramientas de calidad, sin código de aplicación todavía:
>
> - setup.cfg con una sección [flake8] (max-line-length = 88, compatible con black, y exclude para .venv, htmlcov y \_\_pycache\_\_).
> - .coveragerc que mida el código del proyecto y omita .venv/\*, tests/\* y .claude/\*.
> - Una sección [mypy] en setup.cfg con disallow_untyped_defs = True.
> - pytest.ini con testpaths = tests.
>
> Verificá que .gitignore incluya .venv/, htmlcov/ y .coverage. Explicame en una línea para qué sirve cada opción."

Prompt 1.3 (plan de arquitectura y modelo):

> "Estoy construyendo un CLI en Python 3.10+ llamado Flashcard Quizzer, partiendo del starter de este repo (main.py, data/, utils/, tests/). Requisitos:
>
> - Carga tarjetas desde JSON, en formato lista o en formato {"cards": [...]}.
> - Tres modos de quiz (sequential, random, adaptive), implementados con el patrón Strategy.
> - Una Factory que elige el modo según el flag -m.
> - Un Observer para desacoplar el motor de la UI y de las estadísticas.
> - Feedback con colores y una tabla de estadísticas al final.
>
> Decisiones ya tomadas:
>
> | Tema | Decisión |
> | --- | --- |
> | Versión de Python | 3.10 o superior (para poder escribir str \| Path y X \| None) |
> | Comparación de respuestas | Sin distinguir mayúsculas y con strip() en los dos lados |
> | Adaptive | Primero recorre todas las cartas; las falladas vuelven a la cola, priorizando las más falladas; corta al no quedar pendientes o al llegar a max_rounds=3 |
> | "Términos omitidos" | Todo front que se falló al menos una vez, sin duplicados y en orden de aparición |
> | Flag --stats | Siempre se muestra un resumen compacto con los tres datos que exige la consigna: total de preguntas, % de precisión y términos omitidos. Con --stats se muestra en su lugar la tabla completa, que agrega aciertos e incorrectas, en un formato tabular alineado |
> | Salir | exit, Ctrl+C o Ctrl+D cortan el quiz y igual muestran las estadísticas de lo respondido |
> | Colores | Códigos ANSI sin dependencias, desactivados si no hay TTY o si existe NO_COLOR |
>
> Todavía no escribas el código de los módulos. Primero proponé:
>
> 1. La lista de módulos con la responsabilidad de cada uno: main.py, data_loader.py, utils/file_handler.py, quiz_engine.py, stats.py, ui.py y models.py.
> 2. Las firmas públicas de las clases y funciones principales, con type hints.
> 3. Un diagrama de dependencias en texto.
>
> Regla: quiz_engine.py y stats.py no deben importar ui.py ni usar print/input. Después generá solo models.py: una @dataclass(frozen=True) Flashcard con front: str y back: str, con su docstring."

**AI Response:**

- **Prompt 1.2:** creó setup.cfg, .coveragerc y pytest.ini, y explicó cada opción. Agregó por su cuenta, y lo avisó, `extend-ignore = E203, E701, E704` en flake8 (para que sea compatible con black de verdad), `python_version = 3.10` y un `exclude` para .venv y htmlcov en mypy, y `show_missing = True` en el reporte de coverage. El .gitignore ya tenía .venv/, htmlcov/ y .coverage, así que no lo tocó. flake8, mypy y black pasaron, y el reporte de coverage mostró solo main.py y utils/\_\_init\_\_.py, así que las exclusiones funcionan (pytest termina con código 5 porque todavía no hay tests).
- **Prompt 1.3:** propuso los módulos, las firmas y el diagrama, y generó models.py como se pedía. **Pero además escribió todos los módulos** (data_loader.py, utils/file_handler.py, quiz_engine.py, stats.py, ui.py) y reescribió main.py, aunque el prompt decía "Todavía no escribas el código de los módulos". Ese código cambiaba algunas firmas de su propia propuesta sin pedir aprobación (por ejemplo, `incorrect` como propiedad, `show_welcome` agregado, un `RuntimeError` en `AdaptiveStrategy.record`, `-f` con `type=Path`). Además, sus nombres no coincidían con los prompts A de la guía (`load_deck`, `StrategyFactory`, `StatsCollector` en lugar de `load_flashcards`, `QuizModeFactory`, `SessionStats`).

**Changes Made:**

- Le señalé que el prompt pedía solo la propuesta y models.py. Reconoció el error ("interpreté 'completemos la tarea' como permiso para implementar todo. No lo era") y propuso revertir sin tocar nada hasta mi OK.
- Con mi OK, borró los cinco módulos, restauró main.py con `git checkout -- main.py` y limpió las cachés \_\_pycache\_\_. Quedaron solo models.py, setup.cfg, .coveragerc y pytest.ini.
- Elegí las firmas de la guía (las de los prompts A de los pasos 2 a 6) en lugar de las de la IA y las guardé en docs/architecture.md, con tres puntos abiertos para resolver en los pasos 2, 3 y 5.

**Reasoning:**

- TDD: si el código de producción ya existe, los tests de la fase RED no fallan por la razón esperada y el ciclo RED → GREEN pierde sentido. Por eso revertí el código en lugar de adaptarlo.
- Las firmas de la guía ya están en todos los prompts A y en los nombres de test obligatorios. Adoptar las de la IA obligaba a reescribir esos prompts.
- Revisión del diseño: no hay dependencias circulares en tiempo de ejecución, no propuso módulos de más (son los 7 pedidos) y respetó casi toda la tabla de decisiones.
- La IA detectó un problema en la tabla: si una carta acertada sale de la cola, todas las pendientes de una ronda tienen la misma cantidad de fallos, así que "priorizar las más falladas" nunca cambia el orden. Lo anoté como punto abierto para el paso 3, porque el prompt A de ese paso pide testear justamente esa prioridad.

**Outcome:** Configuración de las herramientas lista (setup.cfg, .coveragerc y pytest.ini), models.py con `Flashcard` y docs/architecture.md con las firmas aprobadas, el diagrama de dependencias y los puntos abiertos. No queda código de producción adelantado: el TDD del paso 2 empieza limpio.

**Lessons Learned:**

- "No escribas código todavía" no alcanzó: la IA lo interpretó como sugerencia. Para las tareas de solo diseño conviene decir explícitamente qué archivos puede crear y pedirle que se detenga después de la propuesta.
- Revisar `git status` después de cada prompt muestra enseguida si la IA tocó más archivos de los pedidos.
- Fijar las firmas antes de escribir código evita que la IA invente su propia interfaz. Hay que pegarlas en cada prompt.
- Una revisión de la IA puede encontrar contradicciones en mis propias decisiones de diseño (la prioridad de adaptive). Vale la pena leer esos comentarios aunque la respuesta tenga otros problemas.

---

### [Date] - [Brief Description]

**Context:** 

**AI Tool Used:** 

**Prompt/Request:** 

**AI Response:** 

**Changes Made:** 

**Reasoning:** 

**Outcome:** 

**Lessons Learned:** 

---

## Tips for Effective AI Collaboration

### 1. Be Specific in Your Requests
- ❌ "Write a function"
- ✅ "Write a function that validates email addresses using regex, returns a boolean, and includes proper error handling"

### 2. Provide Context
- Include relevant code snippets
- Explain the larger goal
- Mention any constraints or requirements

### 3. Review and Understand
- Never copy AI code without understanding it
- Ask for explanations of complex logic
- Test the code before accepting it

### 4. Iterate and Refine
- Use follow-up questions to improve the code
- Ask for alternative implementations
- Request code reviews and suggestions

### 5. Document Your Process
- Keep detailed notes in this log
- Explain your decision-making process
- Track what works and what doesn't

## Common AI Collaboration Patterns

### Code Generation
- Initial implementation of classes/functions
- Boilerplate code creation
- Test case generation

### Code Review
- Ask AI to review your code for issues
- Request suggestions for improvements
- Get feedback on code structure

### Problem Solving
- Debugging help
- Algorithm suggestions
- Architecture advice

### Learning and Explanation
- Ask for explanations of complex concepts
- Request examples of design patterns
- Get guidance on best practices

## Reflection Questions

As you work through the project, consider these questions:

1. **What types of tasks did AI help with most effectively?**
2. **Where did you need to make the most modifications to AI suggestions?**
3. **What patterns did you notice in AI strengths and weaknesses?**
4. **How did your prompting technique improve over time?**
5. **What would you do differently in future AI collaborations?**

## Summary Statistics

At the end of your project, fill out these statistics:

- **Total AI interactions:** ___
- **Lines of AI-generated code used:** ___
- **Lines of AI-generated code modified:** ___
- **Most helpful AI interaction:** ___
- **Most challenging AI interaction:** ___
- **Biggest lesson learned:** ___

---

**Note:** This log is a required component of your final project report. Be thorough and honest in your documentation to demonstrate your learning process and AI collaboration skills.