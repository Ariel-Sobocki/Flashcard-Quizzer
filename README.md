# Flashcard Quizzer

Aplicación de línea de comandos para practicar con tarjetas de memoria (flashcards). Carga un mazo desde un archivo JSON y te pregunta cada tarjeta en la terminal, en uno de tres modos:

- **sequential:** cada tarjeta una vez, en el orden del mazo.
- **random:** cada tarjeta una vez, en orden aleatorio.
- **adaptive:** repite las tarjetas que fallaste, primero las más falladas.

Cada respuesta recibe un aviso en verde (acierto) o en rojo (fallo, con la respuesta correcta). Al terminar, siempre se muestra un resumen con el total de preguntas, el porcentaje de precisión y los términos que fallaste.

## Requisitos

- Python 3.10 o superior.
- El programa usa solo la biblioteca estándar de Python. `requirements.txt` instala las herramientas de desarrollo: pytest, pytest-cov, black, flake8, isort, mypy y bandit.

## Instalación

```bash
git clone https://github.com/Ariel-Sobocki/Flashcard-Quizzer.git
cd Flashcard-Quizzer
python3 -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
```

Con el entorno virtual activado, `python` apunta al Python del entorno. Todos los comandos de este README suponen que el entorno está activado y que estás en la carpeta del repositorio.

## Uso

```text
python main.py -f ARCHIVO [-m {sequential,random,adaptive}] [--stats]
```

| Opción | Qué hace |
| --- | --- |
| `-f ARCHIVO`, `--file ARCHIVO` | Archivo JSON con el mazo. Es obligatorio. |
| `-m MODO`, `--mode MODO` | `sequential` (por defecto), `random` o `adaptive`. No distingue mayúsculas: `-m Adaptive` también funciona. |
| `--stats` | Muestra la tabla de estadísticas detallada en lugar del resumen compacto. |
| `-h`, `--help` | Muestra la ayuda, con una línea por modo. |

### Ejemplos

```bash
# Modo sequential (por defecto): todas las tarjetas, en orden
python main.py -f data/glossary.json
python main.py --mode sequential --file data/glossary.json

# Modo random: todas las tarjetas, en orden aleatorio
python main.py -m random -f data/server_acronyms.json

# Modo adaptive: repite las falladas
python main.py -m adaptive -f data/python_basics.json

# Cualquier modo con la tabla detallada al final
python main.py -m adaptive -f data/python_basics.json --stats

# Ayuda
python main.py --help
```

Así se ve una partida. En la terminal, "¡Correcto!" sale en verde y los fallos en rojo:

```text
$ python main.py -f data/server_acronyms.json

SLA
Tu respuesta ('exit' para salir): service level agreement
¡Correcto!

LB
Tu respuesta ('exit' para salir): Load Balancing
Incorrecto. La respuesta era: Load Balancer
```

- **Respuestas:** no distinguen mayúsculas ni espacios al principio o al final. Una respuesta vacía cuenta como incorrecta.
- **Salir antes de terminar:** escribí `exit`, o apretá Ctrl+C o Ctrl+D. Igual se muestra el resumen de lo que respondiste. Por eso una tarjeta cuya respuesta sea `exit` no se puede contestar bien.
- **Colores:** se desactivan cuando la salida no es una terminal (por ejemplo, con `| cat` o al redirigir a un archivo) o cuando existe la variable de entorno `NO_COLOR`.

### El modo adaptive

1. La primera ronda pregunta todo el mazo en orden.
2. Una tarjeta que fallás queda pendiente hasta que la acertás 2 veces.
3. Cada ronda siguiente pregunta solo las pendientes, primero las que fallaste más veces. Si empatan, van en el orden del mazo.
4. El quiz termina cuando no quedan pendientes o después de 3 rondas, contando la primera.

### Códigos de salida

| Código | Cuándo |
| --- | --- |
| 0 | El quiz terminó, también si saliste con `exit`, Ctrl+C o Ctrl+D al responder. |
| 1 | No se pudo cargar el mazo. Se imprime `Error: <motivo>` en stderr, sin traceback. |
| 2 | Argumentos inválidos (por ejemplo, falta `-f` o el modo no existe). |
| 130 | Ctrl+C en otro momento, por ejemplo mientras carga un mazo grande. Se imprime `Cancelado.` |

## Estadísticas

Al terminar, el programa siempre muestra un resumen compacto, en una línea, con el total de preguntas, el porcentaje de precisión y los términos omitidos (los que fallaste al menos una vez):

```text
$ python main.py -f data/glossary.json
...
Resumen: 10 preguntas · 80.0% de precisión · Omitidos: DNS, TLS
```

Con `--stats`, el resumen se reemplaza por una tabla detallada que además muestra las respuestas correctas e incorrectas:

```text
$ python main.py -f data/glossary.json --stats
...
┌────────────────────┬───────┐
│ Total de preguntas │ 10    │
│ Correctas          │ 8     │
│ Incorrectas        │ 2     │
│ Precisión          │ 80.0% │
├────────────────────┴───────┤
│ Omitidos: DNS, TLS         │
└────────────────────────────┘
```

Si no fallaste ninguna, dice `Omitidos: ninguno`.

**Por qué el resumen sale siempre y `--stats` solo lo amplía.** La especificación pide que al final de cada quiz se muestren el total, el porcentaje de precisión y los términos omitidos, y por otro lado pide un flag `--stats` sin decir qué hace. Si las estadísticas salieran solo con `--stats`, el comando básico (`python main.py -m adaptive -f data/python_basics.json`) no mostraría lo que la especificación exige. Si salieran siempre igual, el flag no tendría función. Por eso:

- el resumen con los tres datos obligatorios sale siempre, sin depender del flag;
- `--stats` tiene una función real: la vista detallada;
- se sigue la convención de los CLI: salida breve por defecto y un flag para el detalle, como `-v`;
- las dos vistas salen del mismo objeto `SessionStats`, y `render_summary(stats, detailed)` solo cambia el formato, así que no se duplica ningún cálculo.

## Formato de los mazos

Un mazo es un archivo JSON en UTF-8. Se aceptan dos formatos.

**Lista de tarjetas** (como `data/glossary.json`):

```json
[
  {"front": "API", "back": "Application Programming Interface"},
  {"front": "DNS", "back": "Domain Name System"}
]
```

**Objeto con la clave `cards`** (como `data/python_basics.json` y `data/server_acronyms.json`):

```json
{
  "cards": [
    {"front": "SLA", "back": "Service Level Agreement"},
    {"front": "LB", "back": "Load Balancer"}
  ]
}
```

`front` es lo que se pregunta y `back` es la respuesta esperada. A los dos valores se les quitan los espacios del principio y del final. El programa rechaza el mazo con un mensaje claro, sin traceback, en estos casos:

- el archivo no existe, no se puede leer o no es UTF-8 válido;
- el JSON está mal formado (el mensaje dice la línea y la columna);
- el mazo está vacío (`[]` o `{"cards": []}`), o la raíz no es una lista ni un objeto con `cards`;
- una tarjeta no es un objeto, o le falta `front` o `back` (el mensaje dice el índice de la tarjeta, empezando en 0);
- `front` o `back` no es texto, está vacío o tiene solo espacios;
- `front` o `back` tiene caracteres de control distintos de salto de línea y tabulación. Así, un mazo que alguien te comparte no puede mandar secuencias a la terminal, como borrar la pantalla o cambiar el título de la ventana.
- `back` tiene un salto de línea (en `front` sí se permite): la respuesta se escribe en una sola línea, así que esa tarjeta nunca se podría acertar.

### Mazos incluidos

| Archivo | Formato | Tarjetas |
| --- | --- | --- |
| `data/glossary.json` | Lista | 10 siglas generales de informática (API, DNS, TLS...) |
| `data/python_basics.json` | Objeto | 8 preguntas básicas de Python |
| `data/server_acronyms.json` | Objeto | 15 siglas de infraestructura de servidores (SLA, K8s, CI/CD, IaC...) |

## Tests y cobertura

```bash
# Todos los tests
python -m pytest

# Cobertura en la terminal y en HTML (se genera htmlcov/index.html)
python -m pytest --cov=. --cov-report=term-missing --cov-report=html

# Cobertura de ramas además de líneas
python -m pytest --cov=. --cov-branch --cov-report=term-missing
```

La configuración de la cobertura está en `.coveragerc`: deja afuera `tests/`, `.venv/` y el bloque `if __name__ == "__main__":`.

## Calidad del código

```bash
python -m flake8 .
python -m mypy .
python -m bandit -r . -x ./.venv,./tests
python -m black --check .
python -m isort --check-only .
```

- **flake8, mypy e isort:** se configuran en `setup.cfg`. flake8 usa líneas de 88 caracteres, como black. mypy exige type hints en todas las funciones. isort usa `profile = black`.
- **bandit:** el único aviso, B311 (`random` no sirve para criptografía), está desactivado con `# nosec B311` en la línea del `shuffle` de `RandomMode`, con un comentario que explica por qué no aplica.

## Arquitectura

```text
                               main.py
               (argparse, conecta las piezas, códigos de salida)
                  │                   │                     │
                  ▼                   ▼                     ▼
           data_loader.py       quiz_engine.py            ui.py
          load_flashcards()     (ver abajo)          ConsoleUI, prompt_answer,
                  │                                    render_summary
                  ▼
        utils/file_handler.py           models.py: Flashcard(front, back),
          read_json_file()              inmutable, compartida por todos


  quiz_engine.py por dentro:

  ┌─ FACTORY ────────────────────┐     ┌─ STRATEGY ───────────────────────┐
  │ QuizModeFactory              │     │ QuizMode (ABC)                   │
  │   _modes = {                 │     │   next_card() -> Flashcard|None  │
  │     "sequential": ───────────┼────>│   record_result(card, correct)   │
  │     "random":     ───────────┼────>│     ├── SequentialMode           │
  │     "adaptive":   ───────────┼────>│     │     └── RandomMode         │
  │   }                          │     │     └── AdaptiveMode             │
  │   create(name, cards)        │     └──────────────────────────────────┘
  │   register(name, mode_cls)   │                   ▲
  └──────────────────────────────┘                   │ next_card(),
                                                     │ record_result()
  ┌─ OBSERVER ────────────────────────────────────────┼──────────────────┐
  │                                    QuizEngine.run()                  │
  │      answer_provider (prompt_answer, ui.py) ──> respuesta del usuario│
  │                                         │                            │
  │                     on_question / on_answer / on_finish              │
  │                                         ▼                            │
  │                       QuizObserver (ABC, observers.py)               │
  │                         ├── SessionStats (stats.py): cuenta          │
  │                         │   aciertos, precisión y omitidos           │
  │                         └── ConsoleUI (ui.py): muestra la pregunta   │
  │                             y el aviso de acierto o fallo            │
  └──────────────────────────────────────────────────────────────────────┘
```

- **Strategy:** cada modo decide qué tarjeta sigue. `QuizEngine` solo conoce la interfaz `QuizMode`, así que los modos se cambian sin tocar el motor.
- **Factory:** `QuizModeFactory` convierte el nombre de `-m` en un modo buscándolo en un registro (`_modes`), sin `if`/`elif`. `register` agrega modos nuevos.
- **Observer:** `QuizEngine` avisa cada evento a sus observadores. Las estadísticas y la consola no se conocen entre sí, y `quiz_engine.py` y `stats.py` nunca imprimen ni leen de la consola: eso lo hacen solo `ui.py` y `main.py`.

El detalle de las firmas y las decisiones de diseño está en [`docs/architecture.md`](docs/architecture.md).

### Estructura del repositorio

```text
.
├── main.py                 # CLI: argumentos, flujo y códigos de salida
├── data_loader.py          # Valida el JSON y crea las tarjetas (FlashcardLoadError)
├── models.py               # Flashcard
├── quiz_engine.py          # Modos (Strategy), QuizModeFactory (Factory) y QuizEngine
├── observers.py            # QuizObserver (Observer)
├── stats.py                # SessionStats
├── ui.py                   # Consola: preguntas, colores y resumen
├── utils/file_handler.py   # Lee un archivo UTF-8 y lo parsea como JSON
├── data/                   # Mazos de ejemplo
├── tests/                  # Suite de pytest
├── docs/                   # Arquitectura, registro de IA y plantilla del informe
├── ai_guidance/            # Guías de prompting y revisión de código
├── requirements.txt        # Herramientas de desarrollo
├── setup.cfg               # Configuración de flake8, mypy e isort
├── .coveragerc             # Configuración de la cobertura
└── pytest.ini              # Configuración de pytest
```

## Cómo agregar un modo nuevo

Un modo es una subclase de `QuizMode` que se registra en la factory con `QuizModeFactory.register`. El motor, las estadísticas y la consola no se tocan.

1. Creá un archivo nuevo, por ejemplo `reverse_mode.py`, con la clase y la llamada a `register`:

   ```python
   """Quiz mode that asks the deck from the last card to the first."""

   from models import Flashcard
   from quiz_engine import QuizMode, QuizModeFactory


   class ReverseMode(QuizMode):
       """Asks every card exactly once, from the last one to the first."""

       description = "pregunta cada tarjeta una vez, del final al principio"

       def next_card(self) -> Flashcard | None:
           """Return the last card not asked yet, or None when none are left."""
           return self._cards.pop() if self._cards else None


   QuizModeFactory.register("reverse", ReverseMode)
   ```

   - `next_card()` es obligatorio: devuelve la próxima tarjeta, o `None` cuando el quiz terminó.
   - `record_result(card, correct)` es opcional: el motor lo llama después de cada respuesta, por si el modo necesita saber si acertaste (como `AdaptiveMode`).
   - `self._cards` es una copia del mazo que hace `QuizMode.__init__`, así que el modo puede modificarla sin tocar la lista original.
   - `description` es la línea que aparece en `--help`.
   - Si el constructor recibe parámetros extra, `QuizModeFactory.create(name, cards, **kwargs)` se los pasa.

2. Importá el archivo en `main.py`, entre los imports del proyecto. El `register` corre recién cuando alguien importa el archivo. Después corré `python -m isort .`, que lo ubica en el orden que piden las herramientas (antes de los `from ... import`):

   ```python
   import reverse_mode  # noqa: F401  (al importarlo, registra el modo "reverse")
   ```

3. Agregá `"reverse"` a la lista `BUILT_IN_MODES` de `tests/test_quiz_modes.py`, en orden alfabético: `["adaptive", "random", "reverse", "sequential"]`. El test `test_factory_available_modes_lists_the_three_built_ins` comprueba que el registro tenga exactamente los modos esperados, y como los tests importan `main.py`, el modo nuevo queda registrado.

Listo: `-m reverse` funciona y el modo aparece en `python main.py --help`, porque las opciones de `-m` y la lista de modos de la ayuda se arman desde el registro.

```bash
python main.py -m reverse -f data/glossary.json
```

Para probarlo, `QuizModeFactory.create("reverse", cards)` devuelve el modo, y podés recorrerlo con `next_card()` igual que en `tests/test_quiz_modes.py`.
