# RiftboundAnalyst — Strategic Review Framework

**Versión:** 0.1 · 2026-12-07  
**Fase:** 0.4 — Protocolo y prueba de concepto manual inicial  
**Estado:** propuesta para revisión; un caso real exploratorio, no validación estratégica completa.  
**Dependencias:** `PROJECT_VISION.md`, `DOMAIN_KNOWLEDGE.md`, `DATA_DISCOVERY.md`.

## 1. Objetivo y alcance

Demostrar que podemos explicar decisiones reales de Riftbound de forma reproducible antes de entrenar un modelo. El producto debe ayudar al jugador a comprender qué futuro intenta construir, qué alternativas tenía, qué puede hacer el rival y cuándo cambiaría la recomendación. No basta con describir eventos, predecir el ganador o imitar a un jugador exitoso.

El protocolo está basado en la adaptación del Strategic Quality Profile (SQP), Terminal-State Priority y Conditional Verdict de Mateo Ferreira, *The Mathematics of Winning Positions*, especialmente la hoja de revisión (p. 108) y sus límites de validación (p. 109), según la síntesis de `DOMAIN_KNOWLEDGE.md`. Los campos, criterios y plan de muestreo siguientes son propuestas de RiftboundAnalyst, no fórmulas calibradas del libro.

- Análisis exclusivamente posterior a la partida; sin asistente en tiempo real ni motor de resolución automática.
- Captura multibaraja, procesamiento agnóstico a la baraja y primer piloto especializado provisionalmente en Kennen, Heart of the Tempest contra Ornn, Fire Below the Mountain. El usuario debe confirmar su baraja principal.
- Priorizar decisiones propias; estudiar también las del rival desde su perspectiva, solo con los datos que podía conocer.
- No se presume autorización para entrenar, agregar métricas de meta o utilizar comercialmente replays o activos. Las condiciones de Riot/RiftAtlas y la autorización del catálogo siguen abiertas según `DATA_DISCOVERY.md` v0.2. La prueba exploratoria no equivale a aprobación de esos usos.

## 2. Recopilación de partidas: separar amplitud y profundidad

**Decisión propuesta:** conservar replays variados autorizados, especializar el primer análisis. No diseñar un esquema de datos ligado a Kennen, pero tampoco exigir que el primer entrenador conozca todas las barajas.

| Cohorte | Prioridad inicial | Utilidad |
|---|---|---|
| Propias con Kennen | P0 | Aprendizaje personal, decisiones recurrentes, progreso |
| Otros pilotos de Kennen | P0 | Contrastar hábitos y descubrir alternativas |
| Otros jugadores contra Kennen | P0/P1 | Perspectiva rival y respuestas; evitar duplicar el mismo juego |
| Otras barajas y matchups | P1 para captura, P2 para estudio | Validación de ingesta, diversidad y futura generalización |
| Partidas de competición o expertos | P2, si autorizadas | Contrastar hipótesis, no asumir que sus decisiones son óptimas |

Pedir partidas ganadas y perdidas, no solo jugadas espectaculares. Solicitar, si es posible, sesiones completas/series BO3 y listas usadas, sin seleccionar por resultado. Una derrota por concesión puede tener una causa ajena al juego. No descartar el archivo bruto por ello; clasificar la calidad y decidir la elegibilidad de cada uso posterior.

Más diversidad no implica automáticamente mejor modelo: cambia el plan, la distribución de cartas, el nivel de juego, la época y las reglas. Un modelo generalista puede aprender atajos de identidad o matchup y rendir mal para Kennen. La generalización debe probarse, no asumirse. El resultado de otro jugador tampoco demuestra que sus decisiones sean mejores.

### 2.1. Organización local propuesta

```text
RiftboundAnalyst/
├── docs/
│   ├── PROJECT_VISION.md
│   ├── DOMAIN_KNOWLEDGE.md
│   ├── DATA_DISCOVERY.md
│   └── STRATEGIC_REVIEW_FRAMEWORK.md
├── replays/
│   ├── .gitkeep
│   ├── own/
│   └── contributed/
├── .gitignore
└── README.md
```

Mantener nombres originales y archivos inmutables. No separar a mano por leyenda, matchup o resultado; se obtendrán del contenido y los metadatos. La procedencia `own/contributed` describe quién aportó el archivo, no quién debe ser el actor de todas las decisiones. La ruta es propuesta, no arquitectura final. Crear `.gitkeep` si se desea versionar el directorio vacío.

```gitignore
/replays/**
!/replays/.gitkeep
/data/
```

No subir replays, manos ocultas, identificadores ni registros privados a Git; si ya estuvieran versionados, `.gitignore` no los elimina. Evitar también el envío automático de datos crudos a LLM remotos o indexadores: revisar configuración y permisos de las herramientas. Mantener el manifiesto privado fuera de Git. Guardar solo si el uso está permitido; solicitar consentimiento informado a los participantes cuando corresponda, además de aclarar condiciones de plataforma y derechos de los proveedores. El permiso de un amigo no sustituye los de terceros ni del titular de los activos. Documentar alcance, revocación y borrado de derivados cuando proceda.

### 2.2. Manifiesto y deduplicación futuros

Campos mínimos candidatos: `source_file`, `file_sha256`, `source_platform`, `replay_format_version`, `replay_id`, `series_id`, `game_id`, `game_number`, `viewer_id_pseudonym`, `contributor_id_pseudonym`, `permission_scope`, `permission_status`, `rules_version`, `deck_version_a/b`, `completion_type`, `quality_status`, `ingested_at`. No inventar los faltantes; los identificadores canónicos son pendientes de diseño.

1. Hash de bytes detecta exportaciones idénticas.
2. Identificar serie/juego con plataforma, identificadores de replay/sala, timestamps, gameNumber y participantes; no usar solo sala ni nombre de jugador. `seriesStartedAt` relacionó tres archivos de Ornn aunque sus salas difieren.
3. Contrastar perspectivas, secuencia y resultado si dos jugadores exportan el mismo juego. Conservar ambas fuentes si aportan datos; generar un único juego canónico, con dos perspectivas.
4. Si hay discrepancias o identidad ambigua, cuarentena/revisión; no fusionar automáticamente.

Para ML separar por juego y serie, no por frames; los dos jugadores de un juego y las dos exportaciones deben quedar en la misma partición. Usar split temporal; probar generalización a jugadores no vistos y, cuando tenga sentido, a variantes o matchups no vistos. Los cuatro archivos actuales son dos enfrentamientos independientes; 1.138 frames no equivalen a 1.138 partidas.

## 3. Unidad de análisis

Una **oportunidad de decisión** es un momento en que un actor puede elegir entre acciones o secuencias relevantes. Un frame es una evidencia técnica, no necesariamente una decisión. Una oportunidad puede contener varias decisiones subordinadas (p. ej., jugar una unidad y elegir la carta que busca su habilidad). Una respuesta rival es otra oportunidad, enlazada a la decisión previa.

Conservar tres intervalos diferenciados:

| Elemento | Definición |
|---|---|
| Estado previo | Último estado coherente anterior al compromiso; no después de pagar el coste |
| Acción/ventana | Frames de compromiso, pagos, acciones y elecciones, con actor y prioridad |
| Resolución | Estado posterior a efectos relevantes; separar los pasos de otros actores y las decisiones secundarias |

Si hay `rewind_last_action`, reconstruir historial canónico antes de evaluar la acción definitiva; guardar intento deshecho como tal, sin usarlo como decisión ejecutada. Si no sabemos cuál es la frontera o qué opciones eran legales, dejarlo indicado. Distinguir fase estratégica (desarrollo, carrera, estabilización, cierre) de `turnNumber`; no asignarlas solo por número de turno.

## 4. Protocolo reproducible

### Paso 1 — Selección y congelación

Elegir una oportunidad mediante partida, secuencia y actor. Ocultar al revisor el desenlace posterior, mano rival no revelada, orden de mazos y decklist rival no conocida. Registrar reglas/erratas aplicables, fuentes y disponibilidad de datos. No mostrar el resultado de la elección al valorar alternativas; si la revisión se hace a posteriori sin ciego completo, declararlo. Registrar razonamiento del jugador si lo recuerda, sin presentarlo como hecho observado.

### Paso 2 — Terminal scan

Comprobar victoria inmediata propia y, si no se demuestra, amenazas inmediatas de victoria rival. Revisar puntuación, recursos, timing, aritmética, habilidades y respuestas. Estados: `verified`, `conditional`, `not_found`, `unknown` (con alcance y evidencia). Una victoria demostrada prima sobre flexibilidad futura. Una búsqueda incompleta no prueba ausencia de victoria. No confundir concesión con demostración de derrota forzada.

### Paso 3 — Objetivos y matchup

Describir cómo pretende ganar cada baraja y qué quiere lograr ahora. Identificar score clock, quién se beneficia de esperar, quién necesita imponer una pregunta al rival, amenazas y recursos críticos. Distinguir conocimiento contrastado de hipótesis. No imponer roles fijos de agresor/defensor ni convertir la línea habitual en norma universal.

### Paso 4 — Alternativas realistas

Incluir la acción realizada y al menos una alternativa plausible si la hay: jugar otra carta, reservar, pasar, cambiar objetivo, posición u orden. Especificar pagos, pasos, timing y dependencias. Clasificar legalidad `verified`, `conditional`, `illegal`, `unknown`. Una alternativa ilegal queda fuera de la comparación, y una de legalidad incierta no demuestra que la observada sea errónea. No afirmar que las alternativas son exhaustivas.

### Paso 5 — Respuestas y futuros

Para cada línea, examinar continuaciones frente a respuestas limpias (el rival resuelve sin deteriorar su plan), incómodas (resuelve sacrificando desarrollo u opciones) y de castigo (explota la línea). Pueden solaparse o no existir; no inventarlas. Considerar no-respuesta y respuestas plausibles del rango rival. Explicar consecuencias inmediatas y en la próxima ventana relevante, no fijar artificialmente el mismo número de turnos para todos los casos. Separar hechos de predicciones; no utilizar el robo futuro observado para elegir una línea ex ante.

### Paso 6 — Strategic Quality Profile

Comparación relativa a las alternativas, no scoring absoluto. Para cada componente registrar `favorable`, `desfavorable`, `similar`, `conditional`, `unknown` y razón.

| Componente | Pregunta | Evidencia típica |
|---|---|---|
| State value | ¿Qué futuros habilita la línea? | Puntos, tablero, amenazas y reloj |
| Conversion | ¿Qué se transforma en ventaja y cuándo? | Costes, unidades, cartas, puntuación |
| Information | ¿Qué se aprende o revela? | Acciones, pases, revelaciones, incertidumbre |
| Flexibility | ¿Qué buenas respuestas y líneas quedan? | Mano conocida, recursos, ramas |
| Restriction | ¿Qué opciones útiles pierde el rival? | Respuestas forzadas, plan normal y desviación |
| Alignment | ¿Es coherente con la condición de victoria y rol? | Hipótesis de matchup, fase, inevitabilidad |
| Risk | ¿Qué castigos plausibles existen y qué cuesta recuperarse? | Respuestas, dependencia del robo, alternativas |

Los componentes se solapan; no sumarlos, ponderarlos arbitrariamente ni traducirlos a probabilidades. Puede ser correcto renunciar a flexibilidad si ello permite cerrar. El componente decisivo cambia por estado.

### Paso 7 — Veredicto condicional

Usar vocabulario de `DOMAIN_KNOWLEDGE.md`:

- `best_among_reviewed`: mejor entre alternativas evaluadas, bajo supuestos; no óptimo global.
- `reasonable`: coherente, sin evidencia sólida de otra materialmente mejor.
- `improvable`: alternativa plausible superior con incertidumbre/diferencia limitada.
- `error`: fallo verificable o alternativa legal materialmente mejor con evidencia suficiente.
- `indeterminate`: evidencia insuficiente, discrepancia o supuestos que invierten la preferencia.

Separar severidad (`low`, `medium`, `high`, `unknown`; no aplicable cuando no hay error), confianza (`low`, `medium`, `high`) y resultado. Registrar eje DT (tipo de decisión) y ER (mecanismo estratégico) de la taxonomía previa; no asignar ER sin evidencia. Todo veredicto no indeterminado exige alternativa, razón, supuesto decisivo, condición de reversión y evidencia. Incluso un caso indeterminado debe explicar qué falta.

### Paso 8 — Revisión ex post y aprendizaje

Desvelar resultado y datos posteriores después de fijar la valoración inicial. Contrastar predicciones con lo que ocurrió sin reescribir retrospectivamente la información inicial. Registrar qué enseñó la posición, qué pregunta debe hacerse el jugador la próxima vez y qué situaciones similares habría que probar. Si se revisa el veredicto, crear versión con motivo. Un mal resultado no prueba mala decisión y un buen resultado no la valida. Una desviación de la línea habitual no prueba error.

## 5. Plantilla de revisión (rellenable por caso)

```yaml
review_id: null
protocol_version: '0.1'
replay_id: null
series_id: null
actor: null
perspective: null
pre_frame: null
commitment_frames: []
resolution_frames: []
secondary_decisions: []
rules_version: null
catalog_version: null
reviewer: null
review_method: null # blind / unblinded / partial
information_known:
  public: []
  own_private: []
  opponent_revealed: []
  unknown: []
terminal_scan:
  own_win: unknown
  opponent_win: unknown
  scope: null
  evidence: []
objectives:
  own: null
  opponent: null
  role: null
  assumptions: []
alternatives:
  - id: A
    observed: true
    action: null
    legality: unknown
    costs: null
    clean_response: null
    awkward_response: null
    punish_response: null
    no_response: null
    continuation: null
sqp: # comparación y justificación por dimensión; sin suma
  state_value: null
  conversion: null
  information: null
  flexibility: null
  restriction: null
  alignment: null
  risk: null
verdict:
  label: indeterminate
  confidence: low
  severity: unknown
  decision_types: []
  error_mechanisms: []
  decisive_reason: null
  decisive_assumption: null
  reversal_condition: null
  evidence: []
ex_post:
  observed_transition: null
  result: null
  lesson: null
  testing_needed: []
review_revision: 1
```

Plantilla conceptual, no contrato físico ni código de producción. Cada afirmación debe referenciar fuente, frame/secuencia o hipótesis. Para registrar desacuerdos conservar revisiones independientes, no sobreescribir etiquetas. Datos privados y resultados ex post segregados de cualquier feature de decisión.

## 6. Prueba de concepto real — Kennen vs. Ornn

### SR-001 — Primer desarrollo con Trifarian Captain

**Fuente:** `riftatlas-replay-35EYZ-1796639326632-1-1796639379851.json`, juego 1 del BO3, turno global 1, frames 6–17. Se han vuelto a decodificar directamente los nodos del JSON. Perspectiva del viewer (Kennen). Revisión retrospectiva no ciega; la comparación propuesta no utiliza el resultado ni la mano rival privada. No se ha contrastado la secuencia completa con el replay visual ni con un juez.

#### 6.1. Estado previo observable (frame 6)

| Campo | Kennen | Ornn |
|---|---|---|
| Marcador | 0 | 0 |
| Base | Vacía | Vacía |
| Runas en área | 2 Chaos preparadas | 0 |
| Energía/poder flotante | 0/0 | 0/0 |
| Mano | Seal of Discord, Gust, Star-Crossed, Trifarian Captain, Cemetery Attendant | 4 cartas, identidades deliberadamente omitidas |
| Battlefield seleccionado | OGN-298, Zaun Warrens | SFD-213, Ornn's Forge |
| Cadena | Vacía | — |

La acción previa `submit_mulligan` deja el estado de fase principal con Kennen activo. No atribuir intención a partir del orden oculto del mazo. Terminal scan: `not_found` para ambos en revisión limitada de apertura 0–0; no se ha realizado demostración exhaustiva de legalidad/alcance.

#### 6.2. Secuencia observada

| Frame | Evento | Cambio comprobado |
|---:|---|---|
| 7 | `payment_batch` | Dos runas pasan a agotadas |
| 8 | `move_card` | Trifarian Captain entra en base; la mano pasa de 5 a 4; aparece entrada de cadena vinculada a la unidad |
| 9 | `chain_set_resolve_vote` | El rival registra aprobación de resolución |
| 10–13 | `peek_deck_top` | Cuatro eventos de consulta del mazo |
| 14 | `set_deck_peek_card_reveal` | Se registra revelación |
| 15 | `take_card_from_deck` | Otra instancia de Trifarian Captain pasa a la mano; vuelve a 5 cartas |
| 16 | `clear_deck_peek` | Se cierra la consulta |
| 17 | `chain_resolve` | Cadena vacía; conserva unidad en base, cinco cartas en mano y dos runas agotadas |
| 18 | `end_turn` | Finaliza el turno; empieza el siguiente turno global |

Resultado local: +1 unidad en base, mano 5→5, runas preparadas 2→0, puntos sin cambio. No se ha verificado el reciclado exacto de las otras cartas ni toda la resolución; no confundir cuatro consultas con cuatro robos. Esta secuencia contiene una decisión de desarrollo y una selección posterior entre cartas consultadas, que exige otro estado previo y otras alternativas; la elección de la segunda copia no queda evaluada en este caso.

#### 6.3. Conocimiento externo de apoyo (no maestro validado)

Fichas públicas de terceros consultadas el 7 de diciembre de 2026: Trifarian Captain cuesta 2 de energía, tiene Might base 1 y permite buscar una unidad o gear que cumpla restricciones entre las cuatro cartas superiores. Seal of Discord cuesta 0 energía y 1 poder Chaos; Cemetery Attendant cuesta 3 energía y 1 poder. Estas fichas permiten plantear alternativas, pero falta cotejar su texto y erratas con el catálogo oficial vigente en fecha de partida. No constituyen permiso de reutilización masiva.

- https://senseos.gg/wiki/riftbound/cards/trifarian-captain/
- https://riftref.org/cards/rad-129-167/
- https://riftdb.gg/cards/OGN-204
- https://rifthelp.com/cards/ogn-165-298
- https://playriftbound.com/en-us/rules-hub/

#### 6.4. Alternativas e hipótesis ex ante

| Línea | Propósito | Coste / viabilidad | Riesgo y respuesta rival |
|---|---|---|---|
| A: Trifarian Captain ahora (observada) | Desarrollar una unidad y buscar una carta útil para turnos siguientes | Pago registrado de 2E; legalidad integral pendiente, resultado de búsqueda desconocido al elegir | Renunciar a energía preparada para otras acciones; la búsqueda puede fallar o no encontrar la pieza preferida; falta conocer respuestas y plan rival |
| B: Seal of Discord primero, o priorizarlo en lugar de la unidad | Preparar economía de poder para próximos turnos | Coste impreso 1 Chaos Power, comprobar timing/pago y recursos restantes; no asumir que se pueden jugar ambas cartas | Puede retrasar presencia de unidad y selección de cartas, pero habilitar respuestas o secuencias posteriores; falta analizar efecto y reloj |
| C: esperar/conservar recursos | Evitar comprometer recursos y reservar opciones de interacción | Verificar ventana y utilidad de las respuestas disponibles | Puede ceder desarrollo al rival, aunque mantener recursos podría tener valor informacional o de interacción |
| D: Cemetery Attendant | Desarrollo alternativo | Con coste impreso 3E y 1P, no se ha encontrado pago suficiente desde el estado previo; excluir salvo efecto de reducción demostrado | No es una alternativa válida solo por estar en mano |

No se han calculado respuestas exhaustivas ni comparado todas las secuencias. No asumir que A y B son mutuamente excluyentes en cualquier orden; comparar secuencias completas y costes efectivos. Objetivo de Kennen propuesto: desarrollar una base funcional que facilite convertir recursos en puntos y respuestas; el plan exacto y el de Ornn están sin validar. En particular, no conocemos todavía quién se beneficia de esperar en ese matchup concreto. Clean/awkward/punish: `unknown` hasta disponer de modelo de matchup y legalidad. No inventar cartas de respuesta del rival.

#### 6.5. SQP provisional

| Componente | Línea A frente a B/C | Fundamento |
|---|---|---|
| State value | conditional | Presencia inicial y opción de mejorar mano; valor futuro depende de la carrera y respuestas |
| Conversion | conditional | Dos runas agotadas para una unidad y búsqueda; resultado real de la búsqueda no conocido de antemano |
| Information | conditional | Puede aprender sobre cartas del mazo y revelar una selección; valorar la información cedida y obtenida |
| Flexibility | conditional | Búsqueda amplía opciones potenciales, pero recursos agotados restringen otras acciones; no hay orden claro sin alternativas legales verificadas |
| Restriction | unknown | No se ha demostrado una respuesta rival forzada ni Plan Damage |
| Alignment | unknown | Falta una ficha validada de Kennen vs. Ornn |
| Risk | conditional | Riesgo de búsqueda poco útil y de no conservar recursos; probabilidad/gravedad no estimadas |

**Veredicto:** `indeterminate`, confianza baja en la preferencia estratégica; alta confianza en la transición observada de zonas y runas dentro del JSON. `DT-02`, `DT-04`; `DT-03` candidato si se compara orden. No atribuir error ni severidad. La decisión tiene un propósito estratégico plausible (desarrollo con selección de mano), pero todavía no podemos establecer que sea superior a priorizar Seal o esperar.

**Supuesto decisivo:** el desarrollo temprano de unidad y la selección de cartas aportan más al plan que el recurso/tiempo que se compromete. **Condición de reversión:** si la economía de Seal permite una secuencia legal y materialmente mejor contra Ornn, o conservar recursos previene una amenaza relevante, revisar preferencia. También cambiaría si el texto o la legalidad efectiva difieren de lo asumido.

**Revisión ex post:** se encontró una segunda copia de Captain, con lo que no se redujo el número de cartas en mano al resolver la jugada. Eso acredita una conversión local realizada, no que la decisión inicial fuera correcta ni que elegir esa copia fuera óptimo. No usar la derrota posterior para juzgar la apertura. Pregunta de entrenamiento: ¿qué plan de los próximos turnos quiero habilitar y qué sacrifico si gasto mis dos runas ahora?

**Resultado de la prueba de concepto:** técnicamente se pueden reconstruir estados previos y posteriores, distinguir elecciones dentro de una jugada, medir conversiones locales y formular hipótesis estratégicas trazables. No se ha demostrado aún capacidad para emitir veredictos fiables de calidad ni para inferir la línea óptima. El caso muestra por qué catálogo, conocimiento del matchup y revisión humana son esenciales.

## 7. Plan de pruebas de la fase 0.4

Primera ronda exploratoria: diez oportunidades reales, idealmente de varias series independientes. Usar Kennen vs. Ornn como primer caso y ampliar cuando haya partidas. Actualmente hay tres juegos de una serie contra Ornn y uno corto contra Mordekaiser; no afirmar cobertura de diez situaciones independientes. No seleccionar solo errores sospechados. Incluir:

| Tipo | Objetivo orientativo |
|---|---:|
| Desarrollo/mulligan | 2 |
| Recursos/secuenciación | 2 |
| Movimiento/conquista/combate | 2 |
| Interacción, pase o respuesta | 2 |
| Cierre o prevención de cierre | 1 |
| Sideboard | 1 |

SR-001 cubre desarrollo de forma preliminar. Elegir casos restantes por disponibilidad y relevancia, incluyendo buenos ejemplos, indeterminados y al menos alguna revisión desde perspectiva rival. Si no existen casos de una categoría, registrar ausencia y buscar nuevos replays; no fabricarlos.

1. Revisar visualmente al menos tres transiciones y confirmar la fecha/reglas y cartas relevantes con fuente autorizada. Resolver discrepancias entre JSON, interfaz y reglas antes de un veredicto táctico.
2. Para cada caso, completar plantilla con estado previo enmascarado; primero jugador y luego revisor independiente cuando sea posible. Congelar conclusiones antes de mostrar futuro. Si no hay independencia, declarar sesgo.
3. Comparar etiquetas, razones y confianza entre revisores, registrar desacuerdos y corregir el protocolo. Con diez casos solo se obtiene diagnóstico cualitativo; una tasa de acuerdo no valida un modelo. Con más ejemplos considerar acuerdo por clase y kappa ponderado cuando el esquema lo justifique.
4. Contrastar hipótesis de matchup en sesiones de testing acordadas y autorizadas, cambiando una decisión a la vez cuando sea factible. Una repetición con el mismo robo no estima todos los posibles futuros. Registrar condiciones y casos que contradicen la hipótesis.
5. Revisar la ficha de matchup: plan, línea natural, amenazas, reloj, roles, cartas prioritarias, mulligan, sideboard y respuestas. No rellenar como hechos lo que aún son hipótesis. Una misma leyenda con listas distintas puede requerir fichas distintas.

### 7.1. Recopilación paralela (objetivos operativos, no mínimos estadísticos)

- Primeros ~20 juegos: verificar importación, completitud, casos límite, agrupación por serie y visibilidad. Priorizar varias series, distintos rivales y versiones.
- 50 juegos: explorar patrones y ampliar anotaciones de decisiones, sin pretender estimaciones causales ni predicciones robustas.
- 100+ juegos: evaluar si existe base suficiente para estadística descriptiva personal por cohortes, sujeta a permisos y tamaño de cada grupo.
- Cientos/miles: considerar experimentos ML solo tras cuantificar cobertura y dependencia; no hay tamaño garantizado. Para cada modelo evaluar número de juegos/series, pilotos, balance, matchups y versión, no solamente frames.

Se propone priorizar Kennen en la recogida inicial (por ejemplo, aproximadamente la mitad o más de nuevas partidas si resulta natural) sin convertirlo en cuota rígida. No pedir a amigos cambiar de baraja: sus partidas aportan diversidad, especialmente si juegan contra Kennen o pueden aportar una revisión de líneas. Los objetivos se ajustarán con la distribución real de datos.

## 8. Implicaciones para la fase 0.5 — ML Strategy

| Pregunta | Datos/etiquetas requeridos | Límite |
|---|---|---|
| ¿Qué posición suele ganar? | Estados en perspectiva, outcome válido, juegos independientes | Concesiones, comportamiento observado y sesgos de jugadores |
| ¿Qué respuestas puede representar el rival? | Historial público y manos reales como etiquetas separadas, si autorizado | No usar mano rival oculta como feature |
| ¿Qué decisión parece preferible? | Alternativas revisadas y veredictos reproducibles | Contrafactuales no observados; etiquetas humanas falibles |
| ¿Qué errores cometo repetidamente? | Oportunidades, DT/ER, veredictos y severidad | Denominador por oportunidades, no solo número de errores ni win rate |
| ¿Qué cartas aportan valor? | Versiones de listas, presencia, robo, acción, momento y matchup | Correlación no demuestra causalidad; separar inclusión/mulligan/uso |

La revisión manual genera evidencia y etiquetas candidatas, no ground truth infalible. No entrenar con las predicciones del propio LLM como única verdad. Separar dataset de estados, observaciones por actor y anotaciones; separar hechos, reglas, hipótesis y estimaciones en las explicaciones. No implementar modelos aún. Baselines y métricas se definirán en `ML_STRATEGY.md` a partir de cobertura real y permisos.

## 9. Criterios de aceptación y estado

| Criterio | Estado |
|---|---|
| Protocolo reproducible, perspectiva, SQP y veredicto | Documentado, pendiente de aprobación |
| Plantilla estructurada y taxonomía consistente | Documentado |
| Organización de replays multibaraja y control de procedencia | Propuesto |
| Primera secuencia real reconstruida desde JSON | Ejecutado (SR-001) |
| Catálogo y legalidad de las alternativas contrastados | Pendiente |
| Diez revisiones manuales con ejemplos variados | Pendiente (1 preliminar de 10) |
| Ficha de matchup Kennen–Ornn contrastada y aprobada | Pendiente |
| Revisión independiente y pruebas de estabilidad | Pendiente |
| Permisos de plataformas, participantes, fuentes y uso ML | Pendiente, bloquea usos condicionados |

Este entregable deja definido el procedimiento, no cierra la validación empírica de 0.4. El siguiente entregable documental es `ML_STRATEGY.md`, pero cualquier diseño de entrenamiento debe conservar estas incertidumbres y no dar por demostrado un modelo de calidad estratégica. Antes de declarar aprobada esta fase, completar el piloto, contrastar las reglas y resolver permisos. La baraja inicial y la propuesta de recopilación multibaraja son decisiones recomendadas, no confirmadas por el usuario.
