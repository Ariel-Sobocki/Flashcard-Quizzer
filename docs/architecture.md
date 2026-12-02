# Arquitectura de Flashcard Quizzer

Firmas públicas aprobadas en el paso 1 (2026-12-01). Salen de los prompts A y B de `paso_a_paso.md` y son la base de los tests. Pegá la sección de cada módulo en el prompt A correspondiente.

## Módulos y responsabilidades

| Módulo | Responsabilidad | Paso |
| --- | --- | --- |
| `models.py` | Modelo de dominio: `Flashcard` inmutable. Sin dependencias del proyecto. | 1 |
| `utils/file_handler.py` | Leer un archivo UTF-8 y parsearlo como JSON. No sabe nada de tarjetas. | 2 |
| `data_loader.py` | Validar el JSON (lista o `{"cards": [...]}`) y convertirlo en `list[Flashcard]`. Toda falla termina en `FlashcardLoadError`. | 2 |
| `observers.py` | Interfaz `QuizObserver` (**Observer**). Está aparte para que `quiz_engine` y `stats` la importen sin importarse en círculo. | 8 |
| `quiz_engine.py` | Modos de quiz (**Strategy**), selección del modo (**Factory**) y motor que notifica eventos (**Observer**). Reexporta `QuizObserver`. Sin `print`/`input` y sin importar `ui`. | 3, 4, 5 |
| `stats.py` | `SessionStats`: observador que cuenta respuestas y términos omitidos. Sin `print`/`input` y sin importar `ui`. | 5 |
| `ui.py` | Único módulo que imprime y lee de la consola: preguntas, feedback con colores y resumen. | 6 |
| `main.py` | CLI con `argparse`: conecta las piezas y devuelve el código de salida. | 6 |

## Diagrama de dependencias

La flecha `A --> B` significa "A importa B". No hay ciclos en tiempo de ejecución.

```text
main.py
 ├──> data_loader.py ──> models.py
 │         └──────────> utils/file_handler.py
 ├──> quiz_engine.py ──> models.py, observers.py, stats.py
 ├──> stats.py ───────> observers.py, models.py
 ├──> ui.py ──────────> observers.py, stats.py, models.py
 └ (vía los anteriores) observers.py ──> models.py
                           ┆┄┄┄┄┄┄┄┄┄┄> stats.py   (solo bajo TYPE_CHECKING, para la anotación de on_finish)
```

## Firmas públicas

### `models.py` (paso 1)

```python
@dataclass(frozen=True)
class Flashcard:
    front: str
    back: str
```

### `utils/file_handler.py` y `data_loader.py` (paso 2)

```python
# utils/file_handler.py
def read_json_file(path: str | Path) -> Any
    # Abre con `with open(..., encoding="utf-8")` y `json.load`. Nada de eval, pickle ni yaml.load.

# data_loader.py
class FlashcardLoadError(Exception): ...

def load_flashcards(path: str | Path) -> list[Flashcard]
```

Comportamiento esperado de `load_flashcards`:

- Acepta una lista de `{"front", "back"}` o un objeto `{"cards": [...]}`. Aplica `strip()` a los valores.
- Lanza `FlashcardLoadError`, nunca `json.JSONDecodeError` ni otra excepción de bajo nivel, en estos casos:
  - el archivo no existe;
  - el JSON está mal formado (el mensaje menciona la línea);
  - el mazo está vacío (`[]` o `{"cards": []}`);
  - la raíz no es una lista ni un objeto;
  - `{"cards": "x"}`, o un objeto sin la clave `cards`;
  - a una carta le falta `front` o `back` (el mensaje menciona el índice de la carta, **empezando en 0** como en Python: la tercera carta es el índice 2);
  - `front` o `back` no es un string, o está vacío o tiene solo espacios;
  - `front` o `back` tiene caracteres de control (categoría Unicode `Cc`) distintos de `\n` y `\t`, después del `strip()`: ESC, BEL, CR, DEL, códigos C1, etc. Así un mazo compartido no puede mandar secuencias a la terminal (borrar la pantalla, cambiar el título). Revisión global del paso 8, hallazgo #3.
  - `back` tiene un `\n` (en `front` se permite): la respuesta se lee con `input()`, que lee una sola línea, así que esa tarjeta nunca se podría acertar. Revisión con `code_review_checklist.md`.
- Captura excepciones específicas y las encadena con `raise FlashcardLoadError(...) from err`. Nada de `except:` desnudo ni `except Exception`. No imprime nada.

### `quiz_engine.py`: Strategy (paso 3)

```python
class QuizMode(ABC):
    description: ClassVar[str] = ""                         # una línea para --help, en español
    def __init__(self, cards: list[Flashcard]) -> None      # ValueError si la lista está vacía
    @abstractmethod
    def next_card(self) -> Flashcard | None                 # None = el quiz terminó
    def record_result(self, card: Flashcard, correct: bool) -> None   # por defecto no hace nada

class SequentialMode(QuizMode): ...                         # orden del mazo, de 1 a N
class RandomMode(QuizMode):
    def __init__(self, cards: list[Flashcard], rng: random.Random | None = None) -> None
        # Baraja una copia con el rng inyectado, nunca el módulo random global; no muta la lista original.
class AdaptiveMode(QuizMode):
    HITS_TO_CLEAR = 2
    DEFAULT_MAX_ROUNDS = 3                                  # también lo usa su description
    def __init__(self, cards: list[Flashcard], max_rounds: int = DEFAULT_MAX_ROUNDS) -> None
        # ValueError si max_rounds < 1. Algoritmo en "Comportamiento de AdaptiveMode", más abajo.
```

Comportamiento de `AdaptiveMode` (resuelve el punto abierto 2):

- **Ronda 1:** recorre todo el mazo en orden, incluidas las cartas repetidas.
- **Pendientes:** una carta queda pendiente desde que se falla hasta que se acierta `HITS_TO_CLEAR` (2) veces después de ese primer fallo. Los fallos se acumulan entre rondas.
- **Rondas siguientes:** preguntan las cartas pendientes ordenadas por fallos acumulados, de más a menos; si empatan, se respeta el orden del mazo (`sort` estable). Las cartas iguales comparten los contadores, así que en estas rondas aparecen una sola vez.
- **Fin:** `next_card` devuelve `None` cuando no quedan pendientes o cuando ya se jugaron `max_rounds` rondas (la ronda 1 cuenta). Si el usuario siempre falla, cada carta aparece exactamente `max_rounds` veces. Una vez que devuelve `None`, sigue devolviendo `None` aunque después llegue un `record_result` que deje una carta pendiente.
- **Complejidad:** O(max_rounds · N log N) en tiempo, por el ordenamiento de cada ronda; O(1) por cada `next_card` y cada `record_result`; O(N) en memoria. El contador de rondas tiene tope, así que no puede haber un loop infinito.
- **Ejemplo:** mazo `[q1, q2, q3]`. En la ronda 1, q1 y q2 se fallan y q3 se acierta. En la ronda 2 salen q1 (se acierta) y q2 (se falla), en orden del mazo porque empatan. En la ronda 3 sale primero q2 (2 fallos) y después q1 (1 fallo).

### `quiz_engine.py`: Factory (paso 4)

```python
class QuizModeFactory:
    _modes: dict[str, type[QuizMode]]                       # registro; prohibido elegir la clase con if/elif
    @classmethod
    def create(cls, name: str, cards: list[Flashcard], **kwargs: Any) -> QuizMode
        # No distingue mayúsculas ni espacios (" Adaptive "). Los kwargs llegan al constructor (p. ej. max_rounds).
        # ValueError con la lista de modos válidos si el nombre no existe.
    @classmethod
    def available_modes(cls) -> list[str]                   # ["sequential", "random", "adaptive"]
    @classmethod
    def descriptions(cls) -> dict[str, str]                 # nombre -> description, en orden de registro
    @staticmethod
    def normalize_name(name: str) -> str                    # strip().lower(); la usan create, register y -m
    @classmethod
    def register(cls, name: str, mode_cls: type[QuizMode]) -> None
        # TypeError si mode_cls no hereda de QuizMode. Normaliza el nombre igual que create;
        # un nombre que ya existe se reemplaza.
```

### `quiz_engine.py` y `stats.py`: Observer y motor (paso 5)

```python
# observers.py (antes en quiz_engine.py, que lo reexporta)
class QuizObserver(ABC):
    def on_question(self, card: Flashcard) -> None
    def on_answer(self, card: Flashcard, answer: str, correct: bool) -> None
    def on_finish(self, stats: SessionStats) -> None

# quiz_engine.py
class QuizEngine:
    def __init__(self, mode: QuizMode,
                 answer_provider: Callable[[Flashcard], str | None]) -> None
    def attach(self, observer: QuizObserver) -> None
    def run(self) -> SessionStats
        # Por carta: on_question -> answer_provider -> check_answer -> mode.record_result -> on_answer.
        # Si answer_provider devuelve None, corta; on_finish se llama una sola vez al final, en los dos casos.
        # No captura KeyboardInterrupt: eso lo resuelve answer_provider, en la UI, devolviendo None.
        # No captura ninguna excepción: si answer_provider u otro observador lanza, on_finish no se llama.
        # El motor crea su propio SessionStats (primer observador); run() lo devuelve y on_finish lo recibe.
        # RuntimeError si run() se llama dos veces en el mismo motor.
    @staticmethod
    def check_answer(card: Flashcard, answer: str) -> bool
        # Sin distinguir mayúsculas y con strip() en los dos lados; una respuesta vacía es incorrecta.

# stats.py
class SessionStats(QuizObserver):
    total: int
    correct: int
    @property
    def accuracy(self) -> float           # porcentaje; 0.0 con 0 preguntas (sin ZeroDivisionError)
    @property
    def missed_terms(self) -> list[str]   # front fallado al menos una vez (aunque después se acierte),
                                          # sin duplicados y en orden de aparición
```

### `ui.py` y `main.py` (paso 6)

```python
# ui.py
class ConsoleUI(QuizObserver):
    def __init__(self, use_color: bool | None = None) -> None
        # None = detectarlo: sin colores si sys.stdout no es una TTY o si existe NO_COLOR.
        # Acierto en verde y fallo en rojo (ANSI, sin dependencias); un fallo muestra la respuesta correcta.

def prompt_answer(card: Flashcard) -> str | None
    # Devuelve el texto ingresado; None con "exit" (sin distinguir mayúsculas), KeyboardInterrupt o EOFError.
    # Limitación conocida: una tarjeta cuya respuesta es "exit" no se puede contestar bien.

def render_summary(stats: SessionStats, detailed: bool) -> str
    # Los dos formatos incluyen el total, la precisión con 1 decimal y cada término omitido
    # ("Omitidos: ninguno" si no hay). Con 0 preguntas muestra 0.0%.
    # detailed=False: una sola línea, p. ej. "Resumen: 10 preguntas · 80.0% de precisión · Omitidos: DNS, TLS"
    #   (en singular con 1: "1 pregunta").
    # detailed=True: tabla alineada de varias líneas que además incluye "Correctas" e "Incorrectas".

# main.py
def build_parser() -> argparse.ArgumentParser
    # -f/--file (obligatorio)
    # -m/--mode (choices=QuizModeFactory.available_modes(), default "sequential");
    #   type=QuizModeFactory.normalize_name, que argparse aplica antes de choices: -m Adaptive funciona.
    # --stats (action="store_true", help "Muestra la tabla de estadísticas detallada en lugar del resumen compacto")
    # epilog: una línea por modo registrado, armada con QuizModeFactory.descriptions(), y cómo salir
    #   del quiz (exit, Ctrl+C o Ctrl+D); RawDescriptionHelpFormatter.
    # Un modo nuevo: un archivo que llama a register() y un import en main.py; nada más cambia.
def main(argv: list[str] | None = None) -> int
    # Siempre muestra el resumen al terminar; --stats solo cambia detailed.
    # Captura FlashcardLoadError: "Error: <mensaje>" en stderr, devuelve 1, sin traceback.
    # 0 si termina bien (también si el usuario sale con exit, Ctrl+C o Ctrl+D en la pregunta);
    #   argparse sale con 2 si los argumentos son inválidos.
    # Ctrl+C en cualquier otro momento (p. ej. mientras carga el mazo): "Cancelado." en stderr y devuelve 130,
    #   sin traceback. Captura KeyboardInterrupt, no excepciones genéricas.
    # El archivo termina con: if __name__ == "__main__": sys.exit(main())
```

## Reglas

- `quiz_engine.py` y `stats.py` no importan `ui.py` ni usan `print`/`input`.
- Las dos vistas del resumen salen del mismo `SessionStats`, sin duplicar cálculos.
- Type hints, docstrings (con `Raises:` donde corresponda) y PEP 8 en todo el código.

## Puntos abiertos (resolverlos en el prompt del paso indicado)

1. **Paso 2: dónde se crea `FlashcardLoadError`.** Si `file_handler.py` la importara de `data_loader.py`, habría un import circular. Propuesta: `read_json_file` deja pasar las excepciones estándar (`FileNotFoundError`, `json.JSONDecodeError`, etc.) y `load_flashcards` las envuelve en `FlashcardLoadError`.
2. **Paso 3: la prioridad en adaptive. Resuelto el 2026-12-01:** una carta fallada queda pendiente hasta acertarla 2 veces (ver "Comportamiento de `AdaptiveMode`"). El planteo original era este: si las falladas se repiten en rondas y una carta acertada sale de la cola, todas las pendientes de una ronda tienen la misma cantidad de fallos, así que "priorizar las más falladas" nunca cambia el orden. Sin embargo, el prompt A del paso 3 pide testear que "la carta más fallada aparece antes que una fallada una sola vez". Hay que definir el algoritmo para que esa prioridad tenga efecto: por ejemplo, reinsertando cada carta fallada en la cola durante la misma pasada, o manteniendo pendiente una carta fallada hasta acertarla dos veces.
3. **Paso 5: el ciclo entre `quiz_engine.py` y `stats.py`. Resuelto el 2026-12-01:** el motor crea su propio `SessionStats` en `__init__`, lo registra como primer observador y lo devuelve en `run()`, así que siempre hay estadísticas aunque nadie haga `attach`. Como el motor necesita la clase al ejecutarse, `quiz_engine.py` la importa dentro de `QuizEngine.__init__` (cuando los dos módulos ya están cargados) y usa `TYPE_CHECKING` solo para las anotaciones. El planteo original era este: `on_finish(stats: SessionStats)` y `run() -> SessionStats` necesitan el tipo `SessionStats`, y `SessionStats` hereda de `QuizObserver`. Hay que usar `TYPE_CHECKING` para la anotación y definir quién crea el `SessionStats` que devuelve `run()`: el motor internamente o quien llama, que lo pasa con `attach`.
   **Actualizado en el paso 8 (revisión global, hallazgo #4):** `QuizObserver` pasó a `observers.py`. Ahora `quiz_engine.py` importa `SessionStats` al principio del archivo, sin el import dentro de `__init__`. El único `TYPE_CHECKING` que queda está en `observers.py`, para la anotación de `on_finish`.
