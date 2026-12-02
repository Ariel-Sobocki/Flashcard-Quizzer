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

### 2026-12-01 - Capa de datos y validación (TDD + revisión)

**Context:** Cargar mazos en formato lista (`glossary.json`) u objeto `{"cards": [...]}` (`python_basics.json`) y que cualquier problema con el archivo termine en un mensaje claro, nunca en un traceback.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Prompt A (RED):** "Vamos a trabajar con TDD. Fase RED: escribí solo los tests, todavía no escribas código de producción." Con la interfaz de docs/architecture.md (`read_json_file(path: str | Path) -> Any`, `load_flashcards(path: str | Path) -> list[Flashcard]` y `FlashcardLoadError(Exception)`), crear tests/test_flashcard_loader.py con los tres tests obligatorios (`test_load_valid_flashcards_array`, `test_load_invalid_json`, `test_load_missing_required_field`) y además: formato objeto, archivo inexistente, mazo vacío, `back` que no es string, `front` vacío, raíz inválida, `{"cards": "x"}`, objeto sin `cards`, `strip()`, mensaje con la línea del error de JSON, mensaje con el índice de la carta y que no se filtre `json.JSONDecodeError`. Usar `tmp_path`, `parametrize` y un smoke test con los mazos reales, y mostrar que todos fallan por la razón esperada.
- **Prompt B (GREEN + REFACTOR):** implementar utils/file_handler.py y data_loader.py con el código mínimo para que pasen los tests, sin modificar tests/. Restricciones: `with open(..., encoding='utf-8')` y `json.load` (nada de `eval`, `pickle` ni `yaml.load`), excepciones específicas encadenadas con `raise FlashcardLoadError(...) from err`, nada de `except:` ni `except Exception`, sin `print`, type hints, docstrings con `Raises:` y PEP 8. Después, proponer mejoras de legibilidad (por ejemplo, `_validate_card(raw, index)`).
- **Prompt C (REVIEW):** revisar data_loader.py y utils/file_handler.py con el checklist, secciones 1 (entradas y salidas), 3 (seguridad) y 5 (manejo de excepciones), con foco en deserialización segura, path traversal, mensajes de error, cierre del archivo con `with` y el caso de un JSON de 500 MB. Sin modificar archivos.
- **Prompt D (FIX):** "Aplicá solo los hallazgos #1, #2, #3, #5 y #7 […]. Rechazo el #4 […] y el #6 […]. Por cada hallazgo que sea un bug o un caso límite, primero agregá un test que lo reproduzca y mostrame que falla, y después corregilo. No modifiques los tests existentes." (el prompt completo, con la descripción de cada hallazgo, está en la conversación).

**AI Response:**

- **RED:** escribió solo tests/test_flashcard_loader.py, con 13 funciones de test que dan 28 casos con `parametrize`: los tres obligatorios, 15 casos inválidos (mazo vacío, `back` 123 o null, `front` vacío o con solo espacios, campo faltante, carta que no es objeto, raíz número, string o null, `{"cards": "x"}`, objeto sin `cards`), `strip()`, mensajes con la línea y con el índice, `read_json_file` con UTF-8 (`Ñandú`) y el smoke test de los dos mazos de data/ (10 y 8 cartas).
  - Falló por la razón esperada, pero como **un solo error de colección**: `ModuleNotFoundError: No module named 'data_loader'`. Como el import está al principio del archivo, pytest se corta antes de correr los tests. La IA lo explicó y ofreció crear un `data_loader.py` mínimo con `NotImplementedError` para ver fallar cada caso por separado, aclarando que eso ya sería código de producción.
  - Señaló decisiones propias para revisar: el índice de la carta empieza en 0 (la tercera carta es el índice 2), porque architecture.md no lo definía; no testeó los errores de `read_json_file`, porque dependían del punto abierto 1; y agregó por su cuenta verificaciones de `__cause__` en el JSON inválido y en el archivo inexistente, porque architecture.md pide encadenar con `from err`.
- **GREEN:** `read_json_file` abre con `with open(path, encoding="utf-8")` y `json.load`, y no captura nada: las excepciones estándar suben y están en `Raises:`. Así resolvió el punto abierto 1 de architecture.md: `file_handler` no importa `FlashcardLoadError` y no hay import circular. `load_flashcards` captura por separado `FileNotFoundError`, `IsADirectoryError`, `PermissionError`, `UnicodeDecodeError` y `json.JSONDecodeError`, y relanza cada una con `raise FlashcardLoadError(...) from err`. Los 28 tests pasaron en la primera corrida, sin modificar tests/.
- **REFACTOR:** dividió `load_flashcards` en `_read_deck_json` (traduce los errores de E/S y de JSON), `_extract_card_list` (acepta los dos formatos y rechaza el mazo vacío) y `_validate_card(raw, index, source)`, con un parámetro más que el ejemplo para que los mensajes sigan nombrando el archivo. Además agregó la constante `REQUIRED_FIELDS`. Para comprobar que el comportamiento no cambió, antes de refactorizar guardó el mensaje y el tipo de `__cause__` de 21 entradas (incluidos el directorio y el archivo no UTF-8, que los tests no cubrían) y después del refactor el diff dio idéntico. black, isort, flake8, mypy y bandit pasaron, y los 28 tests siguieron en verde.
  - Informó una cobertura del 94%, con las líneas de directorio, permiso denegado y archivo no UTF-8 sin cubrir. Como no podía tocar tests/, sugirió los tres tests que faltaban (con `skipif` para root), los mismos que después fueron el hallazgo #7.
- **Revisión manual (parte 1):** valida todas las cartas (con la tercera carta sin `back`, el error dice "índice 2"); no hay `print` ni `except Exception`; los imports son de la biblioteca estándar. Las pruebas a mano con archivo inexistente, directorio, JSON truncado, archivo binario, `../../etc/passwd` y `/etc/passwd` terminaron en `FlashcardLoadError` con mensajes claros, sin mostrar el contenido del archivo. Pero con entradas raras aparecieron tracebacks.
- **REVIEW (prompt C):** 7 hallazgos y veredicto "necesita cambios":
  - #1 (alta): un JSON con 100.000 niveles de anidamiento produce un `RecursionError` sin capturar.
  - #2 (media): un número de 5000 dígitos produce un `ValueError` sin capturar.
  - #3 (media): otros `OSError` (nombre de archivo demasiado largo, symlinks en loop) no se capturan.
  - #4 (baja): con un FIFO el programa se cuelga.
  - #5 (baja): un JSON de 500 MB necesitaría ~6 GB de memoria (medido: un mazo de ~45 MB llegó a un pico de 560 MB).
  - #6 (baja): un archivo con BOM se rechaza.
  - #7 (baja): no hay tests para directorio, falta de permiso y archivo binario (cobertura del 94%).
- **FIX (prompt D):** agregó tests/test_flashcard_loader_edge_cases.py con 7 tests. Los 4 de #1, #2 y #3 fallaron primero con `RecursionError`, `ValueError` y `OSError` (Errno 36 y 40); los 3 del #7 pasaron, porque ese código ya funcionaba. Después agregó a `_read_deck_json` los `except` de `ValueError` (después de `JSONDecodeError`), `RecursionError` y `OSError` (después de las subclases específicas), y documentó el límite de memoria en los docstrings.

**Changes Made:**

- Apliqué los hallazgos #1, #2 y #3 (con un test que los reproduce antes de cada corrección), el #5 solo como documentación y el #7 (tests nuevos).
- Rechacé el #4 y el #6.
- No modifiqué tests/test_flashcard_loader.py: los tests nuevos van en un archivo aparte.

**Reasoning:**

- #1, #2 y #3, sección 5 (manejo de excepciones): el objetivo del paso es "nunca un traceback", y esas tres excepciones llegaban hasta el usuario. Además, sección 3 (stack traces filtrados): un traceback expone detalles internos.
- #5, secciones 3 y 4 (memoria): un mazo de flashcards es chico, así que documentar el límite alcanza y no hace falta agregar código de streaming ni un límite de tamaño.
- #7, sección 1 (testing con condiciones de borde): esas tres ramas del código no tenían ningún test.
- Rechazo del #4, sección 3 (validación de rutas): la ruta la escribe el mismo usuario que corre el programa, no hay una frontera de privilegios que proteger, y un FIFO o un dispositivo no es una entrada realista para un mazo.
- Rechazo del #6, sección 1 (entradas y salidas): el formato esperado es JSON en UTF-8, y el error actual ya explica el problema ("Unexpected UTF-8 BOM"). Prefiero un formato estricto y claro.
- Seguridad, sin hallazgos: `json.load` es una deserialización segura; los mensajes muestran solo la ruta que escribió el usuario y el error de sintaxis; el archivo se cierra con `with`.

**Outcome:** 35 de 35 tests en verde (`python -m pytest`), flake8 y mypy sin errores, bandit sin hallazgos. Cobertura del 100% en data_loader.py y utils/file_handler.py (antes, 94%).

**Lessons Learned:**

- Los tests del prompt A cubrían bien los errores típicos, pero no los raros: el anidamiento extremo, los números enormes y los `OSError` poco comunes solo aparecieron al probar a mano con entradas maliciosas. La revisión manual sigue siendo necesaria aunque los tests estén en verde.
- El orden de los `except` importa: `JSONDecodeError` es una subclase de `ValueError`, y `FileNotFoundError` lo es de `OSError`. Si las genéricas van primero, los mensajes específicos nunca se muestran.
- Pedir "primero el test que falla, después el arreglo" deja una prueba de que el bug existía y de que quedó resuelto.
- En la fase RED, si el módulo todavía no existe, el import falla al recolectar los tests y pytest muestra un solo error en lugar de un fallo por test. Es la razón esperada, pero no prueba que cada test esté bien escrito. La alternativa es un esqueleto mínimo que lance `NotImplementedError`.
- Para un REFACTOR, comparar la salida de muchas entradas antes y después del cambio (incluidos los casos sin tests) da más confianza que mirar solo los tests en verde.
- La IA marcó por su cuenta las decisiones que tomó sin que estuvieran especificadas (por ejemplo, el índice desde 0). Conviene leerlas y confirmarlas, y pasarlas a architecture.md para que no se pierdan.
- Medir en lugar de suponer: probar el consumo de memoria con un archivo real dio un número concreto (~12 veces el tamaño del archivo) para documentar el límite.
- La guía pide correr el prompt C en una sesión nueva; esta vez lo corrí en la misma sesión que el prompt D.

---

### 2026-12-01 - Modos de quiz con el patrón Strategy (TDD + revisión)

**Context:** Implementar en quiz_engine.py la ABC `QuizMode` y los modos `SequentialMode`, `RandomMode` y `AdaptiveMode`, para que el motor pueda cambiar de modo sin saber cuál está usando. Antes había que resolver el punto abierto 2 de architecture.md: con rondas simples, "priorizar las más falladas" nunca cambiaba el orden.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Prompt A (RED):** "Vamos a trabajar con TDD. Fase RED: escribí solo los tests, todavía no escribas código de producción." Con la interfaz de architecture.md, crear tests/test_quiz_modes.py con `test_adaptive_mode_behavior` (una carta fallada vuelve a aparecer después de la primera pasada) y además: `QuizMode` no se puede instanciar; Sequential respeta el orden de 1 a N y después devuelve `None`; Random con `random.Random(42)` es determinista, entrega todas las cartas una vez y no muta la lista original; Adaptive con todas correctas no repite nada; si el usuario siempre falla, Adaptive respeta `max_rounds`; la carta más fallada aparece antes que una fallada una sola vez; lista vacía lanza `ValueError` en los tres modos (con `parametrize`). Simular las respuestas con `record_result` dentro de un loop sobre `next_card`.
- **Prompt B (GREEN + REFACTOR):** implementar el código mínimo sin modificar tests/. Restricciones: `QuizMode` ABC con `@abstractmethod next_card` y `record_result` que no hace nada por defecto; `RandomMode` baraja una copia con el rng inyectado, nunca el módulo `random` global; `AdaptiveMode` sin loops infinitos y con una explicación previa del algoritmo y su complejidad en 3 o 4 líneas; sin `print` ni `input`; type hints, docstrings y PEP 8. Después, proponer y aplicar mejoras de legibilidad.
- **Ciclo extra (RED + GREEN):** respondí "si implemente los 2" para que agregara tests de los dos casos que la IA había señalado como no cubiertos (`max_rounds <= 0` y cartas repetidas en el mazo), y después "si" a la fase GREEN. También le pedí pasar el algoritmo a architecture.md y al log.
- **Prompt C (REVIEW, en una sesión nueva):** revisar quiz_engine.py con el checklist, secciones 1 (lógica y algoritmo), 4 (eficiencia del algoritmo) y 7 (testeabilidad e inyección de dependencias), con foco en bucles infinitos, la complejidad de la cola de Adaptive (`list.pop(0)` o `sorted` en cada llamada), estado compartido entre instancias (listas como argumento por defecto) y que el `rng` sea inyectable. Sin modificar archivos.
- **Prompt D (FIX):** "Aplicá solo los hallazgos #1, #4. Rechazo el #2 porque es sobrecomplicación (checklist: 'Problemas frecuentes del código generado por IA', punto 1): el único que llama a record_result es el motor, siempre con la carta que devolvió next_card. Rechazo el #3 porque la complejidad ya es aceptable (sección 4: O(N) por ronda, con N y max_rounds chicos). Rechazo el #5 porque es estilo y random.Random siempre es verdadero (sección 2, sin impacto). Por cada hallazgo que sea un bug o un caso límite, primero agregá un test que lo reproduzca y mostrame que falla, y después corregilo. No modifiques los tests existentes. Al final corré python -m pytest, flake8 quiz_engine.py y mypy quiz_engine.py, y mostrame la salida."

**AI Response:**

- **Antes de escribir los tests**, la IA notó que el punto abierto 2 hacía imposible testear la prioridad y me ofreció dos algoritmos. Elegí "pendiente hasta 2 aciertos": la ronda 1 recorre todo el mazo; una carta fallada queda pendiente hasta acertarla 2 veces; cada ronda siguiente ordena las pendientes por fallos acumulados (empate = orden del mazo); corta sin pendientes o al llegar a `max_rounds`, contando la ronda 1.
- **RED:** escribió solo tests/test_quiz_modes.py, con 10 funciones de test que dan 15 casos con `parametrize`. Un helper `run_quiz` hace el loop `next_card` → `record_result`, con un tope de 200 pasos para que un loop infinito falle en lugar de colgarse; `scripted` define la respuesta de cada carta según la vez que se pregunta. El test de prioridad fija la secuencia exacta `[q1, q2, q3, q1, q2, q2, q1]`, donde q2 (2 fallos) sale antes que q1 aunque q1 está primera en el mazo. El de `max_rounds` prueba con 1, 2, 3 y 5 que cada carta aparece exactamente `max_rounds` veces. Falló como **un solo error de colección**, `ModuleNotFoundError: No module named 'quiz_engine'`, igual que en el paso 2.
- **GREEN:** explicó el algoritmo antes del código, con complejidad O(max_rounds · N log N) en tiempo y O(N) en memoria; no hay loop infinito porque el contador de rondas tiene tope. Implementó las cuatro clases y los 15 tests pasaron.
- **REFACTOR:** `RandomMode` pasó a heredar de `SequentialMode` (una pasada secuencial sobre una copia barajada) y desapareció el código repetido; `next_card` de Adaptive quedó en dos líneas, con `_start_next_round()` y `_is_pending()`; `Counter` en lugar de `dict.get(c, 0)`; la constante `HITS_TO_CLEAR = 2`; docstrings con `Args:` y `Raises:`. La suite completa siguió en verde (50 tests). No corrió flake8 ni mypy porque no los encontró: usó `python3` del sistema en lugar del venv.
- **Casos no cubiertos:** la IA señaló por su cuenta dos casos sin test: `max_rounds <= 0` (hacía solo la primera pasada) y cartas repetidas en el mazo (comparten los contadores y aparecían dos veces en la misma ronda de repaso).
- **Ciclo extra:** agregó 3 casos de test que fallaron por la razón esperada (`DID NOT RAISE ValueError` y una secuencia con una carta de más). Después agregó un `ValueError` para `max_rounds < 1` en el constructor, y en `_start_next_round()` usó `dict.fromkeys(self._cards)` para no repetir cartas en los repasos. 53 tests en verde. Actualizó architecture.md (sección "Comportamiento de `AdaptiveMode`" y punto abierto 2 resuelto) y escribió una primera versión de esta entrada.
- **Revisión manual (parte 1):**
  - Con 3 cartas, fallando siempre la segunda y `max_rounds=3`: ronda 1 → Q1 ✓, Q2 ✗, Q3 ✓; ronda 2 → Q2 ✗; ronda 3 → Q2 ✗; después `None`. **Termina** después de 5 preguntas, y Q2 aparece **3 veces** (una por ronda). Lo confirmé corriendo el modo.
  - La explicación del algoritmo coincide con el código y con architecture.md: el `sort` estable se hace una vez por ronda y no en cada llamada, y `next_card` usa `deque.popleft()` (O(1)), no `list.pop(0)`.
  - `RandomMode` **no** usa `random.shuffle` sobre la lista original: baraja `self._cards`, la copia que hace `QuizMode.__init__`, con el `rng` inyectado. El estado del `random` global no cambia.
- **REVIEW (prompt C):** sin bucles infinitos, sin argumentos por defecto mutables ni estado compartido entre instancias, y el `rng` es inyectable. 5 hallazgos y veredicto "necesita cambios" (menores):
  - #1 (baja, sección 1): después de devolver `None`, un `record_result(q1, False)` tardío hacía que el siguiente `next_card` devolviera q1: el quiz "revivía".
  - #2 (baja, sección 1): `record_result` acepta cartas que no están en el mazo, las cuenta y nunca las pregunta.
  - #3 (baja, sección 4): `dict.fromkeys(self._cards)` se recalcula en cada ronda.
  - #4 (media, sección 7): no hay tests de `RandomMode` sin `rng` (que no use el `random` global) ni de que `AdaptiveMode` no mute la lista.
  - #5 (nit, sección 2): `rng or random.Random()` en lugar de `rng if rng is not None else ...`.
  - No aplican: sección 3 (no hay E/S ni entradas del usuario), E/S y memoria de la sección 4, sección 6 (código nuevo) y la señal de alerta de concurrencia.
- **FIX (prompt D):** agregó 3 tests al final de tests/test_quiz_modes.py, sin tocar los existentes. `test_adaptive_mode_stays_finished_after_returning_none` (#1) falló primero con `assert Flashcard(front='Q1', back='A1') is None`. Los dos del #4 (`test_random_mode_without_rng_asks_every_card_once`, que reemplaza `random.shuffle` por una función que falla y compara `random.getstate()`, y `test_adaptive_mode_does_not_mutate_original_list`) pasaron desde el principio, porque ese código ya funcionaba. Después agregó a `AdaptiveMode` una marca `_finished`: la primera vez que `next_card` devuelve `None`, la activa, y desde ahí siempre devuelve `None`.

**Changes Made:**

- Elegí el algoritmo de Adaptive entre las dos opciones que propuso la IA.
- Acepté agregar tests para los dos casos que la IA encontró sin cubrir, con las reglas que propuso: `ValueError` si `max_rounds < 1`, y una carta repetida se pregunta todas las veces en la primera pasada pero una sola vez por ronda de repaso.
- Apliqué los hallazgos #1 (con un test que lo reproduce antes de la corrección) y #4 (tests nuevos).
- Rechacé el #2, el #3 y el #5.

**Reasoning:**

- **Strategy:** los tres modos son algoritmos distintos para la misma tarea (elegir la próxima carta), con la misma interfaz `next_card` / `record_result`. El motor solo conoce `QuizMode`, así que se puede agregar un modo nuevo (por ejemplo, "Repetición Espaciada") sin tocar el motor. `record_result` con una implementación vacía por defecto evita que Sequential y Random tengan que implementar algo que no usan.
- "Pendiente hasta 2 aciertos" hace que la prioridad tenga efecto real (una carta puede seguir pendiente con menos fallos que otra) y además tiene sentido para estudiar: acertar una vez después de fallar puede ser casualidad.
- Contar la ronda 1 dentro de `max_rounds` hace que el límite sea fácil de explicar: con el usuario fallando siempre, cada carta aparece exactamente `max_rounds` veces.
- `max_rounds < 1` no tiene un significado razonable, así que es mejor rechazarlo que hacer en silencio lo mismo que `max_rounds=1`.
- `Flashcard` es inmutable y se compara por valor, así que dos cartas iguales son la misma clave en los contadores; preguntarlas dos veces en un repaso no aporta nada.
- #1, sección 1 (lógica y algoritmo): `None` significa "el quiz terminó", y tiene que seguir siendo verdad aunque llegue una llamada tarde.
- #4, sección 7 (testeabilidad): la rama sin `rng` y la no mutación en Adaptive no tenían ningún test.
- Rechazo del #2, "Problemas frecuentes del código generado por IA", punto 1 (sobrecomplicación): el único que llama a `record_result` es el motor, siempre con la carta que devolvió `next_card`.
- Rechazo del #3, sección 4 (eficiencia del algoritmo): la complejidad ya es aceptable, O(N) por ronda con N y `max_rounds` chicos.
- Rechazo del #5, sección 2 (estilo): un `random.Random` siempre es verdadero, así que el cambio no tiene impacto.

**Outcome:** 56 de 56 tests en verde (`python -m pytest`), 21 de ellos en tests/test_quiz_modes.py. `flake8 quiz_engine.py` sin advertencias y `mypy quiz_engine.py`: "Success: no issues found in 1 source file". Todo corrido con el Python del venv (`.venv/bin/python -m ...`).

**Lessons Learned:**

- Un punto abierto en la arquitectura bloquea el TDD: sin una regla precisa no se puede escribir un test que falle o pase sin ambigüedad. Resolverlo antes de los tests evitó escribir un test que ningún algoritmo razonable podía pasar.
- Un test con la secuencia exacta (`[q1, q2, q3, q1, q2, q2, q1]`) documenta el algoritmo mejor que varios `assert x in lista`, y elegir un caso donde la prioridad contradice el orden del mazo prueba que el orden viene de los fallos y no de la casualidad.
- Poner un tope de pasos en el helper de los tests convierte un posible loop infinito en un fallo claro.
- Pedirle a la IA que nombre los casos que los tests no cubren encontró dos comportamientos dudosos que pasaban todos los tests.
- Los tests prueban el uso normal (`next_card` → `record_result` en orden), pero el hallazgo #1 apareció con una llamada fuera de ese orden. Vale la pena probar qué pasa cuando se usa la interfaz "mal".
- No todo hallazgo de la revisión merece un cambio: rechacé tres con un motivo del checklist, y eso también queda registrado.
- Las sesiones del paso 3 usaron `python3` del sistema y concluyeron que flake8 y mypy "no estaban instalados", cuando sí estaban en el venv. Hay que correr las herramientas con `.venv/bin/python -m` (o con el venv activado) en todos los prompts.
- Esta vez el prompt C sí se corrió en una sesión distinta de la que escribió el código, como pide la guía.

---

### 2026-12-01 - Factory para seleccionar el modo (TDD + revisión)

**Context:** Convertir el texto del flag `-m` en el `QuizMode` correcto sin una cadena de `if/elif`, y poder agregar modos nuevos (por ejemplo, "Repetición Espaciada") sin modificar la factory.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Prompt A (RED):** "Vamos a trabajar con TDD. Fase RED: escribí solo los tests, todavía no escribas código de producción." Clase `QuizModeFactory` en quiz_engine.py con `create(name, cards, **kwargs) -> QuizMode`, `available_modes() -> list[str]` y `register(name, mode_cls) -> None`. Agregar a tests/test_quiz_modes.py el test obligatorio `test_quiz_mode_factory` (con `parametrize` sobre los tres nombres, verificando con `isinstance` y con `type(...) is`) y además: nombre inválido → `ValueError` con la lista de modos válidos; sin distinguir mayúsculas ni espacios (`' Adaptive '`); `available_modes()` devuelve los tres; `register` permite crear un modo de prueba; `register` con una clase que no hereda de `QuizMode` → `TypeError`; los `kwargs` llegan al constructor. Con un fixture que restaure el registro después de cada test que llame a `register`.
- **Prompt B (GREEN + REFACTOR):** implementar `QuizModeFactory` con el código mínimo, sin modificar tests/. Restricciones: registro `_modes: dict[str, type[QuizMode]]`, prohibido usar `if/elif` para elegir la clase, métodos de clase o estáticos, type hints y docstrings. Después, proponer mejoras sin cambiar el comportamiento.
- **Prompt C (REVIEW):** revisar con el checklist, secciones 8 (extensibilidad y uso adecuado de patrones) y 2 (legibilidad), con foco en sobreingeniería, "sopa de patrones" (antipatrón de patrones_de_diseno.md), estado mutable global en el registro y nombres coherentes con el resto del proyecto.
- **Prompt D (FIX):** "Aplicá solo los hallazgos #1, #2. Rechazo el #3 porque reemplazar un modo registrado puede ser intencional (por ejemplo, para probar otra versión de random), y prohibirlo agrega una regla que nadie pidió (checklist: 'Problemas frecuentes del código generado por IA', punto 1, sobrecomplicación). Rechazo el #4 porque una clase abstracta registrada por error falla igual al primer create, con un mensaje claro (sección 8: no hace falta más código para un caso que no ocurre en la app). Por cada hallazgo que sea un bug o un caso límite, primero agregá un test que lo reproduzca y mostrame que falla, y después corregilo. No modifiques los tests existentes. Al final corré python -m pytest, flake8 quiz_engine.py y mypy quiz_engine.py, y mostrame la salida."

**AI Response:**

- **RED:** agregó 8 funciones de test que dan 13 casos con `parametrize`. Además del obligatorio: nombre inválido (`"turbo"` y `""`) con los tres modos en el mensaje; `" Adaptive "` y `"SEQUENTIAL"`; `available_modes()` comparado sin importar el orden; `register` con `LastFirstMode`, un modo de prueba que recorre el mazo al revés; `TypeError` con `dict` y `str`; `max_rounds=1` llega a Adaptive y `rng=random.Random(42)` llega a Random. El fixture `restore_registry` usa `monkeypatch` para darle a cada test una copia de `_modes` y devolver el original al terminar.
  - Para que los 21 tests anteriores siguieran corriendo, la IA no agregó `QuizModeFactory` al `import` del principio del archivo: los tests nuevos la toman con `quiz_engine.QuizModeFactory` desde un fixture. Así, en lugar de un único error de colección (como en los pasos 2 y 3), cada test nuevo falló por separado: 13 casos con `AttributeError: module 'quiz_engine' has no attribute 'QuizModeFactory'` y 21 en verde.
  - Señaló tres decisiones propias para revisar: el acceso por fixture, no fijar el orden de `available_modes()` y no testear si `register` normaliza el nombre.
- **GREEN:** `_modes` como `ClassVar` con los tres modos; `create` normaliza con `strip().lower()` y busca en el diccionario, y el `KeyError` se convierte en `ValueError` con los modos válidos (`from None`); `available_modes()` devuelve una copia de las claves; `register` valida con `issubclass` y lanza `TypeError`. Ningún `if/elif` elige la clase. Los 69 tests pasaron en la primera corrida, sin modificar tests/.
- **REFACTOR:** solo actualizó el docstring del módulo para mencionar Factory. No propuso más cambios porque el código ya era corto. Señaló dos comportamientos sin test: `register` no normalizaba el nombre y reemplazaba en silencio un modo existente.
- **Revisión manual (parte 1):**
  - Es la solución más simple: una clase con un diccionario y tres métodos de clase, sin metaclases, decoradores de registro, singletons ni `__new__` (verificado con grep). Es casi igual al `ExporterFactory` de patrones_de_diseno.md, más `register` y la normalización. No hay "sopa de patrones": la factory solo crea y los modos solo eligen cartas.
  - Se puede agregar un modo sin tocar la factory: registré un modo `Reverse` en tiempo de ejecución, apareció en `available_modes()` y `create("REVERSE", ...)` lo construyó.
- **REVIEW (prompt C):** 4 hallazgos y veredicto "necesita cambios" (menores):
  - #1 (media, sección 2): los mensajes de error estaban en inglés (`Unknown quiz mode 'turbo'...`) y los de data_loader.py en español; el de `-m` le llega al usuario.
  - #2 (media, sección 8): `register(" Spaced ", ...)` guardaba el nombre con espacios, así que `create("spaced")` no lo encontraba.
  - #3 (baja, sección 8): `register("random", OtraClase)` reemplaza `RandomMode` sin avisar.
  - #4 (baja, sección 8): `register` acepta la clase abstracta `QuizMode`, que falla recién en `create`.
  - Estado mutable global: `_modes` es un diccionario de clase que `register` modifica para todo el proceso. Para un CLI de un solo hilo es aceptable y es lo que permite extender sin tocar la factory; los tests están protegidos por el fixture y `available_modes()` devuelve una copia. No lo marcó como hallazgo.
  - Riesgo para el paso 6: si el CLI le pasa siempre `max_rounds` a `create`, `sequential` y `random` fallan con `TypeError: unexpected keyword argument 'max_rounds'`.
- **FIX (prompt D):** agregó 3 tests al final del archivo, que fallaron primero: los dos de los mensajes en español (`Regex pattern did not match`) y el de `register(" Last_First ", ...)` (`ValueError: Unknown quiz mode 'last_first'`). Después pasó los dos mensajes al español (`Modo de quiz desconocido: 'turbo'. Modos válidos: sequential, random, adaptive.` y `max_rounds debe ser al menos 1; se recibió 0.`) y agregó `_normalize`, que usan `create` y `register`. flake8 marcó una línea de 89 caracteres y la partió en dos.

**Changes Made:**

- Apliqué los hallazgos #1 y #2, cada uno con un test que lo reproduce antes de la corrección.
- Rechacé el #3 y el #4. El docstring de `register` deja documentado que un nombre existente se reemplaza.
- Anoté para el paso 6 que el CLI tiene que pasar `max_rounds` solo al modo adaptive.

**Reasoning:**

- **Factory:** crea el objeto según la entrada del usuario (el flag `-m`) y encapsula esa lógica en un solo lugar. El CLI no necesita conocer las clases de los modos, y con un registro en lugar de `if/elif` un modo nuevo se agrega con `register`, sin modificar la factory (principio abierto/cerrado). Factory y Strategy están en clases separadas, así que no hay "sopa de patrones".
- #1, sección 2 (nombres y convenciones coherentes con el proyecto): los mensajes que ve el usuario tienen que estar en el mismo idioma en toda la app.
- #2, sección 8 (extensibilidad): `create` y `register` tienen que aplicar la misma regla al nombre; si no, un modo registrado puede quedar inalcanzable.
- Rechazo del #3, "Problemas frecuentes del código generado por IA", punto 1 (sobrecomplicación): reemplazar un modo puede ser intencional, y prohibirlo agrega una regla que nadie pidió.
- Rechazo del #4, sección 8: una clase abstracta registrada por error falla igual al primer `create`, con un mensaje claro; no hace falta más código para un caso que no ocurre en la app.

**Outcome:** 72 de 72 tests en verde (`python -m pytest`), 37 de ellos en tests/test_quiz_modes.py. `flake8 quiz_engine.py` sin advertencias y `mypy quiz_engine.py`: "Success: no issues found in 1 source file". Todo corrido con el Python del venv.

**Lessons Learned:**

- Tomar la clase nueva desde un fixture, y no desde el `import` del principio, hace que en la fase RED cada test falle por separado y que los tests anteriores sigan corriendo. Es mejor que el único error de colección de los pasos 2 y 3.
- Un fixture con `monkeypatch` sobre el registro evita que un `register` de un test contamine a los demás, sin depender del orden de los tests.
- La IA siguió el idioma del prompt (inglés en el código) y no el de los mensajes que ya tenía el proyecto. Los mensajes al usuario conviene revisarlos contra los módulos existentes.
- Probar a mano un caso fuera del uso normal (`register(" Spaced ", ...)`) mostró un bug que ningún test cubría.
- Los tests nuevos fijan la frase exacta en español: si cambio la redacción, también hay que actualizarlos.
- Esta vez el prompt C se corrió en la misma sesión que escribió el código, no en una sesión nueva como pide la guía.

---

### 2026-12-01 - Motor del quiz, estadísticas y patrón Observer (TDD + revisión)

**Context:** Que el motor corra el ciclo de preguntas sin saber nada de la consola, y que la UI y las estadísticas se enteren de cada resultado por eventos. Antes había que resolver el punto abierto 3 de architecture.md: el ciclo de imports entre quiz_engine.py y stats.py, y quién crea el `SessionStats` que devuelve `run()`.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Prompt A (RED):** "Vamos a trabajar con TDD. Fase RED: escribí solo los tests, todavía no escribas código de producción." Interfaz: `QuizObserver(ABC)` con `on_question`, `on_answer` y `on_finish`; `QuizEngine(mode, answer_provider)` con `attach`, `run() -> SessionStats` y el método estático `check_answer`; `SessionStats(QuizObserver)` en stats.py con `total`, `correct`, `accuracy` y `missed_terms`. Crear tests/test_quiz_engine.py y tests/test_stats.py con: `check_answer` con `parametrize` (mayúsculas, espacios, respuesta vacía); un observador espía que recibe `on_question` → `on_answer` por carta y `on_finish` una sola vez; corte con `None` que igual llama a `on_finish` y cuenta solo lo respondido; `record_result` con el resultado correcto (con un modo falso); `accuracy` con 0 preguntas y con 2 de 3 (`pytest.approx`); `missed_terms` sin duplicados en adaptive, con la carta fallada y después acertada, y en orden de aparición.
- **Prompt B (GREEN + REFACTOR):** implementar `QuizObserver` y `QuizEngine` en quiz_engine.py y `SessionStats` en stats.py con el código mínimo, sin modificar tests/. Restricciones: el motor solo conoce la interfaz `QuizObserver`; sin `print` ni `input`; el motor no captura `KeyboardInterrupt` (lo resuelve `answer_provider` en la UI devolviendo `None`); sin imports circulares (con `TYPE_CHECKING` si hace falta, explicando por qué); type hints, docstrings y PEP 8. Después, proponer mejoras sin cambiar el comportamiento.
- **Prompt C (REVIEW):** revisar con el checklist, secciones 1 (casos límite), 5 (estado consistente después de un error) y 8 (acoplamiento y cohesión, separación de responsabilidades), con foco en división por cero, estado inconsistente al salir a mitad del quiz, dependencias del motor con la UI y si la combinación Strategy + Factory + Observer está justificada o es "sopa de patrones".
- **Prompt D (FIX):** "Aplicá solo los hallazgos #1, #2. Del #1 aplicá solo la documentación: en los docstrings de run() y de answer_provider, aclará que si answer_provider lanza una excepción, on_finish no se llama, y que convertir Ctrl+C y Ctrl+D en None es responsabilidad de la UI (lo testeo en el paso 6). Rechazo el #3 porque un observador roto es un bug que tiene que aparecer, y taparlo deja el estado igual de inconsistente (sección 5: las excepciones se capturan en el nivel correcto, y no es el motor). Rechazo el #4 porque adjuntar dos veces el mismo observador es un error de quien llama y no ocurre en la app ('Problemas frecuentes del código generado por IA', punto 1, sobrecomplicación). Rechazo el #5 porque la estructura de módulos está fijada en architecture.md; lo reevalúo en la revisión global del paso 8 (sección 8). Por cada hallazgo que sea un bug o un caso límite, primero agregá un test que lo reproduzca y mostrame que falla, y después corregilo. No modifiques los tests existentes. Al final corré python -m pytest, flake8 quiz_engine.py stats.py y mypy quiz_engine.py stats.py, y mostrame la salida."

**AI Response:**

- **Antes de escribir los tests**, la IA frenó y me preguntó cómo resolver el punto abierto 3, porque los tests de `run()` dependían de eso: o el motor crea su propio `SessionStats`, o quien llama lo crea y lo pasa con `attach`. Elegí que lo cree el motor: lo registra como primer observador, `run()` lo devuelve y `on_finish` lo recibe, así que siempre hay estadísticas aunque nadie haga `attach`.
- **RED:** escribió tests/test_quiz_engine.py (19 casos, 11 de ellos de `check_answer`) y tests/test_stats.py (7). Usó un `SpyObserver` que anota los eventos en una lista compartida con el `answer_provider`, así el test de orden verifica `on_question` → respuesta → `on_answer` por carta. Usó un `FakeMode` que guarda cada `record_result`. El test de adaptive usa `QuizEngine` y `AdaptiveMode` reales: Q2 se falla en las 3 rondas y figura una sola vez. Agregó por su cuenta tres casos que el prompt no pedía: `""` es incorrecta pero no corta (solo `None` corta), la carta donde el usuario sale no se informa al modo, y dos observadores reciben las mismas estadísticas.
  - Los dos archivos nuevos fallaron con un error de colección cada uno: `ImportError: cannot import name 'QuizEngine'` y `ModuleNotFoundError: No module named 'stats'`. Esta vez no se podía evitar con un fixture, como en el paso 4, porque el espía tiene que heredar de `QuizObserver` al importar el archivo. Para mostrar que los 72 tests anteriores seguían en verde corrió pytest con `--continue-on-collection-errors`.
  - En la primera corrida, test_stats.py fallaba por `QuizEngine` y no por `stats`; la IA cambió el import para que el error fuera el del módulo que falta. También corrigió dos líneas largas que marcó flake8.
- **GREEN:** `QuizObserver` es una ABC con los tres métodos abstractos. `QuizEngine.run()` recorre las cartas con `on_question` → `answer_provider` → `check_answer` → `record_result` → `on_answer`, corta con `None` antes de corregir y llama a `on_finish` una vez al final. `check_answer` compara con `strip().lower()` y rechaza las respuestas vacías. `SessionStats` usa un `dict` como conjunto ordenado para `missed_terms` y devuelve `0.0` sin preguntas. Los 98 tests pasaron en la primera corrida.
  - **Import circular:** `stats.py` necesita `QuizObserver` al cargarse (hereda de él), y como el motor crea el `SessionStats`, `quiz_engine.py` lo necesita al ejecutarse, no solo para las anotaciones. La IA usó `TYPE_CHECKING` para las anotaciones (mypy lo ve, Python no lo ejecuta) y un import dentro de `QuizEngine.__init__`, que corre cuando los dos módulos ya terminaron de cargarse. Comprobó que se importan bien en los dos órdenes.
- **REFACTOR:** no aplicó cambios. Evaluó y descartó un `_notify` con `getattr` (mypy ya no verificaría las llamadas), reusar `QuizModeFactory._normalize` en `check_answer` (acoplaría el motor a la factory) y mover `QuizObserver` a otro módulo (cambia la estructura de architecture.md). Señaló dos casos sin test: `run()` dos veces y `lower()` en lugar de `casefold()`.
- **Revisión manual (parte 1):**
  - `grep -n "print\|input" quiz_engine.py stats.py` encontró dos líneas, pero son docstrings ("This module never prints or reads from the console"): no hay ninguna llamada a `print(` ni a `input(`.
  - `python -c "import quiz_engine, stats"` funciona, y en el orden inverso también.
  - Cortando en la primera pregunta: `total` 0, `correct` 0, `accuracy` 0.0, `missed_terms` vacío, eventos `on_question` y `on_finish`, y `record_result` no se llama. El estado es coherente.
- **REVIEW (prompt C):** sin división por cero, sin dependencias de la UI y sin "sopa de patrones": cada patrón está en su propia clase y resuelve un problema distinto (qué carta sale, cómo se elige el modo, quién se entera de los eventos). 5 hallazgos, todos probados a mano, y veredicto "necesita cambios" (menores):
  - #1 (media, sección 5): si `answer_provider` lanza una excepción (un `EOFError` o un Ctrl+C sin convertir), `on_finish` no se llama y el usuario no ve las estadísticas.
  - #2 (baja, sección 1): `run()` llamado dos veces vuelve a llamar a `on_finish`.
  - #3 (baja, sección 5): si un observador falla en `on_answer`, el modo y las estadísticas ya registraron la respuesta pero los demás observadores no.
  - #4 (baja, sección 1): el mismo observador adjuntado dos veces recibe cada evento dos veces.
  - #5 (baja, sección 8): quiz_engine.py tiene 334 líneas y cuatro responsabilidades, y necesita el import dentro de `__init__`.
- **FIX (prompt D):** agregó `test_run_twice_raises_and_does_not_finish_again`, que falló primero con `DID NOT RAISE RuntimeError`. Después agregó una marca `_has_run`: la segunda llamada lanza `RuntimeError("run() solo se puede llamar una vez por motor.")`. Para el #1 solo cambió los docstrings de `run()` y de `answer_provider`.

**Changes Made:**

- Elegí que el motor cree su propio `SessionStats` (punto abierto 3).
- Apliqué el hallazgo #2 con un test que lo reproduce antes de la corrección, y el #1 solo como documentación.
- Rechacé el #3, el #4 y el #5.
- Dejé para el paso 6 el test de que la UI convierte Ctrl+C y Ctrl+D en `None`.

**Reasoning:**

- **Observer:** desacopla el motor de la UI y de las estadísticas. El motor solo avisa los eventos; no sabe si alguien los muestra en pantalla o los cuenta. Por eso se puede testear con un observador espía y un `answer_provider` falso, sin capturar `stdout` ni simular el teclado. Además, agregar otra salida (por ejemplo, guardar el historial) es agregar un observador, sin tocar el motor.
- **El motor crea las estadísticas:** así `run()` siempre devuelve algo coherente, y la UI no tiene que acordarse de adjuntar un `SessionStats` antes de correr el quiz.
- **Strategy + Factory + Observer no es "sopa de patrones":** cada patrón vive en su propia clase. `QuizEngine` usa un modo como estrategia y avisa a los observadores, dos papeles del mismo ciclo de preguntas.
- #1, sección 5 (estado consistente después de un error): con el contrato documentado, el paso 6 sabe qué tiene que garantizar la UI. Capturar las excepciones en el motor iría contra la decisión de diseño.
- #2, sección 1 (casos límite): `on_finish` tiene que llegar una sola vez por quiz, y repetir `run()` lo rompía.
- Rechazo del #3, sección 5 (las excepciones se capturan en el nivel correcto): un observador roto es un bug que tiene que aparecer, y taparlo deja el estado igual de inconsistente.
- Rechazo del #4, "Problemas frecuentes del código generado por IA", punto 1 (sobrecomplicación): adjuntar dos veces el mismo observador es un error de quien llama y no ocurre en la app.
- Rechazo del #5, sección 8: la estructura de módulos está fijada en architecture.md. Lo reevalúo en la revisión global del paso 8.

**Outcome:** 99 de 99 tests en verde (`python -m pytest`), 20 en tests/test_quiz_engine.py y 7 en tests/test_stats.py. `flake8 quiz_engine.py stats.py` sin advertencias y `mypy quiz_engine.py stats.py`: "Success: no issues found in 2 source files". Todo corrido con el Python del venv.

**Lessons Learned:**

- Cuando la IA se detuvo a preguntar por el punto abierto 3 antes de escribir los tests, evitó tests que fijaran una decisión que no había tomado yo.
- `TYPE_CHECKING` resuelve el ciclo solo para las anotaciones. Si un módulo necesita la clase del otro mientras el programa corre, hace falta un import diferido o mover la interfaz a otro módulo.
- Un error de colección por archivo frena toda la suite. `--continue-on-collection-errors` permite comprobar en la fase RED que los tests anteriores siguen en verde.
- El grep de la revisión dio falsos positivos por los docstrings: hay que leer cada coincidencia, o buscar `print(` e `input(`.
- La revisión tiene que pensar en las excepciones, no solo en `None`: el contrato "Ctrl+C igual muestra las estadísticas" depende de que la UI convierta la excepción, y eso quedó documentado para el paso 6.
- Otra vez el prompt C se corrió en la misma sesión que escribió el código, no en una sesión nueva como pide la guía.

---

### 2026-12-01 - Interfaz y CLI (TDD + revisión)

**Context:** Armar la interfaz de consola y el CLI: flags de argparse, colores, salida limpia con `exit` o Ctrl+C, el resumen final y cero tracebacks visibles para el usuario. Era el paso que tenía que cumplir el contrato del paso 5: la UI convierte Ctrl+C y Ctrl+D en `None`.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Prompt A (RED):** "Vamos a trabajar con TDD. Fase RED: escribí solo los tests, todavía no escribas código de producción." Interfaz: en ui.py, `ConsoleUI(QuizObserver)` con `__init__(use_color: bool | None = None)`, `prompt_answer(card) -> str | None` y `render_summary(stats, detailed) -> str`; en main.py, `build_parser()` y `main(argv) -> int`. Crear tests/test_ui.py y tests/test_main.py con: `prompt_answer` con `monkeypatch` sobre `builtins.input` (texto, `exit`/`EXIT`, `KeyboardInterrupt`, `EOFError`); colores ANSI con `use_color=True`, ninguno con `use_color=False` ni con `NO_COLOR`, y la respuesta correcta en un fallo; `render_summary` con `parametrize` sobre `detailed` (total, precisión con 1 decimal y omitidos en los dos; una línea sin detalle; correctas, incorrectas y varias líneas con detalle; `Omitidos: ninguno`; `0.0%` sin preguntas); `main` con archivo inexistente (1, stderr, sin `Traceback`), modo inválido (2), partida completa con resumen compacto sin `--stats`, tabla con `--stats`, `-f` obligatorio y `--help` que explica `--stats`.
- **Prompt B (GREEN + REFACTOR):** implementar ui.py y main.py con el código mínimo, sin modificar tests/. Restricciones: colores ANSI sin dependencias, desactivados sin TTY o con `NO_COLOR`; argparse con `-f/--file` obligatorio, `-m/--mode` con `choices=QuizModeFactory.available_modes()` y `default` sequential, y `--stats` con `action='store_true'`; el resumen siempre se muestra y `--stats` solo cambia `detailed`; `main()` captura `FlashcardLoadError`, imprime `Error: <mensaje>` en stderr y devuelve 1, sin capturar excepciones genéricas; `exit` y Ctrl+C igual muestran las estadísticas; el archivo termina con `sys.exit(main())`.
- **Pruebas a mano (parte 1 de la revisión):** las 8 de la guía, una por una, más `NO_COLOR` en una terminal simulada.
- **Prompt C (REVIEW):** revisar ui.py y main.py con el checklist, secciones 3 (tracebacks ocultos y mensajes sin información sensible), 5 y 6 (dependencias adecuadas y necesarias), con foco en cualquier camino que termine en traceback, dependencias agregadas sin necesidad y lógica de negocio filtrada a la UI.
- **Prompt D (FIX):** "Aplicá solo los hallazgos #1, #2, #3, #6 y #7. Para el #1 te autorizo a modificar solo la firma del fixture stdout_is_tty en tests/test_ui.py, para que dependa de capsys; no cambies ningún assert. Rechazo el #4 y el #5 porque el quiz es interactivo y corre en terminales UTF-8 (sección 3: no hay datos sensibles que se filtren; es un caso que no ocurre en el uso previsto). Rechazo el #8 porque el comportamiento actual coincide con la decisión de diseño ('si existe NO_COLOR'). Rechazo el #9 porque mostrar cada front fallado es la decisión de diseño de 'términos omitidos'. Rechazo el #10 porque traducir argparse y json agrega complejidad por un detalle de idioma ('Problemas frecuentes del código generado por IA', punto 1, sobrecomplicación). Rechazo el #11 porque es una sola resta y no duplica ningún cálculo (sección 8). El #12 queda para la revisión global del paso 8. Por cada hallazgo que sea un bug o un caso límite, primero agregá un test que lo reproduzca y mostrame que falla, y después corregilo. No modifiques los tests existentes, salvo el fixture del #1. Al final corré python -m pytest, flake8 ui.py main.py y mypy ui.py main.py, y mostrame la salida." Después, como el arreglo autorizado del #1 no funcionaba, autoricé cambiar también el cuerpo del fixture.

**AI Response:**

- **RED:** escribió tests/test_ui.py (19 casos) y tests/test_main.py (10). Agregó por su cuenta: `build_parser` con sus valores por defecto, el caso sin TTY, un caso de control para `NO_COLOR` (con TTY y sin la variable, hay colores) y la salida a mitad del quiz desde `main` con `exit`, Ctrl+C y Ctrl+D (el test que quedó pendiente en el paso 5). Para que el test de `NO_COLOR` no pasara solo porque `capsys` nunca es una TTY, escribió un fixture `stdout_is_tty`. Los dos archivos fallaron con un error de colección cada uno (`No module named 'ui'` e `ImportError` de `build_parser`); los 99 tests anteriores siguieron en verde.
- **GREEN:** ui.py con verde `\033[32m` y rojo `\033[31m`, detección con `sys.stdout.isatty()` y `NO_COLOR`, `prompt_answer` que convierte `exit`, Ctrl+C y Ctrl+D en `None`, y `render_summary` con una línea compacta o una tabla con bordes que se ajusta al contenido. main.py con argparse, la captura de `FlashcardLoadError` y el resumen siempre al final. Pasaron 127 de 128 tests.
  - El que falló, `test_auto_detection_uses_color_on_a_tty`, era un error del propio test: el fixture simulaba la TTY sobre un objeto que el test no usaba. La IA lo confirmó con un test aparte y me preguntó si podía arreglar el fixture, porque el prompt B prohibía tocar tests/. Le dije que no, para resolverlo en la revisión.
- **REFACTOR:** no aplicó cambios. Señaló "1 preguntas", calcular `total - correct` en la UI y que `" exit "` con espacios también sale.
- **Pruebas a mano:** la IA no tiene una terminal interactiva, así que pasó las respuestas por stdin, escribió un script que contesta según la pregunta (para el modo random) y usó una pseudoterminal para mandar Ctrl+C y Ctrl+D de verdad y para ver los colores.
  1. Adaptive con python_basics.json: sin `--stats` aparecen total, % y omitidos; la ronda 3 pregunta primero `except` (2 fallos) y después `len` (1 fallo).
  2. Random con `--stats`: tabla completa con 10 preguntas, 8 correctas, 2 incorrectas, 80.0% y `Omitidos: DNS, TLS`.
  3. `--help`: se entiende que `--stats` cambia el resumen compacto por la tabla.
  4. Archivo inexistente: `Error: No se encontró el archivo: no_existe.json` en stderr, código 1.
  5. JSON roto: `Error: JSON mal formado en /tmp/roto.json: línea 2, columna 1: Expecting value`, código 1.
  6. `-m inventado`: error de argparse con los modos válidos, código 2. Probando `-m " Adaptive "` apareció un problema: argparse compara con `choices` antes de normalizar, así que la normalización de la factory nunca se usaba desde el CLI.
  7. `| cat`: 0 códigos ANSI; con una terminal simulada, verde y rojo.
  8. Ctrl+C a mitad del quiz: resumen de lo respondido, código 0, sin traceback. Lo mismo con Ctrl+D.
  - `NO_COLOR`: en una terminal simulada, con `NO_COLOR=1` no hay colores y sin la variable sí. Con `NO_COLOR` vacía también se apagan, y el estándar de no-color.org dice que la variable tiene que estar "presente y no vacía".
  - En las 8 pruebas no apareció ningún traceback.
- **REVIEW (prompt C):** la IA probó otros caminos y encontró tres tracebacks: Ctrl+C mientras se carga un mazo grande (`KeyboardInterrupt`), la salida cortada con `| head` (`BrokenPipeError`) y una consola sin UTF-8 (`UnicodeEncodeError`). Sin dependencias nuevas (solo `argparse`, `os` y `sys`), sin lógica de negocio en la UI (`check_answer` está en el motor) y sin información sensible en los mensajes. 12 hallazgos y veredicto "necesita cambios":
  - #1 (media): el fixture `stdout_is_tty` no funciona, y el test de `NO_COLOR` pasaba sin probar nada.
  - #2 (media, secciones 3 y 5): Ctrl+C fuera de la pregunta muestra un traceback.
  - #3 (media, sección 6): `-m Adaptive` da error.
  - #4 y #5 (bajas, sección 3): `BrokenPipeError` y `UnicodeEncodeError`.
  - #6 (baja): "1 preguntas". #7 (baja): `--help` no explica los modos ni cómo salir.
  - #8 (baja): `NO_COLOR` vacía. #9 (baja): omitidos muy largos con python_basics.json. #10 (baja): mensajes de argparse y `json` en inglés. #11 (baja): `total - correct` en la UI. #12 (baja): dependencias que no se usan en requirements.txt.
- **FIX (prompt D):**
  - #1: la firma con `capsys` no alcanzó. La IA comprobó que pytest reemplaza `sys.stdout` recién cuando empieza el cuerpo del test, después de todos los fixtures, así que revirtió el cambio y me pidió autorización para cambiar el cuerpo. Con mi OK, el fixture reemplaza `ui.sys` por un objeto falso cuyo `stdout.isatty()` es `True`. Sin tocar ningún assert, pasan los 20 tests de la UI, y al quitar a propósito la condición de `NO_COLOR` de ui.py, el test de `NO_COLOR` falla: ahora prueba algo.
  - #2: dos tests (Ctrl+C durante la carga y entre preguntas). En la primera corrida el `KeyboardInterrupt` se escapó y detuvo toda la sesión de pytest, así que la IA agregó un helper que lo convierte en un fallo normal. Arreglo: `main` llama a `_run(args)` dentro de `try/except KeyboardInterrupt`, imprime `Cancelado.` en stderr y devuelve 130. Verificado a mano con un mazo de 400.000 tarjetas: código 130 y sin traceback.
  - #3: tests con `Adaptive`, `" RANDOM "` y una partida con `-m Sequential`, que fallaban con `SystemExit: 2`. Arreglo: `type=_normalize_mode` en `-m`; argparse aplica `type` antes de `choices`.
  - #6: el test fallaba con `'1 pregunta ' in 'Resumen: 1 preguntas · ...'`. Arreglo: singular si el total es 1.
  - #7: el test fallaba porque `--help` no describía los modos. Arreglo: un `epilog` con una línea por modo y el aviso de `exit`, Ctrl+C y Ctrl+D, con `RawDescriptionHelpFormatter` para mantener los saltos de línea.

**Changes Made:**

- Apliqué los hallazgos #1, #2, #3, #6 y #7. Cada uno de los #2, #3, #6 y #7 tiene un test que falló antes de la corrección.
- Autoricé modificar el fixture `stdout_is_tty` (primero la firma y, como no alcanzó, el cuerpo), sin cambiar ningún assert.
- Rechacé el #4, #5, #8, #9, #10 y #11. Dejé el #12 para el paso 8.

**Reasoning:**

- **`--stats`:** la consigna pide que al final del quiz siempre se muestren el total, el % de precisión y los términos omitidos, y además pide un flag `--stats` sin decir qué hace. Si la tabla saliera solo con `--stats`, el comando de la "Definición de hecho" no mostraría las estadísticas exigidas; si saliera siempre igual, el flag no haría nada. Por eso el resumen compacto con los tres datos sale siempre, y `--stats` lo cambia por la tabla detallada, que agrega correctas e incorrectas. Así se cumple el requisito sin depender del flag, el flag tiene una función real, se sigue la convención de los CLI (salida breve por defecto y un flag para el detalle, como `-v`) y las dos vistas salen del mismo `SessionStats`, sin lógica duplicada.
- #1, sección 7 (testeabilidad): un test que pasa sin probar nada es peor que no tenerlo, porque da una confianza falsa.
- #2, secciones 3 y 5 (tracebacks ocultos): el objetivo del paso es cero tracebacks visibles. Capturar `KeyboardInterrupt` en `main` no contradice la regla de no capturar excepciones genéricas, porque es una excepción concreta, y el código 130 es el convencional para Ctrl+C.
- #3, sección 6 (interfaces coherentes): la factory y el CLI tienen que aplicar la misma regla al nombre del modo.
- #6 y #7, sección 2 (legibilidad y documentación): detalles baratos que mejoran lo que ve el usuario.
- Rechazo del #4 y el #5, sección 3: el quiz es interactivo y corre en terminales UTF-8; no hay datos sensibles que se filtren y es un caso que no ocurre en el uso previsto.
- Rechazo del #8: el comportamiento actual coincide con la decisión de diseño ("si existe NO_COLOR").
- Rechazo del #9: mostrar cada `front` fallado es la decisión de diseño de "términos omitidos".
- Rechazo del #10, "Problemas frecuentes del código generado por IA", punto 1 (sobrecomplicación): traducir argparse y json agrega complejidad por un detalle de idioma.
- Rechazo del #11, sección 8: es una sola resta y no duplica ningún cálculo.

**Outcome:** 135 de 135 tests en verde (`python -m pytest`), 20 en tests/test_ui.py y 16 en tests/test_main.py. `flake8 ui.py main.py` sin advertencias y `mypy ui.py main.py`: "Success: no issues found in 2 source files". Todo corrido con el Python del venv.

Partida real con el código final (`python main.py -m adaptive -f data/python_basics.json`, con las respuestas pasadas por stdin, así que no se ven las respuestas tipeadas ni los colores):

```text
Which keyword defines a function?
Tu respuesta ('exit' para salir): ¡Correcto!

Which built-in function returns the length of a list?
Tu respuesta ('exit' para salir): Incorrecto. La respuesta era: len

Which keyword starts a loop over the items of a sequence?
Tu respuesta ('exit' para salir): ¡Correcto!

What is the boolean type called?
Tu respuesta ('exit' para salir): ¡Correcto!

Which keyword handles an exception raised in a try block?
Tu respuesta ('exit' para salir): Incorrecto. La respuesta era: except

Which built-in function converts the string "42" to an integer?
Tu respuesta ('exit' para salir): ¡Correcto!

Which mutable built-in type stores key-value pairs?
Tu respuesta ('exit' para salir): ¡Correcto!

Which keyword imports a module?
Tu respuesta ('exit' para salir): ¡Correcto!

Which built-in function returns the length of a list?
Tu respuesta ('exit' para salir): ¡Correcto!

Which keyword handles an exception raised in a try block?
Tu respuesta ('exit' para salir): Incorrecto. La respuesta era: except

Which keyword handles an exception raised in a try block?
Tu respuesta ('exit' para salir): ¡Correcto!

Which built-in function returns the length of a list?
Tu respuesta ('exit' para salir): ¡Correcto!

Resumen: 12 preguntas · 75.0% de precisión · Omitidos: Which built-in function returns the length of a list?, Which keyword handles an exception raised in a try block?
```

Con `--stats` (`python main.py -m random -f data/glossary.json --stats`, prueba 2), el final es la tabla:

```text
┌────────────────────┬───────┐
│ Total de preguntas │ 10    │
│ Correctas          │ 8     │
│ Incorrectas        │ 2     │
│ Precisión          │ 80.0% │
├────────────────────┴───────┤
│ Omitidos: DNS, TLS         │
└────────────────────────────┘
```

**Lessons Learned:**

- Las pruebas a mano encontraron lo que los tests no: `-m Adaptive` rechazado por argparse, "1 preguntas" y la línea larga de omitidos. Y buscar a propósito caminos raros (Ctrl+C durante la carga, `| head`, una consola sin UTF-8) encontró tres tracebacks que ninguna de las 8 pruebas de la guía mostraba.
- Un test puede pasar sin probar nada. El de `NO_COLOR` pasaba porque `capsys` nunca es una TTY; recién con un caso de control y una mutación a propósito (quitar la condición del código) se vio que no probaba la variable.
- El orden de los fixtures importa: pytest reemplaza `sys.stdout` para `capsys` recién al empezar el cuerpo del test. La primera hipótesis de la IA sobre cómo arreglarlo era incorrecta, pero lo comprobó con un test aparte antes de seguir, en lugar de dar el arreglo por bueno.
- Un `KeyboardInterrupt` que se escapa en un test no falla solo ese test: detiene toda la sesión de pytest. Hay que convertirlo en un `pytest.fail`.
- "No captura `KeyboardInterrupt`" (el motor) y "cero tracebacks" (la app) no se contradicen: el motor lo deja pasar y lo maneja la capa de más arriba, cada uno en su nivel.
- Para probar una CLI interactiva sin teclado hacen falta herramientas: stdin para respuestas fijas, un script que lee la pregunta y contesta (modo random) y una pseudoterminal para Ctrl+C y los colores.
- La regla "no modificar tests/" tiene excepciones legítimas cuando el error está en el test. Lo correcto fue que la IA preguntara antes de tocarlo y que el permiso fuera explícito y acotado (sin cambiar asserts).
- Otra vez el prompt C se corrió en la misma sesión que escribió el código.

---

### 2026-12-02 - Integración, cobertura y test de mutación

**Context:** Paso 7: agregar el test de integración obligatorio, llevar la cobertura a más de 80% (meta de más de 90%) y comprobar con un test de mutación que los tests detectan errores reales, no que solo suben el porcentaje.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Prompt A (RED/verificación):** crear tests/test_integration.py con `test_full_session` (mazo de 3 cartas en `tmp_path`, `load_flashcards`, `QuizModeFactory.create('sequential', ...)` y `QuizEngine` con un `answer_provider` falso que acierta 2 y falla 1; verificar `total == 3`, `correct == 2`, `accuracy == pytest.approx(66.67, abs=0.01)` y que `missed_terms` sea exactamente el término fallado), `test_full_session_adaptive` (el término fallado vuelve y después se acierta; verificar el total de preguntas y que figure en `missed_terms`) y `test_session_exit_midway` (el usuario sale después de la primera respuesta). Módulos reales, sin mocks, salvo el `answer_provider`. "Si alguno falla, no corrijas el código de producción todavía: mostrame el error y tu diagnóstico."
- **Prompt B (cobertura):** "Corré python -m pytest --cov=. --cov-report=term-missing --cov-report=html y mostrame la tabla. Por cada línea sin cubrir, decime si: (a) falta un test de un caso límite real, que tenés que agregar; (b) es código muerto, que hay que proponer borrar; o (c) es código que no se puede testear de forma razonable, que hay que justificar. Agregá solo los tests del caso (a). No agregues tests sin asserts significativos solo para subir el porcentaje." Después: correrlo también con `--cov-branch` y clasificar lo que aparezca, y aplicar la exclusión en `.coveragerc`.
- **Prompt C (mutación):** romper el código a propósito, verificar que algún test falle y revertir: (1) sacar el `.lower()` de `check_answer`; (2) que `AdaptiveMode` no reencole las falladas (¿falla `test_adaptive_mode_behavior`?); (3) que `SessionStats.accuracy` devuelva siempre 100 (¿falla `test_full_session`?); (4) que `load_flashcards` no valide `back` (¿falla `test_load_missing_required_field`?). "Si un test no falla, es un test débil: reescribilo."
- **Prompt D:** parametrizar `test_load_missing_required_field` para `front` y `back`.

**AI Response:**

- **Integración (prompt A):** escribió los 3 tests con un mazo de JSON real (API, CPU, RAM) y un `answer_provider` con respuestas fijas que además anota qué cartas se preguntaron y hace fallar el test si el motor pregunta de más. Los 3 pasaron al primer intento: el código de producción ya existía, así que no hubo fase roja ni nada que diagnosticar.
  - `test_full_session_adaptive` espera **5 preguntas, no 4**: `AdaptiveMode` saca una carta de pendientes después de 2 aciertos posteriores al fallo (`HITS_TO_CLEAR = 2`) y por defecto hace 3 rondas, así que CPU vuelve en las rondas 2 y 3. El test verifica el orden `API, CPU, RAM, CPU, CPU`, `total == 5`, `correct == 4` y que CPU siga en `missed_terms` aunque después se acertó.
  - `test_session_exit_midway`: la carta en la que el usuario sale se muestra pero no se cuenta (`total == 1`, `missed_terms == []`).
- **Cobertura (prompt B):** 138 tests, 99%. Una sola línea sin cubrir, [main.py:111](../main.py) (`sys.exit(main())` dentro de `if __name__ == "__main__":`), clasificada como **(c)**: los tests ya llaman a `main()` y revisan su código de salida; cubrirla exigiría correr el script con `runpy` o un subproceso, un test frágil que solo confirma que Python ejecuta `sys.exit`. No agregó tests. Con `--cov-branch` (62 ramas) apareció solo la rama parcial del mismo `if`, siempre `False` porque los tests importan `main.py`.
  - **Error de la IA en la exclusión:** propuso `exclude_lines` volviendo a poner `pragma: no cover`. Al aplicarlo apareció sin cubrir [quiz_engine.py:23](../quiz_engine.py), el `if TYPE_CHECKING:`, porque `exclude_lines` reemplaza toda la lista por defecto de coverage 7.16, que también excluye ese patrón. Lo detectó en la corrida siguiente y lo corrigió con `exclude_also`, que suma a los valores por defecto.
- **Mutación (prompt C):** escribió un script que aplica cada mutación, corre la suite y restaura el archivo en un `finally`; al final comparó sumas MD5 de los tres archivos tocados contra las del principio. Las 4 mutaciones fueron detectadas:

  | # | Mutación | Test nombrado | Tests que fallan |
  | --- | --- | --- | --- |
  | 1 | `check_answer` sin `.lower()` | (cualquiera) | 13 |
  | 2 | `AdaptiveMode` sin rondas de repaso | `test_adaptive_mode_behavior` falla | 8 |
  | 3 | `accuracy` siempre `100.0` | `test_full_session` falla | 9 |
  | 4 | sin validar `back` | `test_load_missing_required_field` falla | 5 |

  - La mutación 4 la probó de dos formas. La literal (sacar `"back"` de `REQUIRED_FIELDS`) hace fallar el test por un `KeyError` al construir la carta, no porque detecte la validación faltante. Por eso agregó un mutante "silencioso" que además construye la carta con `raw.get("back", "")`: el mazo se carga sin error y el test falla con `DID NOT RAISE`, que es lo que confirma que el test detecta la falta de validación.
  - Señaló una debilidad fuera de las 4 mutaciones: `test_load_missing_required_field` solo probaba que faltara `back`, así que dejar de validar `front` no lo hacía fallar.
- **Prompt D:** parametrizó el test con `missing` en `["front", "back"]`: parte de una carta válida, le borra un solo campo y exige `FlashcardLoadError` con `match=f'le falta "{missing}"'`, así que también revisa que el mensaje nombre el campo. Lo verificó con un mutante silencioso por campo: cada uno hace fallar solo su propio caso.

**Changes Made:**

- Nuevo tests/test_integration.py con los 3 tests de integración.
- `.coveragerc`: `exclude_also = if __name__ == .__main__.:` en `[report]`, con un comentario que explica por qué `exclude_also` y no `exclude_lines`.
- `test_load_missing_required_field` parametrizado para `front` y `back`, con verificación del mensaje.
- Ningún cambio en el código de producción.

**Reasoning:**

- No acepté tests solo para cubrir la línea 111: un test que solo confirma que Python ejecuta `sys.exit` sube el porcentaje sin proteger nada. Excluirla de forma explícita en `.coveragerc` deja documentado por qué no se cubre.
- `exclude_also` en lugar de `exclude_lines`: reemplazar la lista por defecto escondía otras exclusiones legítimas (`if TYPE_CHECKING:`); sumar a ella cambia solo lo que se pidió.
- El 100% de cobertura no demuestra que los tests detecten errores; la mutación sí. Por eso la cobertura se tomó como un piso y la mutación como la verificación real.
- En la mutación 4 no alcanzaba con que el test fallara: había que ver *por qué* fallaba. Un fallo por `KeyError` habría pasado igual con un test que no verificara la validación.

**Outcome:** 139 de 139 tests en verde. Cobertura de 100% en líneas (293) y en ramas (60), con `python -m pytest --cov=. --cov-branch`. Las 4 mutaciones pedidas, y las de no validar `front` o `back` por separado, hacen fallar al menos un test. Los archivos de producción quedaron idénticos al original (verificado con MD5 y `cmp`). Todo corrido con `.venv/bin/python`, porque `python` no está en el PATH.

**Lessons Learned:**

- Un test de integración escrito después del código no pasa por la fase roja: verde al primer intento no prueba que el test sirva. El test de mutación cubrió ese hueco.
- Hay que leer la especificación del modo antes de escribir el número esperado: "se vuelve a preguntar y se acierta" daba para esperar 4 preguntas, pero con `HITS_TO_CLEAR = 2` y 3 rondas son 5.
- La cobertura de líneas y la de ramas dieron lo mismo acá, pero conviene correr las dos: la de ramas encuentra `if` que nunca se saltean.
- Cambiar una configuración por defecto puede tener efectos que no se ven en el diff: `exclude_lines` borró una exclusión que ni sabíamos que existía. Volver a correr la cobertura después del cambio lo mostró enseguida.
- En un test de mutación importa el motivo del fallo, no solo que falle. Un mutante "silencioso" que no rompe nada más es la prueba honesta.
- Un test que verifica solo el tipo de excepción es débil; agregar `match=` sobre el mensaje lo ata al caso que dice probar.

---

### 2026-12-02 - Revisión global y calidad (paso 8)

**Context:** Paso 8: revisar cómo encajan los módulos entre sí, algo que no se ve revisando módulo por módulo, y dejar en cero las herramientas automáticas (Definición de hecho #3). También comprobar si agregar un modo `SpacedRepetitionMode` exige tocar algo más que un archivo nuevo y una llamada a `register`.

**AI Tool Used:** Claude Code

**Prompt/Request:**

- **Herramientas (8.1):** correr `flake8 .`, `mypy .`, `bandit -r . -x ./.venv,./tests`, `black --check . && isort --check-only .` y `python -m pytest --cov=. --cov-report=term-missing`. Después: "aplicá los tres arreglos propuestos".
- **Prompt C global (8.2):** "Revisión global. Revisá el proyecto completo (main.py, data_loader.py, utils/file_handler.py, quiz_engine.py, stats.py, ui.py y models.py) usando checklist_revision_codigo.md, sección por sección (de la 1 a la 8), más las Señales de alerta y las Preguntas para hacerte durante la revisión. Foco especial en […] sección 6 (integración, coherencia de interfaces y dependencias) y sección 8 (modularidad, acoplamiento, cohesión y extensibilidad). Comprobá también si agregar un modo SpacedRepetitionMode exigiría tocar algo más que un archivo nuevo y una llamada a register. […] No modifiques nada. Respondé con: la tabla de hallazgos (#, sección, archivo:línea, severidad, arreglo propuesto), los ítems que no aplican con su motivo, y el veredicto." Pegué el prompt sin reemplazar el marcador `<pegá la salida de flake8, mypy y bandit>`; la IA lo notó y usó la salida de la corrida anterior.
- **Prompt D global (8.3):** "Aplicá todos los hallazgos. Si algún arreglo cambia el comportamiento, primero agregá un test. Al final volvé a correr todas las herramientas de 8.1 y mostrame la salida completa."

**AI Response:**

- **Herramientas (8.1):** flake8, mypy y pytest (139 tests, 100%) en cero; fallaron tres. La IA no cambió nada y propuso un arreglo para cada una:
  - bandit B311 en el `shuffle` de `RandomMode`: falso positivo, porque el orden de las tarjetas no es un tema de seguridad y los tests necesitan un generador con semilla. Propuso `# nosec B311` con un comentario en esa línea, en vez de desactivar B311 para todo el proyecto.
  - black: 3 archivos con diferencias solo de formato.
  - isort: 4 scripts del curso en `.claude/commands/`, sin extensión, que isort detecta como Python por el shebang. Propuso `[isort]` en `setup.cfg` con `profile = black` (para que isort y black no se contradigan) y `extend_skip = .claude`.
  - Con mi OK aplicó los tres y todas las herramientas quedaron en cero.
- **Prompt C global:** leyó los 7 módulos y el checklist, y en vez de suponer, comprobó tres hipótesis con archivos temporales fuera del proyecto:
  - Un mazo con `\x1b]0;TITULO FALSO\x07\x1b[2J` en una carta se cargaba sin error y las secuencias llegaban tal cual a la terminal.
  - Una carta cuya respuesta es `exit` no se podía contestar: el quiz terminaba con 0 preguntas.
  - Un `SpacedRepetitionMode` en un archivo nuevo con `register`: sin importarlo desde `main.py`, `-m spaced` da `invalid choice`; importado, aparece en `choices` pero no en la lista de modos de `--help`.
  - **Respuesta sobre `SpacedRepetitionMode`:** no alcanza con un archivo y `register`. Hacen falta además un import en `main.py` y editar el `EPILOG`. El motor, las estadísticas, la UI y el loader no se tocan, así que Strategy cumple. Un algoritmo como SM-2 necesitaría además una nota de calidad (no solo `correct: bool`), guardar el progreso entre sesiones y un aviso de fin de sesión para el modo; no lo propuso como hallazgo porque no está pedido.
  - **Veredicto:** "aprobado con cambios menores". 7 hallazgos:

    | # | Sección | Archivo | Severidad | Hallazgo |
    | --- | --- | --- | --- | --- |
    | 1 | 8 y 6 | `main.py` | Media | `EPILOG` repite a mano los modos y el "hasta 3 rondas"; un modo nuevo obliga a editar `main.py`. |
    | 2 | 6 | `requirements.txt` | Media | 7 dependencias sin usar (sphinx, sphinx-rtd-theme, pre-commit, safety, requests, click, pydantic). Era el #12 del paso 6. |
    | 3 | 3 | `data_loader.py` | Media | Las cartas aceptan caracteres de control: un mazo compartido puede borrar la pantalla o cambiar el título de la terminal. |
    | 4 | 8 | `quiz_engine.py`, `stats.py` | Baja | Ciclo de imports resuelto con un import dentro de `__init__` y `TYPE_CHECKING`, porque `QuizObserver` vive en `quiz_engine.py`. |
    | 5 | 6 y 2 | `main.py`, `quiz_engine.py` | Baja | `main._normalize_mode` copia la regla privada `QuizModeFactory._normalize`. |
    | 6 | 1 | `ui.py` | Baja | Una carta cuya respuesta es "exit" no se puede contestar. |
    | 7 | 2 | `quiz_engine.py` | Baja | Dos mensajes de error en inglés; el resto está en español. |

  - Ítems que no aplican, con su motivo: SQL e inyección SQL (no hay base de datos), ReDoS (no hay regex en producción), datos sensibles y credenciales (no hay), archivos temporales (el programa no crea archivos), deserialización insegura (se usa `json`), path traversal (la ruta la escribe el mismo usuario local en `-f`), red, concurrencia, compatibilidad hacia atrás y opciones de configuración (no hay un requisito que las pida).
- **Prompt D global:**
  - **Fase roja:** escribió 16 tests antes de tocar el código. Fallaron 15 por el motivo esperado; el 16.º (que `\n` y `\t` se sigan aceptando) ya pasaba y quedó para comprobar que el #3 no rechace de más.
  - **#1:** atributo `description` en cada modo, `QuizModeFactory.descriptions()`, `AdaptiveMode.DEFAULT_MAX_ROUNDS` y `--help` armado recorriendo el registro con `textwrap`.
  - **#2:** `requirements.txt` con solo las 7 herramientas que se usan y un comentario que aclara que el programa solo necesita la biblioteca estándar.
  - **#3:** `_validate_card` rechaza los caracteres de categoría Unicode `Cc` salvo `\n` y `\t`, después del `strip()`, con un `FlashcardLoadError` que nombra el índice y el campo.
  - **#4:** nuevo `observers.py` con `QuizObserver`. `quiz_engine.py` lo reexporta (sigue funcionando `from quiz_engine import QuizObserver`) e importa `SessionStats` al principio del archivo.
  - **#5:** `QuizModeFactory.normalize_name` pública, usada en `type=` de `-m`.
  - **#6:** eligió la opción que había recomendado: documentar la limitación en el docstring de `prompt_answer` y en `architecture.md`. La otra opción metía en la UI la regla de comparación de respuestas, que vive en el motor.
  - **#7:** "Un quiz necesita al menos una tarjeta." y "… no es una subclase de QuizMode.".
  - Actualizó `docs/architecture.md`: tabla de módulos, diagrama de dependencias, firmas nuevas y una nota en el punto abierto 3.
  - Repitió las pruebas manuales: el mazo con secuencias de escape ahora da `Error: …: en la carta en el índice 0, "front" tiene caracteres de control no permitidos` (código 1), y el modo de prueba `spaced` aparece en la lista de `--help` sin editar `main.py` más allá del import.
  - **Corrigió lo que había dicho en la revisión sobre el #4:** había afirmado que desaparecía el `TYPE_CHECKING`, pero queda uno en `observers.py`, porque `on_finish` necesita el tipo `SessionStats` y `SessionStats` hereda de `QuizObserver`. Lo que sí desapareció es el ciclo al ejecutar: ese import solo se usa para los tipos y nunca corre.

**Changes Made:**

- Apliqué los tres arreglos de herramientas de 8.1 (`# nosec B311`, `black .` y `[isort]` en `setup.cfg`).
- Apliqué los 7 hallazgos de la revisión global. Los que cambian comportamiento (#1, #3, #5 y #7) tienen tests que fallaron antes de la corrección.
- No rechacé ningún hallazgo. En el #6 acepté documentar la limitación en lugar de cambiar el código.

**Reasoning:**

- **Por qué no rechacé ninguno:** los 7 eran baratos de arreglar y ninguno contradecía una decisión de diseño. A diferencia del paso 6, ninguno era un caso que no ocurre en el uso previsto: el #3 es justamente el uso previsto, porque los mazos son archivos que se comparten (en el paso 9 armo uno propio).
- **#6, documentar y no arreglar:** que la UI tratara "exit" como respuesta cuando la carta lo es obligaría a repetir en `ui.py` la regla de `QuizEngine.check_answer` (sección 8, cohesión). La limitación es rara y se puede salir igual con Ctrl+C o Ctrl+D.
- **B311 con `# nosec` en la línea y no en la configuración:** la excepción queda justificada donde se aplica, y bandit sigue revisando B311 en el resto del proyecto.
- **isort con `profile = black`:** sin esa opción, las dos herramientas pueden contradecirse más adelante y dejar el chequeo de 8.1 imposible de cumplir.
- **#4, reexportar `QuizObserver` desde `quiz_engine.py`:** mantiene la API que usan los tests y `architecture.md` (sección 6, compatibilidad hacia atrás).

**Outcome:** todas las herramientas de 8.1 terminan en 0: flake8 sin advertencias, `mypy .` "Success: no issues found in 18 source files", bandit "No issues identified" (con el `# nosec B311` justificado), black e isort sin cambios y 155 de 155 tests en verde con 100% de cobertura. `--help` ahora se arma desde el registro de modos:

```text
modos:
  sequential  pregunta cada tarjeta una vez, en el orden del mazo
  random      pregunta cada tarjeta una vez, en orden aleatorio
  adaptive    repite las tarjetas falladas, primero las más falladas (hasta 3
              rondas)
```

**Lessons Learned:**

- Lo que más valor tuvo de la revisión global salió de mirar los módulos juntos: el #1 (agregar un modo exigía tocar `main.py`) y el #5 (la misma regla escrita en dos módulos) no se ven revisando cada archivo por separado.
- La pregunta de `SpacedRepetitionMode` sirvió como prueba concreta de extensibilidad. Contestarla con un modo de prueba de verdad, y no razonando, mostró dos cosas que había que tocar y que el patrón Factory solo no resolvía.
- Pedir que la IA verifique las hipótesis antes de reportarlas evita hallazgos especulativos. El #3 y el #6 se reprodujeron antes de entrar en la tabla.
- La IA puede equivocarse en el detalle de un arreglo que propone (el `TYPE_CHECKING` del #4). Lo importante fue que lo dijera al aplicarlo, en vez de dejar la afirmación sin corregir.
- Pegar un prompt de plantilla sin completar los marcadores es fácil. Esta vez la IA lo notó, pero hay que revisar el prompt antes de mandarlo.
- Las herramientas automáticas también se configuran: un `nosec` justificado y un `profile` compartido entre isort y black son parte de "dejar en cero", no trampas.
- La guía pedía correr el prompt C global en una sesión nueva; lo corrí en la misma que escribió el código. Una sesión sin contexto previo podría haber visto cosas distintas.

---

### 2026-12-02 - Documentación y mazo propio (paso 9)

**Context:** Paso 9: sumar un mazo propio y reescribir el `README.md` del starter (que describía el entorno del curso y no el programa) para que alguien que no vio el proceso pueda instalar, usar, probar y extender el Flashcard Quizzer.

**AI Tool Used:** Claude Code

**Prompt/Request:**

1. "Creá data/server_acronyms.json en formato objeto, con 15 acrónimos de infraestructura de servidores (por ejemplo SLA, LB, K8s, CI/CD, IaC…) que no repitan los de glossary.json. Validá que cargue con load_flashcards."
2. "Reescribí README.md con: descripción; requisitos (Python 3.10+); instalación con venv y pip install -r requirements.txt; ejemplos de uso de cada modo y flag; una sección 'Estadísticas' que muestre la salida por defecto y la salida con --stats, con una breve justificación; los formatos JSON aceptados, con un ejemplo; cómo correr los tests y la cobertura; cómo correr flake8, mypy y bandit; un diagrama ASCII de la arquitectura que muestre dónde están Strategy, Factory y Observer; y una sección 'Cómo agregar un modo nuevo' con QuizModeFactory.register. Basate en el código real del repo: no inventes flags, comandos ni archivos que no existan."

**AI Response:**

- **Mazo:** `data/server_acronyms.json` en formato `{"cards": [...]}` con 15 tarjetas: SLA, LB, K8s, CI/CD, IaC, VM, HA, RAID, NAS, SAN, DHCP, NTP, NAT, RTO e IOPS. Lo cargó con `load_flashcards` (15 tarjetas), comprobó que no hay `front` repetidos y que ninguno coincide con `glossary.json`.
- **README:** lo escribió en español, como los mensajes del programa, a partir del código y no de la guía:
  - Opciones sacadas del `argparse` de `main.py` (`-f/--file`, `-m/--mode`, `--stats`, `-h`), los códigos de salida (0, 1, 2 y 130), cómo salir (`exit`, Ctrl+C, Ctrl+D), cuándo se apagan los colores (`NO_COLOR` o salida que no es una terminal) y las reglas del modo adaptive.
  - Sección "Estadísticas" con las dos salidas copiadas de una corrida real y la justificación: una línea por defecto para no tapar la sesión, y la tabla con `--stats` para quien quiere el detalle de correctas e incorrectas.
  - Formatos JSON con las reglas de validación reales (campos obligatorios, `strip`, caracteres de control) y una tabla de los mazos incluidos.
  - Tests y cobertura, flake8, mypy, bandit, black e isort con los mismos comandos del paso 8.
  - Diagrama ASCII con los recuadros FACTORY, STRATEGY y OBSERVER, el árbol del repositorio y un enlace a `docs/architecture.md`.
  - "Cómo agregar un modo nuevo" con un ejemplo `reverse_mode.py` (`ReverseMode` + `QuizModeFactory.register("reverse", ReverseMode)`).
- **Verificación:** corrió cada comando del README en una copia limpia del repositorio, con un venv nuevo y `pip install -r requirements.txt` (Python 3.10.12): todos los ejemplos de uso, `--help`, los casos de error con su código de salida, los colores con y sin terminal, 155 tests con 100% de cobertura (también con `--cov-branch`), `htmlcov/index.html` y las cinco herramientas en cero.
- **La verificación encontró dos errores en la receta del modo nuevo**, que la IA corrigió en el README:
  - El `import reverse_mode` en el lugar que había indicado no pasaba `isort --check-only`. Ahora la receta dice que hay que correr `python -m isort .`.
  - Fallaba `test_factory_available_modes_lists_the_three_built_ins`: como los tests importan `main.py`, el modo nuevo queda registrado. Agregó un paso 3: sumar el modo a `BUILT_IN_MODES`, en orden alfabético.
  - Con la receta corregida, `-m reverse` funciona, aparece en `--help` y todas las herramientas quedan en cero (la cobertura baja a 99% solo porque el ejemplo no tiene tests propios; el README dice cómo probarlo).
- **Diferencias con la guía:** la tabla de ejemplo de `paso_a_paso.md` dice "Términos omitidos" y tiene otras columnas; el README usa la salida real ("Omitidos: …").
- **Lo que sacó del README del starter:** las instrucciones del entorno del curso (`/voc/work`), la sección de entrega y el enlace a `../../LICENSE.txt`, que no existe en el repositorio.

**Changes Made:**

- Acepté el mazo tal como lo propuso.
- Acepté el README con las dos correcciones de la receta que salieron de la verificación.
- Los cambios de prueba (`reverse_mode.py`, el import y `BUILT_IN_MODES`) quedaron solo en la copia temporal; el repositorio no tiene el modo `reverse`.

**Reasoning:**

- **Verificar en una copia limpia y no en mi entorno:** así se prueba lo que va a hacer alguien que clona el repositorio, sin paquetes ni archivos que yo tenga instalados de antes.
- **Salidas reales en vez de las de la guía:** el pedido era no inventar; copiar la tabla de la guía habría documentado un texto que el programa no imprime.
- **Probar la receta aplicándola de verdad:** leerla parecía correcto, y aun así tenía dos pasos faltantes. Es lo mismo que pasó con `SpacedRepetitionMode` en el paso 8.
- **Sacar el enlace de licencia:** en GitHub iba a quedar roto, y no tengo una licencia para el proyecto.

**Outcome:** `data/server_acronyms.json` carga con 15 tarjetas y `python main.py -f data/server_acronyms.json` funciona en los tres modos. El README describe solo opciones, comandos y archivos que existen, y cada comando que muestra se corrió en una copia limpia con el resultado documentado. Las herramientas del paso 8 siguen en cero y los 155 tests en verde con 100% de cobertura.

**Lessons Learned:**

- La documentación también se prueba: un README que "se ve bien" tenía una receta que dejaba el proyecto con un test en rojo y isort fallando.
- Pedir explícitamente "no inventes flags, comandos ni archivos" fue útil, pero no alcanza con pedirlo: hay que comprobarlo corriendo los comandos.
- Un test que fija la lista de modos (`BUILT_IN_MODES`) es una protección y a la vez un costo: obliga a tocarlo al agregar un modo. Está bien, pero hay que decirlo en la receta.
- Las guías del curso pueden tener ejemplos que no coinciden con lo que construí; la fuente de verdad es el código.

---

### 2026-12-02 - Revisión final con code_review_checklist.md

**Context:** Con la app terminada, recorrer `ai_guidance/code_review_checklist.md` completo (preguntas previas, secciones 1 a 8, señales de alerta y problemas típicos del código de IA) sobre todo el proyecto, para ver si quedaba algo que las revisiones por paso no hubieran detectado.

**AI Tool Used:** Claude Code

**Prompt/Request:**

1. "¿Podemos recorrer el archivo code_review_checklist.md e ir chequeando todos los aspectos que marca en la aplicación que acabamos de realizar?"
2. "Aplicá el punto 1 y registralo en el log."

**AI Response:**

- **Revisión:** releyó los 8 módulos de producción y, en lugar de responder solo leyendo, probó en una carpeta temporal lo que ninguna revisión anterior había probado:
  - una tarjeta con `\n` en `back`;
  - la comparación de respuestas con doble espacio, `ß` frente a `SS` y una tilde en forma NFD;
  - `| head` y `PYTHONIOENCODING=ascii`;
  - 100.000 tarjetas en modo adaptive fallando todo (carga en 0,44 s, 300.000 preguntas en 0,92 s, y termina);
  - `-f ""` y `-f /dev/null`;
  - un grep de `eval`, `pickle`, `subprocess`, credenciales y `print`/`input` en el motor.
- **Resultado:** casi todo el checklist en ✅, sin señales de alerta. Encontró:
  - **Nuevo (bajo):** el loader acepta `\n` dentro de `back` (la regla de caracteres de control del paso 8 lo permite), pero la respuesta se lee con `input()`, que lee una sola línea. Esa tarjeta nunca se puede acertar: lo confirmó con una partida, que la cuenta siempre como fallada.
  - **Detalles de comparación:** `Load  Balancer` con doble espacio y una tilde en NFD no coinciden con la respuesta. No es un bug: la regla acordada solo ignora mayúsculas y los espacios de los extremos.
  - **Ya conocidos:** `UnicodeEncodeError` con una consola `ascii` y el código 120 con `| head` (sin traceback), que son los #4 y #5 rechazados en el paso 6; `max_rounds` no configurable desde el CLI, que la consigna no pide.
  - Propuso dos arreglos para el `\n`: rechazarlo en `back` desde el loader (recomendado, cambio mínimo) o normalizar todos los espacios al comparar (resuelve también el doble espacio, pero cambia la regla de comparación).
- **Arreglo (punto 1):**
  - **RED:** agregó `test_newline_inside_back_is_rejected` en tests/test_flashcard_loader.py: un mazo con la tarjeta del índice 1 con `"línea 1\nlínea 2"` en `back` tiene que dar `FlashcardLoadError` con "índice 1", `"back"` y "salto de línea". Falló con `DID NOT RAISE FlashcardLoadError`.
  - **GREEN:** `_validate_card` rechaza un `\n` en `back` después del `strip()`, con el mensaje `en la carta en el índice N, "back" tiene un salto de línea y la respuesta se escribe en una sola línea`, y actualizó el docstring.
  - `test_newline_and_tab_inside_a_card_are_allowed` sigue pasando sin cambios: `front` puede tener `\n` (la pregunta se muestra en varias líneas) y `back` puede tener `\t`.
  - Agregó la regla a la lista de validaciones del README y de `docs/architecture.md`.

**Changes Made:**

- Apliqué solo el punto 1, con la opción recomendada (rechazar en el loader).
- Dejé la regla de comparación como está (doble espacio y NFD) y mantuve los rechazos del paso 6.

**Reasoning:**

- **Rechazar al cargar y no normalizar al comparar:** el problema es del mazo, no de la respuesta. Avisarlo al cargar, con el índice y el campo, le dice al autor del mazo qué corregir; normalizar al comparar cambiaría una regla que ya estaba acordada y testeada.
- **Solo en `back`:** en `front` un salto de línea no molesta, porque solo se muestra.
- **Sección 1 del checklist (casos límite):** una tarjeta imposible de acertar es un error de correctitud aunque ningún test falle; la regla del paso 8 miraba la seguridad de la terminal, no si la respuesta se puede escribir.

**Outcome:** 156 de 156 tests en verde y cobertura de 100% (322 sentencias y 66 ramas). flake8, mypy ("no issues found in 18 source files"), bandit ("No issues identified"), black e isort en cero. El mazo con `\n` en `back` ahora da `Error: …: en la carta en el índice 0, "back" tiene un salto de línea y la respuesta se escribe en una sola línea` con código 1, y los tres mazos de `data/` siguen cargando (10, 8 y 15 tarjetas).

**Lessons Learned:**

- Una regla pensada para un riesgo (la seguridad de la terminal en el paso 8) puede dejar pasar otro problema distinto. Conviene preguntarse qué permite una regla, no solo qué bloquea.
- Una revisión final con el checklist completo vale la pena aunque cada paso ya se haya revisado: este caso surge de cómo encajan el loader y la UI, no de un módulo solo.
- Probar los ítems del checklist con entradas concretas, en vez de marcarlos leyendo, fue lo que encontró el problema.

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