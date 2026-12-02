# AI-Assisted Development Project Report

**Student Name:** Ariel Sobocki  
**Project Title:** Flashcard Quizzer  
**Date:** 2026-12-02

## Executive Summary

Construí Flashcard Quizzer, un CLI en Python 3.10 que carga mazos desde JSON y toma examen en tres modos: secuencial, aleatorio y adaptativo, que repite las falladas.

Trabajé con Claude Code en ciclos de TDD, y yo decidía qué hallazgos de cada revisión se aplicaban. Cada paso quedó en `docs/ai_edit_log.md`.

## Project Overview

### Problem Statement

Repasar vocabulario técnico con tarjetas es repetitivo; la app automatiza el repaso y marca lo que hay que volver a estudiar.

### Solution Approach

Fijé las firmas en `docs/architecture.md` antes de escribir código, para que los tests tuvieran una interfaz estable. Solo uso la biblioteca estándar.

### Final Features

- [x] Carga de mazos en formato lista y `{"cards": [...]}`, con validación y mensajes claros
- [x] Modos sequential, random y adaptive
- [x] Resumen siempre visible y tabla detallada con `--stats`
- [x] Colores y salida con `exit`, Ctrl+C o Ctrl+D sin tracebacks
- [x] Mazo propio `server_acronyms.json` y un README verificado comando por comando

## AI Collaboration Experience

### AI Tools Used

- [x] Claude (Claude Code)

### Collaboration Workflow

1. Cada paso seguía cuatro prompts: **A (RED)** solo tests, que tenían que fallar por la razón correcta; **B (GREEN)** el código mínimo, sin tocar `tests/`; **C (REVIEW)** una revisión con el checklist y una tabla de hallazgos, sin modificar nada; **D (FIX)** solo los hallazgos que yo aprobaba, cada bug primero como un test que falla.
2. Entre B y C leía el código y lo probaba a mano.
3. En el prompt D rechazaba hallazgos por escrito, citando el checklist (por ejemplo, por sobrecomplicación).
4. La guía pedía correr el prompt C en una sesión nueva, para que la IA no apruebe su propio código. Solo lo hice así en el paso 3; en los demás lo corrí en la misma sesión. Lo anoté en el log cada vez, pero no lo corregí, y es lo primero que cambiaría.

### Most Valuable AI Interactions

#### Example 1: El algoritmo del modo adaptativo

**Context:** Mi regla original era "las falladas vuelven, primero las más falladas".
**AI Prompt:** El prompt A del paso 3, que pedía testear esa prioridad.
**AI Response:** Antes de escribir tests, la IA mostró que con mi regla todas las pendientes de una ronda tienen la misma cantidad de fallos, así que la prioridad nunca cambia el orden. Me propuso dos algoritmos.
**Your Changes:** Elegí "pendiente hasta 2 aciertos": acertar una vez después de fallar puede ser casualidad.
**Outcome:** Un test fija la secuencia exacta `[q1, q2, q3, q1, q2, q2, q1]`, donde la más fallada sale antes aunque esté después en el mazo.

#### Example 2: El test de mutación

**Context:** En el paso 7 tenía 100% de cobertura, pero eso no prueba que los tests detecten errores.
**AI Prompt:** Romper el código en cuatro lugares y comprobar que algún test falle.
**AI Response:** Las cuatro fueron detectadas. En una, la IA notó que el test fallaba por un `KeyError` y no por la validación, y armó un mutante "silencioso" para comprobar el motivo real.
**Your Changes:** Parametricé `test_load_missing_required_field` para `front` y `back`, con `match=` sobre el mensaje, porque dejar de validar `front` no lo hacía fallar.
**Outcome:** Aprendí que importa por qué falla un test, no solo que falle.

#### Example 3: La revisión global

**Context:** En el paso 8 pregunté si un modo nuevo necesitaba algo más que un archivo y `register`.
**AI Response:** La IA lo probó: hacía falta además un import en `main.py` y editar a mano el texto de `--help`.
**Outcome:** Ahora `--help` se arma desde el registro de modos y el README tiene la receta completa.

### Challenges with AI Collaboration

- **Hacer más de lo pedido:** en el paso 1, con "todavía no escribas el código", la IA escribió todos los módulos con nombres propios. Los revertí, porque con el código ya escrito el TDD perdía sentido.
- **Afirmaciones sin verificar:** propuso `exclude_lines`, que borraba exclusiones por defecto de coverage, y afirmó que desaparecía un `TYPE_CHECKING` que siguió existiendo. Lo corrigió ella misma al volver a correr las herramientas.
- **Documentación:** el README "se veía bien", pero la receta para agregar un modo dejaba un test en rojo e isort fallando. Solo lo vimos al aplicarla en una copia limpia.

Como fortaleza, encontraba casos raros cuando se lo pedía (un JSON con 100.000 niveles de anidamiento, Ctrl+C durante la carga) y avisaba las decisiones que tomaba sin especificación.

## Software Engineering Practices

### Code Quality Measures

- [x] Code formatting (black, isort con `profile = black`)
- [x] Linting (flake8, mypy con `disallow_untyped_defs`, bandit)
- [x] Type hints
- [x] Documentation/comments
- [x] Error handling: excepciones específicas, encadenadas con `from err`

### Testing Strategy

Tests unitarios por módulo, tres de integración con módulos reales y mutación manual: 155 tests y 100% de cobertura de líneas y ramas. No agregué tests que solo subían el porcentaje; la única línea sin cubrir quedó excluida y justificada en `.coveragerc`.

### Design Patterns Used

- **Strategy (`QuizMode`):** los tres modos resuelven la misma tarea (elegir la próxima carta) con algoritmos distintos. El motor solo conoce `next_card` y `record_result`, así que un modo nuevo no lo toca.
- **Factory (`QuizModeFactory`):** traduce el texto de `-m` en un modo sin una cadena de `if/elif`. Usé un registro con `register` para cumplir abierto/cerrado; descarté metaclases o decoradores por sobreingeniería.
- **Observer (`QuizObserver`):** el motor avisa los eventos y no sabe quién los muestra o los cuenta. Esto me dejó testear el motor con un observador espía, sin capturar la consola. `SessionStats` y `ConsoleUI` son observadores.

### Code Structure and Organization

Ocho módulos con una responsabilidad cada uno. Solo `ui.py` y `main.py` usan la consola. En el paso 8 moví `QuizObserver` a `observers.py`, lo que eliminó un import dentro de un constructor.

## Technical Challenges and Solutions

### Challenge 1: Requisito ambiguo de `--stats`

**Problem:** La consigna pide mostrar siempre total, porcentaje y omitidos, y además pide un flag `--stats` sin decir qué hace. Si la tabla saliera solo con el flag, el comando de la "Definición de hecho" no mostraría lo exigido; si saliera siempre, el flag no haría nada.
**Solution:** El resumen compacto sale siempre y `--stats` lo cambia por la tabla con correctas e incorrectas. Sigue la convención de los CLI (salida breve y un flag para el detalle) y las dos vistas salen del mismo `SessionStats`.
**AI Involvement:** Ninguna en la decisión: la fijé en la tabla de decisiones antes de pedir código, para que la IA no eligiera una interpretación por mí.
**Lessons Learned:** Ante una consigna ambigua, conviene escribir la interpretación y su justificación antes del primer prompt.

### Challenge 2: Un test que no probaba nada

**Problem:** El test de `NO_COLOR` pasaba porque `capsys` nunca es una terminal, no porque el código respetara la variable.
**Solution:** Corregimos el fixture y, al quitar a propósito la condición del código, el test falló.
**AI Involvement:** La IA lo detectó en la revisión y pidió permiso antes de tocar `tests/`.
**Lessons Learned:** Un test en verde no demuestra nada si nunca lo vi fallar.

## Code Quality Analysis

### Metrics

- Lines of code: 927 de producción y 1.775 de tests
- Test coverage: 100% (320 sentencias y 64 ramas)
- Number of functions/classes: 59 definiciones, 11 de ellas clases
- Linting score: flake8, mypy, bandit, black e isort sin advertencias

### Self-Assessment

- **Code Readability:** 4. Nombres claros y docstrings en todo, aunque en inglés y los mensajes en español.
- **Code Maintainability:** 5. Un modo nuevo es un archivo, `register` y un import, y el README lo explica paso a paso.
- **Test Quality:** 4. Cobertura total y validada con mutación, pero la mutación fue manual y de pocos casos.
- **Documentation:** 4. README verificado y log detallado.

## Learning Outcomes

### Technical Skills Developed

TDD, patrones aplicados a un problema concreto, cobertura de ramas y test de mutación.

### AI Collaboration Skills

"No hagas X" no alcanza: hay que decir qué archivos puede tocar. Pedirle que nombre los casos sin test y verifique cada hipótesis dio los mejores hallazgos.

### Software Engineering Insights

Los problemas de integración solo aparecieron en la revisión global.

## Reflection

### What Worked Well

El ciclo RED → GREEN → REVIEW → FIX y rechazar hallazgos con motivo. Estoy orgulloso de que cada bug corregido tenga un test que primero falló.

### What Could Be Improved

Correr siempre la revisión en una sesión nueva, y probar a mano antes, porque `-m Adaptive` rechazado o "1 preguntas" aparecieron jugando, no en los tests.

### Future Enhancements

Repetición espaciada con progreso guardado entre sesiones, y mutación automatizada.

## Conclusion

Empecé pensando que la IA escribiría y yo revisaría. Terminé viendo que mi trabajo era fijar las decisiones, pedir pruebas en lugar de afirmaciones y decir que no con fundamento. Voy a seguir usando TDD y el checklist de revisión.

## Appendices

### Appendix A: AI Interaction Log

Ver `docs/ai_edit_log.md`; las entradas clave son el plan de arquitectura, Strategy, interfaz y CLI, e integración.

### Appendix B: Code Statistics

`python -m pytest --cov=. --cov-branch`: 155 passed, 100%.
