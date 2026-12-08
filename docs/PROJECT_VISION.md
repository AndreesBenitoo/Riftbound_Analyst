# RiftboundAnalyst — Project Vision

| Campo | Valor |
|---|---|
| Documento | `docs/PROJECT_VISION.md` |
| Versión | 1.0 |
| Fecha | 2026-12-07 |
| Fase | 0.1 — Definición de la visión |
| Estado | Principios aprobados; documento consolidado para revisión |
| Usuario inicial | Jugador competitivo individual |

## 1. Contexto y motivación

Riftbound es un juego competitivo de decisiones secuenciales bajo información imperfecta. El resultado de una partida depende de la calidad de las decisiones, las respuestas del rival, las características de ambas barajas y la incertidumbre inherente al juego.

Jugar muchas partidas no garantiza comprender por qué determinadas decisiones funcionan. Una victoria puede contener errores y una derrota puede contener buenas decisiones. Las estadísticas agregadas, como el win rate, ayudan a describir el rendimiento, pero no bastan para explicar cómo mejorar.

RiftboundAnalyst nace para cubrir esa necesidad mediante análisis de datos, Machine Learning, conocimiento estratégico y modelos de lenguaje (LLM). Es también un proyecto de aprendizaje técnico: su desarrollo debe permitir comprender los métodos empleados, no simplemente delegar su implementación en una IA.

## 2. Misión

Ayudar al jugador competitivo de Riftbound a comprender, evaluar y mejorar su toma de decisiones mediante evidencia, razonamiento estratégico y aprendizaje a partir de sus partidas.

El sistema no debe jugar por el usuario. Debe ayudarle a adquirir conocimientos que pueda aplicar de manera autónoma en futuras partidas y torneos.

## 3. Visión a largo plazo

Construir un entrenador estratégico personal capaz de analizar partidas, contextualizar decisiones según el matchup, comparar líneas alternativas, identificar errores propios y oportunidades derivadas de decisiones rivales, estudiar el valor contextual de las cartas y adaptar el entrenamiento a la evolución del jugador.

A largo plazo, y sujeto a la disponibilidad y autorización de datos, el sistema también deberá ayudar a entender el meta y a valorar cambios de baraja y sideboard ante distintos escenarios competitivos.

La pregunta central del proyecto es:

> Dada una posición, la información disponible en ese momento y las alternativas realistas, ¿qué decisión construye el futuro más favorable para nuestra baraja y por qué?

El éxito no consiste en proporcionar una jugada recomendada de forma aislada, sino en transmitir un principio estratégico que el jugador pueda reconocer y aplicar en situaciones nuevas.

## 4. Objetivos del proyecto

### 4.1. Objetivos como jugador

| ID | Objetivo | Valor esperado |
|---|---|---|
| OBJ-01 | Identificar errores propios y buenas decisiones. | Entender qué comportamientos corregir o reforzar, independientemente del resultado. |
| OBJ-02 | Reconocer posibles errores del rival. | Detectar oportunidades de castigo y distinguir errores de respuestas forzadas. |
| OBJ-03 | Aprender líneas de juego alternativas. | Comprender sus costes, beneficios, riesgos y continuaciones. |
| OBJ-04 | Dominar los matchups de una baraja. | Adaptar el plan, reconocer cambios de rol y entender las condiciones de victoria de ambos jugadores. |
| OBJ-05 | Comprender el valor contextual de las cartas. | Saber cuándo conservar, jugar, incluir o retirar una carta y por qué. |
| OBJ-06 | Adaptar la baraja al meta. | Evaluar escenarios de enfrentamientos y cambios de composición o sideboard, cuando existan datos autorizados y suficientes. |
| OBJ-07 | Entrenar de forma personalizada. | Identificar patrones recurrentes, practicar situaciones y medir el aprendizaje. |

### 4.2. Objetivos de aprendizaje técnico

- Aprender Machine Learning aplicado: formulación de problemas, estadística, Feature Engineering, entrenamiento, validación, interpretabilidad y límites de los modelos.
- Aplicar Data Engineering a la adquisición, normalización, representación y control de calidad de datos del juego.
- Aprender Spec-Driven Development mediante requisitos, diseños, tareas y criterios de aceptación explícitos.
- Aprender a desarrollar skills y a coordinar agentes especializados cuando exista una necesidad real.
- Comprender y documentar el porqué de cada decisión técnica relevante, incluyendo alternativas descartadas.

## 5. Principios estratégicos del producto

Esta sección establece los principios de alto nivel que guiarán el producto. Su operacionalización se desarrollará en `DOMAIN_KNOWLEDGE.md`.

### 5.1. Evaluar decisiones, no resultados aislados

La calidad de una decisión se juzga a partir de la información disponible para quien la tomó, las alternativas razonables y sus consecuencias previsibles. El resultado posterior no determina por sí solo si la jugada fue correcta.

### 5.2. Evaluar posiciones por sus continuaciones

El tablero visible no describe por completo el valor estratégico de una posición. Importan la capacidad de convertir recursos en ventaja, los objetivos de ambas barajas, la calidad de las opciones futuras y la posibilidad de restringir las líneas favorables del rival.

Una ventaja local puede crear una posición futura desfavorable; una pérdida inmediata de recursos puede ser una inversión razonable. La flexibilidad tiene valor contextual, no absoluto.

### 5.3. Priorizar situaciones terminales verificables

Antes de comparar ventajas futuras, se debe considerar si existe una línea de victoria inmediata o una amenaza terminal que sea necesario impedir. Las conclusiones tácticas requieren verificar legalidad, recursos y posibles respuestas. No se debe sacrificar una victoria demostrable en favor de una ventaja futura estimada.

### 5.4. El valor depende del matchup y del momento

Las cartas, los recursos, el tempo y la presión no tienen un valor estratégico universal. Los objetivos y roles pueden cambiar a lo largo de una misma partida. Tener más recursos no implica poder convertirlos a tiempo en una ventaja útil.

### 5.5. Razonar bajo incertidumbre

La información observada, la información privada conocida por el actor y las inferencias sobre el rival deben mantenerse diferenciadas. Una acción infrecuente no es automáticamente un error. Cuando no existe evidencia suficiente, el sistema debe poder abstenerse de emitir una valoración.

### 5.6. Explicar y cuestionar las conclusiones

Las valoraciones deben identificar el fundamento estratégico, las alternativas consideradas, los supuestos decisivos y las circunstancias que harían cambiar la conclusión. La calidad estratégica es multidimensional; no se presupone que sus componentes puedan sumarse en una puntuación universal.

Estos principios incorporan aprendizajes de Mateo Ferreira, *The Mathematics of Winning Positions: A Strategic Framework for Competitive Riftbound* (2026), especialmente capítulos 1–9 y páginas 108–109. Se adoptan como marco conceptual, no como métricas empíricamente validadas ni como un algoritmo ya resuelto.

## 6. Principios de desarrollo aprobados

1. Priorizar el aprendizaje estratégico frente a automatizar decisiones.
2. Construir un sistema híbrido de Machine Learning y LLM.
3. Empezar con Kennen como baraja de investigación y Kennen contra Ornn como primer matchup de estudio. Mantener la arquitectura y la ingesta independientes de la baraja.
4. Partir de partidas propias y ampliar la recopilación a otros jugadores y barajas con los permisos correspondientes.
5. Desarrollar mediante Spec-Driven Development.
6. Trabajar inicialmente con VS Code y Codex.
7. Mantener el entrenamiento y almacenamiento en local.
8. No desarrollar un asistente competitivo en tiempo real.
9. Exigir explicaciones, evidencia y validación de los resultados.
10. Posponer los modelos avanzados hasta validar los datos.

Como consecuencia, el desarrollo será incremental, reproducible y trazable. Los modelos y dependencias se elegirán en función del problema y la evidencia, no por su complejidad. Las tareas deterministas no deberán delegarse a un modelo probabilístico cuando puedan resolverse de forma fiable mediante reglas o cálculos verificables. El proveedor de LLM, sus costes y los datos que eventualmente puedan enviarse fuera del entorno local quedan pendientes de decisión.

## 7. Capacidades objetivo del producto

| Capacidad | Descripción | Dependencia principal |
|---|---|---|
| Análisis de partidas | Reconstruir qué ocurrió y revisar decisiones propias y rivales. | Replays o registros suficientemente completos. |
| Evaluación de posiciones | Estudiar el estado observado y su significado estratégico. | Representación de estados y conocimiento del dominio. |
| Comparación de líneas | Analizar alternativas, respuestas y consecuencias plausibles. | Alternativas realistas y evaluación contrafactual fiable. |
| Análisis de matchups | Identificar planes, amenazas, roles y patrones de juego. | Conocimiento contrastado y datos representativos. |
| Valor de cartas | Estudiar relevancia, mulligan, uso y composición por matchup. | Cobertura suficiente y control de sesgos. |
| Análisis del meta | Estudiar tendencias y escenarios; apoyar cambios de baraja. | Fuentes autorizadas y datos adecuados. |
| Coaching personalizado | Explicar conceptos, proponer ejercicios y seguir el progreso. | Evidencia estratégica, feedback y revisión humana. |

La tabla describe la visión a largo plazo, no compromisos de implementación ni una garantía de viabilidad. En particular, los replays solo muestran la línea que ocurrió: estimar la calidad de alternativas no observadas requiere evidencia adicional.

## 8. Experiencia de entrenamiento deseada

1. **Preparación:** estudiar el matchup, las amenazas y el plan de juego antes de la partida.
2. **Partida:** jugar de forma autónoma, sin asistencia competitiva en directo.
3. **Revisión:** importar o registrar la partida, reconstruir situaciones relevantes y comparar decisiones.
4. **Reflexión:** entender el razonamiento, cuestionar las conclusiones y registrar el propio feedback.
5. **Entrenamiento:** practicar conceptos recurrentes y observar su aplicación en futuras partidas.

Una revisión estratégica útil deberá responder, como mínimo: qué ocurrió, qué información estaba disponible, qué objetivo perseguía cada jugador, qué alternativas eran razonables, qué riesgos tenían, por qué una línea puede ser preferible y qué evidencia cambiaría la conclusión. Las explicaciones deberán distinguir hechos, reglas verificadas, estimaciones e hipótesis.

## 9. Alcance inicial y límites

### Dentro del alcance inicial

- Uso personal y análisis posterior a la partida.
- Una única baraja piloto y un conjunto reducido de matchups.
- Partidas propias como punto de partida y revisión estratégica manual antes de automatizar valoraciones.
- Investigación de fuentes, permisos, cobertura y calidad de datos.
- Primer MVP orientado a importar registros autorizados, consultar partidas, reconstruir estados observables y anotar decisiones.
- Experimentos de ML acotados después de validar los fundamentos del dato. El primer MVP no necesita incluir un modelo entrenado.

### Fuera del alcance inicial

- Cliente jugable o automatización de partidas.
- Recomendaciones competitivas en tiempo real.
- IA que juegue en nombre del usuario.
- Motor de resolución automática de reglas o simulador como requisito inicial.
- Garantizar una jugada óptima, afirmar causalidad sin evidencia o presentar estimaciones no calibradas como probabilidades fiables.
- Publicación, redistribución o uso de datos y activos sin autorización; previsión del meta u optimización avanzada antes de validar su viabilidad.

El eventual uso compartido o público del producto no está decidido. Debe aclararse la aplicación de las políticas de Riot y de las condiciones de las fuentes, también para el uso personal y local. No se presupone una excepción por tratarse de un proyecto privado.

## 10. Criterios de éxito

El objetivo principal es mejorar el razonamiento estratégico del jugador, no maximizar una métrica técnica aislada.

| Dimensión | Evidencia de éxito buscada |
|---|---|
| Aprendizaje estratégico | El jugador comprende por qué una decisión es preferible y transfiere ese conocimiento a una situación nueva. |
| Evolución personal | Disminuyen errores recurrentes, comparando oportunidades y contextos equivalentes. |
| Calidad estratégica | Las valoraciones son coherentes, contrastables y respetan la información disponible y las reglas aplicables. |
| Calidad del dato | Los estados reconstruidos son trazables y los datos desconocidos se identifican explícitamente. |
| Calidad del ML | Los modelos mejoran baselines pertinentes en datos no vistos y se validan frente a sesgos, fuga de información y, cuando proceda, calibración. |
| Explicabilidad | Se distinguen hechos, estimaciones y supuestos; se explicita cuándo no se puede concluir. |
| Aprendizaje técnico | Cada modelo, decisión de diseño y experimento relevante puede ser explicado, reproducido y cuestionado por el usuario. |

El win rate se utilizará como indicador complementario, no como única medida de aprendizaje. Los umbrales cuantitativos y los criterios específicos de aceptación se definirán en las specs y documentos posteriores, una vez conocidas las fuentes y las posibilidades de validación.

## 11. Hipótesis y decisiones pendientes

| ID | Hipótesis o decisión pendiente | Consecuencia |
|---|---|---|
| H-01 | Los registros propios permiten reconstruir estados y decisiones con suficiente detalle. | Si no se confirma, reducir el alcance a situaciones anotadas manualmente. |
| H-02 | Las fuentes y sus condiciones permiten el tratamiento previsto. | Condición previa a la ingesta y al uso de datos, especialmente del meta. |
| H-03 | Los conceptos estratégicos pueden representarse con variables y anotaciones útiles. | Debe comprobarse mediante revisión manual y testing. |
| H-04 | Existe suficiente evidencia para entrenar y validar modelos. | Si no se confirma, utilizar análisis descriptivo y coaching basado en conocimiento contrastado. |
| D-01 | Fijar decklist y versión del formato del piloto. | Kennen y Kennen contra Ornn están aprobados como foco inicial. |
| D-02 | Confirmar plataforma habitual y disponibilidad de replays. | Determina el método de adquisición. |
| D-03 | Definir alcance futuro, acceso a revisión experta y tratamiento de datos por LLM. | Determina restricciones, validación y costes. |

DATA_DISCOVERY documenta una auditoría exploratoria de cuatro exportaciones RiftAtlas v2 de dos series. STRATEGIC_REVIEW_FRAMEWORK recoge un primer caso de revisión, SR-001, con veredicto indeterminado. Siguen pendientes los permisos, el contraste visual, la validación del catálogo y la ampliación de las revisiones. El entrenamiento y la validación de modelos quedan para fases posteriores.

## 12. Relación con la fase 0 y documentos siguientes

Este documento establece **qué queremos conseguir y por qué**. No sustituye una especificación de implementación ni cierra el diseño técnico.

| Bloque | Entregable posterior | Propósito |
|---|---|---|
| 0.2 | `DOMAIN_KNOWLEDGE.md` | Definir conceptos estratégicos, variables candidatas y taxonomía de errores. |
| 0.3 | `DATA_DISCOVERY.md` | Validar fuentes, muestras, permisos, cobertura y restricciones. |
| 0.4 | `STRATEGIC_REVIEW_FRAMEWORK.md` | Probar manualmente el análisis de decisiones sobre situaciones reales. |
| 0.5 | `ML_STRATEGY.md` | Formular problemas de ML, baselines, modelos candidatos y métricas. |
| 0.6 | `PRODUCT_REQUIREMENTS.md`, `ARCHITECTURE.md` | Delimitar el MVP y diseñar sus componentes. |
| 0.7 | `DEVELOPMENT_GUIDELINES.md`, `AGENTS.md`, `ROADMAP.md`, primeras specs | Preparar el desarrollo y sus procedimientos. |

El desarrollo del producto comenzará cuando se hayan validado los fundamentos necesarios y aprobado la primera spec. Los resultados de la investigación podrán modificar el alcance y las hipótesis, pero los cambios de principios requerirán revisión explícita.

## 13. Referencias y control documental

- `RiftboundAnalyst_PHASE_0.md`, versión 0.1, 2026-12-07: documento fundacional y principios acordados.
- Mateo Ferreira (2026), *The Mathematics of Winning Positions: A Strategic Framework for Competitive Riftbound*: marco estratégico conceptual; ejemplos correspondientes a la edición basada en el entorno competitivo de julio de 2026. No constituye validación empírica de las futuras métricas del proyecto.
- Conversaciones de definición de la fase 0: revisión estratégica del libro y actualización del orden de trabajo, incluyendo la prueba de concepto manual.

**Regla de evolución:** mantener la visión estable y revisar requisitos, diseño y roadmap a medida que se obtengan datos y evidencia. Registrar cualquier cambio relevante y su justificación.

---

**Principio rector:** utilizar la inteligencia artificial para aprender a jugar mejor, no para sustituir el razonamiento del jugador.
