# RiftboundAnalyst — Domain Knowledge

| Campo | Valor |
|---|---|
| Documento | `docs/DOMAIN_KNOWLEDGE.md` |
| Versión | 0.1 |
| Fecha | 2026-12-07 |
| Fase | 0.2 — Conocimiento estratégico |
| Estado | Borrador conceptual para aprobación; validación empírica pendiente |
| Documento precedente | `PROJECT_VISION.md` v1.0 |
| Referencia principal | Mateo Ferreira, *The Mathematics of Winning Positions* (2026) |

## 1. Propósito y alcance

Este documento establece el lenguaje del dominio que utilizará RiftboundAnalyst para analizar posiciones, decisiones, cartas y matchups. Su función es conectar el razonamiento competitivo con la futura representación de datos, no definir todavía el esquema físico de almacenamiento ni escoger algoritmos.

La finalidad es aprender a construir posiciones desde las que resulte más probable ganar y comprender el mecanismo estratégico que explica esa ventaja. El análisis se realizará después de la partida. Se empezará con una única baraja y partidas propias. Kha'Zix es una candidata, pero la decklist, el formato, los matchups y la plataforma todavía no están confirmados.

### 1.1. Naturaleza del conocimiento

- **Marco de referencia:** conceptos estratégicos de Ferreira, especialmente capítulos 1–9, glosario (pp. 106–108) y limitaciones (p. 109).
- **Propuestas del proyecto:** separación Game/Belief/Strategic State, identificadores, proxies, taxonomía, requisitos de información y plan de validación descritos aquí. No son resultados demostrados por el libro.
- **Reglas:** deben verificarse contra las reglas oficiales y textos de cartas vigentes para la partida. Este documento no es un reglamento ni contiene una auditoría de interacciones concretas.
- **Evidencia empírica:** pendiente; no se han inspeccionado replays reales ni entrenado modelos en esta fase.

El libro utiliza modelos matemáticos comparativos, no estimaciones calibradas de probabilidad de ganar. Sus ejemplos reflejan el entorno competitivo de julio de 2026. No se presupone que sus conclusiones sobre cartas o arquetipos sigan vigentes.

## 2. Qué significa jugar bien

### 2.1. Posición favorable

Una posición es estratégicamente favorable cuando, considerando el contexto, las continuaciones plausibles y las respuestas rivales, permite construir futuros que favorecen nuestra condición de victoria. La ventaja visible no es condición suficiente ni necesaria para establecer esa superioridad.

Distinguir:

| Término | Interpretación |
|---|---|
| Ventaja observable | Diferencia de puntos, recursos, unidades o control medible. |
| Ventaja estratégica estimada | Calidad relativa de futuros alcanzables bajo supuestos explícitos. |
| Victoria inmediata verificable | Existe una secuencia legal que cierra la partida frente a todas las respuestas relevantes compatibles con el alcance de la comprobación. |
| Victoria realizada | Resultado terminal observado. |

No llamar «victoria forzada» a una línea que gana únicamente si el rival carece de una respuesta plausible. Si solo se ha explorado un subconjunto de respuestas, etiquetar la conclusión como condicionada o no verificada.

### 2.2. Buena decisión

Una buena decisión es una acción o secuencia legal que, dadas la información disponible en el momento, las alternativas realistas y las posibles respuestas del rival, contribuye adecuadamente a la condición de victoria. No tiene que maximizar cada componente estratégico ni producir siempre un resultado favorable.

La evaluación es relativa a una situación, una perspectiva y un conjunto de alternativas. El resultado observado se conserva aparte del juicio estratégico. La preferencia puede ser indeterminada si faltan datos o los supuestos cambian el orden de las líneas.

Una decisión tiene cuatro efectos que deben examinarse conjuntamente: modifica el estado material, convierte o compromete recursos, transmite u obtiene información y altera las posibilidades de continuación de ambos jugadores.

### 2.3. Prioridad de estados terminales (Terminal-State Priority)

Antes de comparar ventajas no terminales:

1. Buscar una victoria inmediata propia y verificar recursos, legalidad, timing y respuestas posibles.
2. Si no está demostrada, identificar amenazas inmediatas de victoria rival y alternativas para impedirlas.
3. Verificar aritmética, reglas y supuestos de información de cada secuencia candidata.
4. Comparar las continuaciones no terminales viables y sus riesgos. Si ninguna evita una derrota demostrada, no atribuir un error por el mero resultado.

Una amenaza no encontrada no equivale a una amenaza inexistente. Registrar `verified`, `conditional`, `not_found` o `unknown` como estados de comprobación, con alcance y evidencia. Son categorías conceptuales, no un contrato de software definitivo.

El caso Viktor–Azir de Utrecht (Ferreira, pp. 98–105) ilustra el peligro de preservar opciones en lugar de cerrar una partida cuando existe una línea terminal. Se utilizará como candidato a ejercicio de revisión; la reconstrucción y su legalidad no se han verificado independientemente.

## 3. Representaciones de una partida

### 3.1. Game State — estado factual

Representación de los hechos observados en un instante, incluida la información privada registrada cuando exista, sin afirmar que todo era conocido por ambos jugadores.

- Identidad de partida, versión de reglas y formato, barajas y jugadores cuando estén disponibles.
- Turno, jugador activo, prioridad, fase o ventana de acción, marcador y condiciones de puntuación aplicables.
- Cartas, zonas, instancias, unidades, ubicación, Might y modificadores relevantes; efectos, objetivos y orden de resolución cuando proceda.
- Energía, poder, runas disponibles, agotadas o recicladas, y otras restricciones de pago.
- Tamaños de mano, cartas reveladas, cartas privadas disponibles en el registro, descartes y eventos previos.
- Acciones y pases observados, decisiones de mulligan y sideboard si existen; resultado terminal como dato posterior separado.

El registro debe admitir datos desconocidos. No reconstruir una mano rival por intuición y almacenarla como observada. Distinguir cero, desconocido, no aplicable y dato no capturado.

### 3.2. Belief State — perspectiva informacional

Representación de lo que un actor sabe o puede inferir en el instante de decidir. Para cada dato: actor, visibilidad, momento en que se conoció, fuente y certeza. La perspectiva de revisión completa puede contener datos descubiertos después que deben permanecer excluidos de la evaluación ex ante.

Incluye mano propia conocida, información pública, decklist rival si era accesible, historial visible, hipótesis sobre cartas ocultas y posibles continuaciones. Las probabilidades solo se registrarán como estimaciones si existe un método explícito; en ausencia de él, utilizar plausibilidad cualitativa o desconocido.

### 3.3. Strategic State — interpretación contextual

Representación derivada del estado factual, la perspectiva informacional, los objetivos de las barajas y sus posibles futuros. Incluye flexibilidad, presión, inevitabilidad, calidad de amenazas, roles y riesgos. No es una descripción directamente observable y puede variar entre revisores.

### 3.4. Grano de decisión

La unidad fundamental de revisión es una oportunidad de decisión identificada por partida, evento o ventana, actor y perspectiva. Un turno puede contener varias decisiones. Una línea es una secuencia de acciones y respuestas, no necesariamente una única carta. Un evento automático no es una decisión si el jugador no dispone de elección relevante.

Para cada oportunidad conservar estado previo, historia disponible, acción observada, alternativas consideradas, condiciones de legalidad, respuestas plausibles, estado posterior observado (si existe), valoración ex ante y revisión posterior separada.

El pase, la omisión y el orden de acciones pueden ser decisiones. Si el replay no registra oportunidades declinadas, no fabricar un conjunto exhaustivo de acciones legales ni afirmar que el jugador rechazó una opción que quizá no estaba disponible.

## 4. Diccionario estratégico y matriz de operacionalización

La siguiente matriz identifica los conceptos a estudiar y cómo podrían traducirse a datos. Los identificadores son estables para facilitar referencias futuras en specs. Los proxies son candidatos: no son columnas aprobadas ni mediciones ya implementadas.

**Clases de evidencia:** O = observable si la fuente lo contiene; D = derivable mediante cálculo o reglas verificadas; I = inferido mediante hipótesis/modelo; H = requiere juicio humano inicial. Un concepto puede combinar varias clases. La prioridad P0 indica revisar en el piloto; P1 ampliar cuando el dato lo permita; P2 investigación avanzada. No implica calendario de implementación.

### 4.1. Estado, posición y puntuación

| ID / concepto | Significado y razón estratégica | Proxy o anotación candidata | Datos mínimos | Clase / prioridad | Limitación |
|---|---|---|---|---|---|
| DK-01 Score / score clock | Puntos y horizonte efectivo de cierre; determina la urgencia. | Diferencia de puntos; puntos restantes según reglas; ventanas plausibles de puntuación. | Marcador, condiciones de cierre, posiciones y turno. | O/D/I · P0 | Distancia aritmética no equivale a turnos reales hasta ganar. |
| DK-02 Battlefield occupation | Ocupación de ubicaciones de puntuación; capacidad presente de reclamar o defender puntos. | Ubicaciones ocupadas/controladas, historial de conquista/hold. | Unidades, ubicaciones, eventos y reglas. | O/D · P0 | No implica que el control sea sostenible. |
| DK-03 Board presence | Capacidad global de disputar, reforzar y reconstruir, incluida la base. | Might por zona, unidades movilizables, opciones de refuerzo verificadas. | Instancias, zonas, estados, efectos y recursos. | O/D/I · P0 | Might total omite timing, sinergias y respuestas. |
| DK-04 Terminal threat | Posibilidad de cerrar o sufrir una derrota inmediata. | Secuencia terminal candidata y auditoría de respuestas. | Estado completo relevante, reglas, recursos, visibilidad. | D/H · P0 | No declarar ausencia de lethal por una búsqueda incompleta. |
| DK-05 Continuation value | Calidad de futuros alcanzables, no solo el tablero inmediato. | Perfil cualitativo de continuaciones favorables y desfavorables. | Estado, alternativas, respuestas y matchup. | I/H · P0 | No es probabilidad calibrada ni observable directamente. |

### 4.2. Economía y conversión de recursos

| ID / concepto | Significado y razón estratégica | Proxy o anotación candidata | Datos mínimos | Clase / prioridad | Limitación |
|---|---|---|---|---|---|
| DK-06 Resource potential | Valor contextual de un recurso por las posibilidades que habilita. | Recursos disponibles por tipo; usos útiles antes del cierre estimado. | Recursos, cartas, turno, plan. | O/I/H · P0 | Acumular no garantiza convertir. |
| DK-07 Resource conversion | Transformación de recursos en puntos, desarrollo, información o restricción. | Coste por secuencia y efectos realizados por separado. | Estado anterior/posterior, pagos, acciones. | O/D/H · P0 | No sumar cartas, runas y puntos con unidades incompatibles. |
| DK-08 Conversion efficiency | Calidad de la ventaja obtenida frente al coste estratégico. | Comparar líneas con objetivo equivalente, recursos y continuación preservada. | Alternativas, costes, efectos y respuestas. | I/H · P1 | El coste de oportunidad es contrafactual. |
| DK-09 Hand texture | Composición, oportunidad temporal y complementariedad de la mano. | Roles de cartas, jugabilidad, cobertura de amenazas, redundancia. | Mano conocida, catálogo, recursos, matchup. | D/I/H · P0 | Mano rival oculta: no inferir roles exactos sin evidencia. |
| DK-10 Realized/unrealized advantage | Diferencia entre ventaja ya materializada y potencial pendiente. | Puntos y efectos obtenidos; recursos/acciones necesarios para convertir potencial. | Estado, historial, opciones futuras. | O/I/H · P0 | El potencial depende del horizonte y la disrupción. |
| DK-11 Leverage | Hacer útiles nuestros recursos mientras impedimos el uso óptimo de los del rival. | Intercambios que fuerzan gasto de recursos críticos o ventanas incómodas. | Costes, alternativas y plan rival. | I/H · P1 | Un intercambio barato no siempre es estratégicamente superior. |

### 4.3. Información e incertidumbre

| ID / concepto | Significado y razón estratégica | Proxy o anotación candidata | Datos mínimos | Clase / prioridad | Limitación |
|---|---|---|---|---|---|
| DK-12 Known/hidden information | Separar hechos públicos, privados conocidos e hipótesis. | Máscaras de visibilidad y momento de revelación. | Eventos, actor, información conocida. | O/D · P0 | La vista omnisciente posterior no es la vista del jugador. |
| DK-13 Continuation range | Conjunto de líneas rivales plausibles dada la información actual. | Hipótesis de respuestas, recursos requeridos y evidencia a favor/en contra. | Decklist conocida o supuestos, historial, recursos, reglas. | I/H · P0 | No reducir el rango a una sola mano supuesta. |
| DK-14 Information gain | Cambio de incertidumbre provocado por acciones observadas. | Cambio cualitativo del rango; reducción de entropía solo si hay distribución válida. | Rango previo/posterior, observación y método de inferencia. | I/H · P1 | No jugar una carta puede ser compatible con tenerla. |
| DK-15 Signaling / strategic grammar | Las acciones tienen significado según contexto y expectativas compartidas. | Pases, compromisos costosos, desviaciones de patrones esperados y explicaciones alternativas. | Historial, fase, recursos, planes plausibles. | I/H · P1 | Acción atípica no equivale a error ni revela intención cierta. |
| DK-16 First-in | Comprometerse antes y revelar la distribución de recursos al rival. | Orden de compromisos, información revelada y ventanas de respuesta. | Secuencia, ubicación, prioridad, recursos. | O/I/H · P1 | Actuar primero también puede ser necesario por el score clock. |

### 4.4. Control de futuros y presión

| ID / concepto | Significado y razón estratégica | Proxy o anotación candidata | Datos mínimos | Clase / prioridad | Limitación |
|---|---|---|---|---|---|
| DK-17 Decision Space | Alternativas estratégicamente relevantes, no todas las acciones legales. | Conjunto parcial de líneas candidatas, cobertura por respuesta y calidad cualitativa. | Estado, información, reglas, alternativas. | I/H · P0 | Contar acciones legales no mide opciones buenas. |
| DK-18 Flexibility | Capacidad de mantener varias continuaciones útiles ante diferentes respuestas. | Escenarios cubiertos, recursos preservados, dependencia de un robo concreto. | Mano, recursos, estado, respuestas. | I/H · P0 | Sacrificar flexibilidad puede ser correcto para ganar ahora. |
| DK-19 Tempo | Ventaja que obliga al rival a gastar recursos/turnos futuros en recuperar terreno. | Respuestas exigidas, retrasos de desarrollo, acciones de recuperación. | Secuencia, recursos y plan de referencia. | I/H · P0 | No equivale a Might o número de cartas jugadas. |
| DK-20 Initiative | Capacidad de imponer la siguiente cuestión estratégica que el rival debe resolver. | Quién presenta una amenaza que requiere respuesta; tipo de respuesta. | Amenazas, score clock, continuaciones. | I/H · P0 | No confundir con turno activo o prioridad reglamentaria. |
| DK-21 Pressure / restriction | Reducción de las buenas alternativas rivales. | Comparar continuaciones viables antes/después, amenazas representadas. | Estado, alternativas rivales, información. | I/H · P0 | Las alternativas no observadas dependen del modelo. |
| DK-22 Normal line | Secuencia preferida de una baraja cuando no está obligada a desviarse. | Plan de referencia por fase, matchup y recursos. | Decklist, testing, conocimiento revisado. | H/I · P0 | No es necesariamente la acción más frecuente. |
| DK-23 Forced deviation | Respuesta que se aparta de la línea natural por una amenaza concreta. | Línea esperada vs respuesta observada; causa propuesta. | Plan de referencia, amenaza, respuesta y alternativas. | I/H · P0 | Puede ser adaptación óptima, no un error. |
| DK-24 Plan damage | Pérdida de coherencia o valor futuro del plan rival por la desviación. | Desarrollo retrasado, recursos críticos desviados, ventanas perdidas. | Línea normal, respuesta real y consecuencias plausibles. | I/H · P1 | No conocemos directamente el futuro alternativo. |
| DK-25 Threat quality | Eficacia de una amenaza considerando coste, timing, respuesta y seguimiento. | Respuestas limpias/incómodas/de castigo y coste de crear/contestar. | Amenaza, recursos, rango, plan. | I/H · P1 | Una amenaza grande puede ser fácil de responder. |
| DK-26 Risk profile | Distribución de futuros desfavorables y severidad de sus consecuencias. | Ramas de castigo, gravedad, plausibilidad y recuperación. | Alternativas, respuestas, horizonte, creencias. | I/H · P0 | No asignar porcentajes sin calibración; seguridad no siempre maximiza victoria. |
| DK-27 Bad win | Éxito inmediato que crea una continuación peor que una alternativa realista. | Ganancia local observada y comparación ex ante de futuros. | Estado, línea jugada, alternativas, respuestas. | I/H · P0 | No etiquetar por el resultado posterior únicamente. |

### 4.5. Matchups y objetivos

| ID / concepto | Significado y razón estratégica | Proxy o anotación candidata | Datos mínimos | Clase / prioridad | Limitación |
|---|---|---|---|---|---|
| DK-28 Objective / alignment | Prioridades intermedias que acercan a la condición final de ganar. | Objetivo declarado/inferido, plazo, línea y coherencia. | Matchup, estado, plan propio y rival. | H/I · P0 | No imponer pesos universales por arquetipo. |
| DK-29 Inevitability | Quién mejora relativamente si transcurre tiempo sin intercambio decisivo. | Horizonte de estabilización, amenazas futuras, capacidad de desarrollo. | Decklists, puntos, motores, recursos, opciones. | H/I · P0 | Cambia durante la partida y depende de la carrera de puntos. |
| DK-30 Dynamic role | Quién debe ejercer presión y quién puede esperar o negar. | Rol actual por actor y evento de transición, justificación. | Score clock, inevitabilidad, amenazas, interacción. | H/I · P0 | No fijar rol por etiqueta aggro/control. |
| DK-31 Point tempo | Ventaja en la carrera de puntos que altera la obligación de actuar. | Cambio en ventanas de cierre y urgencia relativa tras puntuar. | Marcador, posiciones, reglas, respuestas. | D/I/H · P0 | El mismo punto tiene efectos diferentes según contexto. |
| DK-32 Card contextual value | Contribución marginal de una carta a una función estratégica. | Rol, objetivos habilitados, alternativas, timing, resultados contextualizados. | Carta, baraja, matchup, mano, acciones, estado. | I/H · P1 | Win rate al jugarla no mide su efecto causal. |
| DK-33 Synergy / sequence | Complementariedad de cartas y orden de uso para alcanzar una línea. | Coocurrencia funcional, requisitos y ventanas de ejecución. | Cartas, recursos, eventos, reglas. | D/I/H · P1 | Coocurrencia estadística no prueba sinergia. |
| DK-34 Strategic model error | Interpretación equivocada del plan, rol o restricciones del rival. | Predicción previa, evidencia contradictoria, modelo alternativo. | Anotaciones previas, acciones, matchup, revisión. | H/I · P1 | El comportamiento observado no permite leer intenciones privadas con certeza. |

## 5. Conocimiento del matchup y valor contextual de cartas

Cada matchup debe versionarse por decklist propia, versión rival o rango de listas, formato/reglas y situación preboard/postboard. El mismo campeón no implica la misma baraja. La fase de juego debe definirse por objetivos y estado además de por turno.

### 5.1. Ficha de matchup (plantilla conceptual)

| Campo | Qué se documenta |
|---|---|
| Plan propio y rival | Cómo convierte cada baraja recursos en victoria; fuentes de evidencia. |
| Línea natural por fase | Desarrollo, puntuación, protección, motor y cierre esperados. |
| Reloj e inevitabilidad | Quién necesita acelerar y en qué condiciones cambia. |
| Amenazas y ventanas | Qué hay que responder, cuándo y con qué recursos. |
| Roles dinámicos | Condiciones que justifican presionar, esperar o transicionar. |
| Cartas prioritarias | Función, contexto, alternativas y condición de relevancia. |
| Mulligan / sideboard | Hipótesis por plan, posición inicial y lista; validación pendiente. |
| Respuestas plausibles | Líneas limpias, incómodas y de castigo para decisiones recurrentes. |
| Evidencia / incertidumbre | Partidas, anotaciones, versión, desacuerdos y condiciones de revisión. |

### 5.2. Ficha de carta

Separar propiedades oficiales verificables (identidad, coste, texto, tipo, efectos) de roles estratégicos propuestos (amenaza, protección, interacción, desarrollo, consistencia, conversión, cierre, disrupción). Una carta puede desempeñar varios roles según el matchup y el momento. Para cada rol registrar qué línea habilita o niega, requisitos, cuándo pierde valor, alternativas y evidencia.

No mezclar el valor de incluir una carta en la lista con el de robarla, mantenerla en el mulligan, jugarla o reservarla. Son decisiones y poblaciones distintas. Un efecto causal exige controlar selección y contexto; no se puede atribuir a la carta todo el resultado de las partidas donde fue jugada.

### 5.3. Ejemplo conceptual (no matchup real validado)

Una carta de interacción puede ser más valiosa conservada si protege una futura línea crítica, o más valiosa jugada ahora si evita una ventana de cierre rival. Su coste impreso no cambia; sí cambia su coste de oportunidad. La recomendación debe explicar qué plan protege o impide, no limitarse a indicar que es una carta importante.

## 6. Evaluación de líneas: Strategic Quality Profile (SQP)

Adaptación del capítulo 9 de Ferreira. Comparar líneas en la misma perspectiva y estado inicial. Registrar para cada una su acción, legalidad, coste, propósito, respuesta limpia, respuesta incómoda y rama de castigo relevantes. Estas categorías no son necesariamente exhaustivas ni mutuamente excluyentes; marcar no aplicable o desconocido y explicar por qué.

| Componente | Pregunta de revisión | Conceptos vinculados |
|---|---|---|
| State value | ¿Qué posición y futuros produce la línea? | DK-01–05, DK-27 |
| Conversion | ¿Qué recursos transforma en valor y qué deja sin convertir? | DK-06–11 |
| Information | ¿Qué aprende/revela el jugador y qué incertidumbre permanece? | DK-12–16 |
| Flexibility | ¿Qué continuaciones útiles conserva ante respuestas plausibles? | DK-17–18 |
| Restriction | ¿Qué opciones relevantes le elimina al rival? | DK-19–25 |
| Alignment | ¿Contribuye al objetivo real y al rol actual? | DK-28–34 |
| Risk | ¿Qué castigos plausibles existen y qué gravedad tienen? | DK-26 |

Usar inicialmente comparaciones cualitativas por componente (`favorable`, `desfavorable`, `similar`, `conditional`, `unknown` respecto a la alternativa y con explicación). No sumar las categorías, no convertirlas automáticamente en porcentajes ni fijar pesos. El componente decisivo puede variar entre posiciones y los componentes se solapan.

### 6.1. Veredicto y confianza

| Etiqueta de decisión | Condición |
|---|---|
| `best_among_reviewed` | Preferida entre las alternativas revisadas bajo supuestos explícitos. No garantiza óptimo global. |
| `reasonable` | Coherente con el objetivo; no hay evidencia sólida de una alternativa materialmente superior. |
| `improvable` | Se identifica alternativa plausible superior, con incertidumbre o diferencia limitada. |
| `error` | Evidencia suficientemente sólida de una alternativa legal y materialmente mejor o un fallo táctico verificable. |
| `indeterminate` | Falta evidencia, hay conflicto entre revisores o la preferencia cambia con supuestos no resueltos. |

Separar etiqueta, severidad (`low`, `medium`, `high`, `unknown`) y confianza (`low`, `medium`, `high`). La severidad representa impacto estimado, no grado de certeza. No usar umbrales numéricos aún. La confianza aumenta con reglas verificadas, información suficiente, estabilidad frente a supuestos, testing y acuerdo independiente; no con la seguridad verbal del LLM.

Todo veredicto no indeterminado debe contener: alternativa comparada, razón estratégica dominante, evidencia, supuesto decisivo, condición de reversión y nivel de confianza. Una **Reversal Condition** identifica qué hecho o resultado de testing haría cambiar la preferencia.

### 6.2. Ejemplo de revisión (ficticio, sin cartas ni reglas específicas asumidas)

Estado: lideramos por un punto, controlamos un battlefield y podemos intentar otro. El rival dispone de recursos y nuestra base está poco desarrollada. Comparamos dos líneas cuya legalidad se presupone solo para el ejemplo.

| Aspecto | A: disputar ahora | B: preservar recursos y desarrollar |
|---|---|---|
| Ganancia inmediata | Posible punto adicional | Mejora de base, sin punto inmediato |
| Conversión | Compromiso alto para conseguir posición | Inversión para mantener respuestas futuras |
| Flexibilidad | Menor si consume la interacción | Mayor si quedan respuestas útiles |
| Restricción | Puede acelerar obligación rival de actuar | Puede mantener interacción representada |
| Riesgo | Respuesta rival que castiga el compromiso | El rival se beneficia de esperar o cierra antes |

Conclusión provisional: B si no hay cierre propio verificable, el rival no amenaza cierre inmediato y el tiempo no le beneficia más. Preferir A podría ser correcto si cambia decisivamente el score clock o si esperar activa el motor rival. Sin información concreta no etiquetamos A como error. La lección es distinguir el valor de puntuar ahora del valor de mantener una continuación útil.

## 7. Taxonomía de errores y buenas decisiones

Separar dos ejes: **qué decisión se tomó** y **qué mecanismo estratégico falló**. Permitir múltiples mecanismos, un mecanismo principal cuando pueda justificarse y ausencia de etiqueta cuando no existe evidencia. La clasificación sirve para orientar entrenamiento; no para atribuir automáticamente culpa a cada pérdida.

### 7.1. Tipo de decisión (eje descriptivo)

| ID | Tipo |
|---|---|
| DT-01 | Mulligan |
| DT-02 | Desarrollo y selección de cartas |
| DT-03 | Secuenciación, timing y prioridad |
| DT-04 | Asignación y uso de recursos |
| DT-05 | Movimiento, posicionamiento y combate |
| DT-06 | Interacción, objetivos y respuestas |
| DT-07 | Pase, espera o compromiso |
| DT-08 | Plan de partida y transición de rol |
| DT-09 | Sideboard y construcción |
| DT-10 | Cierre o prevención de cierre |
| DT-99 | Otro / desconocido |

### 7.2. Mecanismo estratégico (eje diagnóstico)

| ID | Error candidato | Evidencia mínima y ejemplo | Concepto |
|---|---|---|---|
| ER-01 | Error táctico/reglas | Secuencia legal ignorada o cálculo incorrecto verificado. | DK-04 |
| ER-02 | Error de jerarquía | Victoria inmediata demostrable omitida por preservar ventaja futura. | DK-04 |
| ER-03 | Error de objetivo/rol | Elegir un objetivo incompatible con el reloj o plan, con alternativa justificada. | DK-28–31 |
| ER-04 | Error de conversión | Recursos útiles no convertidos a tiempo o gasto innecesario frente a alternativa equivalente. | DK-06–11 |
| ER-05 | Error de información | Inferencia injustificada que cambia la elección; reconstruir evidencia ex ante. | DK-12–16 |
| ER-06 | Error de flexibilidad | Eliminar opciones útiles sin ganancia suficiente. | DK-17–18 |
| ER-07 | Error de presión/iniciativa | Ceder línea favorable al rival cuando podía restringirse con coste razonable. | DK-19–25 |
| ER-08 | Error de riesgo | Exposición a castigo previsible con alternativa superior; no basta con que ocurra el castigo. | DK-26 |
| ER-09 | Bad win / error de continuación | Ganancia local con futuro inferior a una línea realista disponible. | DK-27 |
| ER-10 | Error de modelo de matchup | Supuesto estratégico refutado sobre plan o amenazas del rival. | DK-34 |
| ER-11 | Oportunidad no aprovechada | Castigo o ventaja material no identificada, demostrando alternativa. | DK-17, DK-25 |
| ER-99 | Indeterminado | Evidencia incompleta o explicación no contrastable. | — |

Registrar decisiones correctas, buenas adaptaciones y situaciones difíciles sin error. Un rival obligado a tomar una línea desfavorable puede haber elegido bien entre las opciones restantes. Localizar la decisión anterior que restringió sus opciones es una hipótesis a revisar, no una atribución causal automática.

## 8. Implicaciones para datos y Machine Learning

### 8.1. Separación de observaciones, inferencias y etiquetas

| Capa conceptual | Ejemplos | Tratamiento |
|---|---|---|
| Observación | Puntos, cartas reveladas, unidades, pagos, eventos. | Trazabilidad a fuente y orden temporal. |
| Variable derivada | Diferencia de puntos, Might por zona, recursos consumidos. | Fórmula, versión y condiciones de cálculo. |
| Hipótesis estratégica | Rol, presión, línea natural, probabilidad de respuesta. | Evidencia, perspectiva, método y limitaciones. |
| Etiqueta de revisión | Veredicto, tipo de error, severidad, confianza. | Revisor, alternativas, criterio, versión y desacuerdos. |
| Resultado posterior | Ganador, respuesta real, eventos posteriores. | Evaluación retrospectiva separada; no feature ex ante. |

Empezar por variables simples y reproducibles. Añadir proxies complejos solo si muestran utilidad y pueden definirse sin circularidad. Por ejemplo, no usar una estimación de valor futuro derivada del resultado de la misma partida como entrada para predecir su victoria; tampoco entrenar un detector de errores con la misma valoración humana que constituye su etiqueta.

### 8.2. Preguntas de modelado futuras

- Valor de estado V: estimar resultado desde información disponible en una perspectiva y momento. Una predicción describe condiciones y políticas presentes en los datos, no juego óptimo.
- Valor de acción Q: comparar futuros de acciones alternativas bajo supuestos sobre respuestas y continuación. Los replays contienen solo una rama realizada; no identifican por sí solos efectos contrafactuales.
- Inferencia rival: estimar plausibilidad de respuestas usando historial y conocimiento del matchup; actualizar creencias ante evidencia. No aprender una «mano verdadera» a partir de cartas reveladas posteriormente como si fueran conocidas antes.
- Valor contextual de carta: distinguir asociaciones predictivas, explicaciones del modelo y efectos causales. SHAP, si se utiliza, no prueba causalidad.
- Priorización de revisión: estimar diferencia de valor respecto a la mejor alternativa considerada solo cuando las estimaciones sean comparables y fiables; inicialmente usar severidad cualitativa.

Estas preguntas son una formulación del dominio, no una selección de modelos. El diseño de experimentos se tratará en `ML_STRATEGY.md`.

### 8.3. Requisitos de la siguiente investigación de datos

| Prioridad | Información a verificar | Motivo / alternativa si falta |
|---|---|---|
| P0 | Orden de eventos, turnos, actor, ventana y estado previo. | Reconstrucción de decisiones; si falta, usar snapshots manuales. |
| P0 | Puntuación, unidades, ubicaciones, recursos y efectos relevantes. | Estado y verificación táctica; limitar análisis a hechos recuperables. |
| P0 | Cartas propias conocidas y visibilidad temporal de información. | Evitar hindsight; no evaluar una perspectiva que no pueda reconstruirse. |
| P0 | Acciones de respuesta, pases y oportunidades registradas. | Alternativas e inferencia; si faltan, anotar manualmente sin afirmar exhaustividad. |
| P0 | Identificación/versionado de cartas y reglas. | Legalidad y reproducibilidad; separar formatos/versiones. |
| P1 | Decklists, sideboard, mulligan, historial de revelaciones. | Matchup y rango; utilizar hipótesis explícitas cuando se desconozcan. |
| P1 | Resultado, metadatos de partida y jugador. | Validación histórica; guardar separados de features ex ante. |
| P1 | Capacidad de almacenar anotaciones y fuentes. | Revisión humana y aprendizaje reproducible. |

La obtención y tratamiento de datos queda condicionada a revisar permisos y condiciones de uso. No se supone que el uso local permita cualquier captura, simulación o análisis del meta. No se propone implementar un motor automático de reglas como parte del MVP.

## 9. Validación manual y criterios de aceptación

Antes de automatizar juicios se probará este vocabulario sobre partidas autorizadas. Propuesta de piloto (no muestra estadística de entrenamiento): inspeccionar 3–5 replays y revisar al menos 10 decisiones reales en la fase 0.4, incluyendo aciertos, errores sospechados, posiciones ambiguas, una amenaza de cierre si existe y situaciones con roles diferentes. Si no aparecen casos terminales, usar ejercicios separados y marcarlos como tales.

Flujo mínimo de revisión, inspirado en la hoja de trabajo del libro (p. 108):

1. Congelar estado y perspectiva sin consultar lo ocurrido después.
2. Comprobar oportunidades terminales y amenazas; anotar alcance y legalidad.
3. Identificar objetivos, rol y quién se beneficia de esperar.
4. Proponer alternativas realistas, incluyendo la acción observada si está disponible.
5. Revisar respuestas plausibles, costes y continuaciones mediante SQP.
6. Registrar veredicto, confianza, severidad, evidencia y condición de reversión.
7. Solo después, revelar la continuación real, contrastar y registrar cambios por separado.

Si es viable, un segundo revisor analizará independientemente las mismas situaciones antes de conocer el veredicto del primero. Registrar discrepancias y causas; el consenso es evidencia de consistencia, no verdad absoluta. No borrar la valoración inicial al actualizarla. El protocolo detallado, plantillas y resultados se incorporarán en `STRATEGIC_REVIEW_FRAMEWORK.md`.

### 9.1. Criterios para aprobar la fase 0.2

- Definición explícita de buena decisión, posición favorable y prioridad terminal.
- Separación de hechos, información disponible e interpretaciones.
- Matriz de conceptos con proxy, requisitos de datos, naturaleza de evidencia y limitación.
- Taxonomía que distingue acción, mecanismo, severidad y confianza.
- Perfil de evaluación que incluye alternativas, supuestos y condiciones de reversión.
- Dependencias y preguntas para las fases 0.3–0.5 documentadas.
- Aprobación del usuario sobre el alcance conceptual; no se exige validar empíricamente todavía las métricas candidatas.

Los seis primeros criterios se encuentran desarrollados en esta versión. Queda pendiente su aprobación y refinamiento tras la investigación de fuentes y el piloto. La validación empírica no se considera completada por generar este documento.

## 10. Decisiones y cuestiones abiertas

| ID | Decisión propuesta o incertidumbre | Resolución prevista |
|---|---|---|
| DDK-01 | Usar tres representaciones conceptuales Game/Belief/Strategic State. | Confirmar al inspeccionar replays; no impone tres tablas físicas. |
| DDK-02 | Empezar por comparación cualitativa SQP sin puntuación global. | Aprobar en 0.2 y probar en 0.4. |
| DDK-03 | Usar oportunidad de decisión, no turno, como grano analítico principal. | Verificar granularidad real en 0.3. |
| DDK-04 | Baraja, versión, plataforma, matchups y disponibilidad de revisores no confirmados. | Resolver con el usuario antes del piloto. |
| DDK-05 | No se conocen cobertura, calidad y permisos de las fuentes. | Resolver en 0.3; reducir alcance si es necesario. |
| DDK-06 | Proxies y etiquetas no validados; posible solapamiento y sesgos. | Contrastar en 0.4; diseñar experimentos en 0.5. |
| DDK-07 | No hay fórmula universal de tempo, presión o calidad de estado. | Investigar por concepto; evitar pesos arbitrarios. |

## 11. Referencias y mantenimiento

- `PROJECT_VISION.md` v1.0 (2026-12-07), especialmente principios 5, alcance 9 y criterios de éxito 10.
- Mateo Ferreira (2026), *The Mathematics of Winning Positions: A Strategic Framework for Competitive Riftbound*. Capítulos 1 (pp. 10–17), 2 (18–23), 3 (24–30), 4 (31–47), 5 (48–57), 6 (58–66), 7 (67–75), 8 (76–84), 9 (85–103), glosario y hoja de revisión (106–108), limitaciones (109). El caso de Utrecht se desarrolla en pp. 98–105 incluyendo decklists. Las definiciones aquí son síntesis y las operacionalizaciones son propuestas propias del proyecto.
- Reglas oficiales y datos de cartas: fuentes y versiones concretas pendientes de documentar en 0.3.

Registrar cambios en definiciones, identificadores, criterios o proxies junto con evidencia y versión. No convertir una hipótesis estratégica en regla universal sin testing. Mantener el vocabulario común entre documentos, anotaciones y specs.

**Siguiente entregable:** `DATA_DISCOVERY.md` — determinar qué parte de este conocimiento puede reconstruirse a partir de los datos realmente disponibles.
