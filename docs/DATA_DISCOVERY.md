# RiftboundAnalyst — DATA_DISCOVERY

**Versión:** 0.2 · 2026-12-07  
**Fase:** 0.3 — Auditoría de replays y fuentes externas (validación integral del catálogo y autorización pendientes).  
**Alcance:** cuatro exportaciones nativas de RiftAtlas; investigación documental y pruebas parciales de acceso público a fuentes externas. No se ha implementado el producto.

## 1. Decisión preliminar

Adoptar el JSON de replay de RiftAtlas v2 como fuente primaria candidata. No se necesita una API de partidas para importar y estudiar estas muestras. Sí se necesita un catálogo de cartas versionado, reglas y anotaciones estratégicas. Una integración con fuentes externas de competición es posterior y está condicionada a permisos. No se presume autorización para desarrollar, entrenar o distribuir una aplicación por poder descargar un archivo.

## 2. Evidencia empírica

Se resolvieron las referencias internas `{r: índice}` de los nodos `o` (objeto) y `a` (array), partiendo de `root`. Todos los frames tienen `sequence` e `index` consecutivos desde cero en estas cuatro muestras.

| Sala | Juego | Leyendas (viewer / rival) | Frames | Último turno | Marcador viewer/rival | Resultado |
|---|---:|---|---:|---:|---|---|
| 35EYZ | 1 | Kennen / Ornn | 368 | 11 | 6/7 | Inferido: derrota, corroborado por winsByPlayerId al comenzar juego 2 |
| YVGEM | 2 | Kennen / Ornn | 259 | 11 | 6/4 | Inferido: victoria, corroborado por winsByPlayerId al comenzar juego 3 |
| L7EA9 | 3 | Kennen / Ornn | 462 | 15 | 7/7 | Derrota por concesión, explícita |
| GMDQK | 1 | Kennen / Mordekaiser | 49 | 3 | 0/1 | Victoria por concesión, explícita |

Total: 1.138 frames, 43 tipos de eventos, 5.046.110 bytes. Los tres juegos contra Ornn comparten `seriesStartedAt` y forman un BO3; GMDQK es un BO1 corto. No son cuatro matchups ni cuatro enfrentamientos independientes. La leyenda del usuario se deduce de `viewerPlayerId`; confirmar que Kennen será la baraja de estudio. Las muestras cubren únicamente dos matchups, no son suficientes para entrenar un predictor robusto.

Archivos de origen: `riftatlas-replay-35EYZ-1796639326632-1-1796639379851.json`, `riftatlas-replay-YVGEM-1796640346845-2-1796640447478.json`, `riftatlas-replay-L7EA9-1796641183804-3-1796641231430.json`, `riftatlas-replay-GMDQK-1796589680179-1-1796589702299.json`.

## 3. Contrato observado

- Replay: `replayId`, `viewerPlayerId`, `players`, `createdAt`, `completedAt`, `expiresAt`, `frames`, capacidades de perspectiva.
- Frame: `index`, `sequence`, `elapsedMs`, `actionType`, `state`, y cuando existen `actorPlayerId`, `activePlayerId`, `turnNumber`.
- State: `gameNumber`, `matchFormat`, `seriesStartedAt` cuando aplica, `phase`, `activeTurnStep`, `firstPlayerId`, `playerTurnCounts`, `players`, `chainEntries`, `chainResolveVotes`, `pendingBattlefieldConquerAssist`, `targetArrowsByPlayer`, `battlefieldScoredThisTurnByPlayer`, `mulliganPlaybackByPlayerId`, `bo3CompletedGames`, `winsByPlayerId`, `gameOutcome` cuando existe.
- Jugador: `deck`, `registeredDeck`, `submittedDeck`, `selectedBattlefieldCardCode`, `board`.
- Board: `hand`, `deck`, `deckPeek`, `runeDeck`, `runeArea`, `base`, `battlefieldA/B/C`, `battlefieldToken`, `trash`, `banished`, `champion`, `legend`, `score`, `floatingEnergy`, `floatingPower`, `handRevealToOpponent`.
- Instancia de carta: `id`, `cardCode`, `name`, `type`, `source`, `ownerPlayerId`, `exhausted`, `keywords` opcional, `hasWhenYouPlayMe`; en algunos estados `attachedToCardId`, `whiteCounter`, `customLabels`, `hidden`, `revealedToOpponent`.
- Decklist: `sections` con mainDeck, champion, legend, runes, battlefields, sideboard; `totals`, `raw`. Los cuatro archivos contienen listas completas de ambos participantes.

No confundir `cardCode` (identidad de catálogo) con `id` (instancia en una partida), ni el jugador activo con el actor. No se ha verificado una especificación oficial estable del esquema.

### Eventos

Se observan 190 `move_card`, 126 `rune_batch`, 81 `peek_deck_top`, 63 `chain_resolve`, 63 `toggle_exhausted`, 55 `payment_batch`, 53 `chain_set_resolve_vote`, 47 `move_cards_to_trash_batch`, 44 `battlefield_conquer_pass_focus`, 35 `battlefield_conquer_pass_response`, 36 `end_turn`, 33 `draw_cards`, 32 `battlefield_conquer_confirm`, 31 `chain_add`, 9 `rewind_last_action`, 8 `submit_mulligan`, 4 `submit_sideboard`, 2 `set_score` y 2 `concession`, entre otros. El log de cada estado llega a un máximo observado de 100 entradas; no usar el log final como historial completo. Deduplicar por identificador de entrada y conservar el orden de frames.

### Ejemplo verificable: 35EYZ, turno 1, frames 6–9

Frame 6: mano del viewer = Seal of Discord, Gust, Star-Crossed, Trifarian Captain, Cemetery Attendant; dos runas preparadas, base vacía. Frame 7: pago 2E, dos runas agotadas. Frame 8: Trifarian Captain pasa de mano a base, mano de cuatro cartas. Frame 9: aprobación de resolución. Es una secuencia de varios eventos técnicos para una decisión de juego; no demuestra que esa decisión fuera óptima.

### Sideboard

En YVGEM, entre primer y último frame, la lista principal de Kennen gana 2 An Offer You Can't Refuse, 1 Gust, 1 Rebuke y 1 Vex, Apathetic; salen 2 Boots of Swiftness, 1 Trifarian Captain, 1 Switcheroo y 1 Star-Crossed. En L7EA9 entran 2 Hunting Dog y salen 1 Tornado Warrior y 1 Traveling Merchant. Son deltas de listas registradas dentro de cada replay; no implican efectos causales sobre las victorias.

## 4. Cobertura del dominio

| Concepto | Fuente y aproximación | Estado |
|---|---|---|
| Marcador / score clock | Score, turno, oportunidades de puntuación; estas últimas requieren reglas | Parcial |
| Recursos y gasto | Runas, agotamiento, energía/poder, pagos | Observable; validar interpretación de costes |
| Board presence | Zonas, cartas, estados, equipamiento; Might y movilidad requieren catálogo y contexto | Parcial |
| Mano, mulligan, sideboard | Zonas, playback y deltas de listas | Observables; calidad estratégica inferida |
| Conversión | Cambios en recursos y puntos/posición | Proxy; no valor estratégico validado |
| Información | Revelaciones, cartas ocultas, deckPeek, pases | Parcial; reconstruir qué sabía cada jugador |
| Tempo / iniciativa | Secuencia de puntuación y respuestas | Inferencia; no equivalen a diferencia de puntos |
| Threat quality | Cartas, efectos, recursos, respuestas | Catálogo, reglas y revisión |
| Flexibilidad / decision space | Opciones plausibles y cobertura de respuestas | Revisión e inferencia; no lista de acciones legales |
| Plan damage / forced deviation | Comparación con línea normal del matchup | Contrafactual; no observado directamente |
| Inevitability / dynamic role | Reloj, desarrollo y modelo del matchup | Hipótesis contextual |
| Bad wins / error estratégico | Comparación de alternativas desde información disponible | Anotaciones, pruebas y revisión |
| Terminal-state priority | Puntos, recursos, reglas y posibles respuestas | Verificación humana inicialmente |
| Valor de cartas por matchup | Presencia, robo, uso y resultados | Requiere volumen, versiones, control de confusores |
| Meta | No representativo en estos replays | Fuente competitiva autorizada posterior |

## 5. Calidad, privacidad y prevención de leakage

Las manos de ambos jugadores y el orden registrado de mazos aparecen incluso sin revelación. Separar estado completo restringido de observaciones por jugador. Nunca utilizar cartas rivales ocultas, futuros robos, resultados, resúmenes futuros o identificadores que revelen esos datos como features de decisiones previas. Enmascarar también logs, flechas, deckPeek, cartas ocultas, y decklists rivales cuando no fueran conocidas. Conservar recuerdos de revelaciones anteriores solo si son deducibles. Las manos reales pueden servir de etiquetas para un modelo de inferencia, sujeto a permisos.

Nueve retrocesos observados: conservar historial bruto y reconstruir una línea canónica auditada, sin contar intentos deshechos como decisiones finales. No confundir los cambios de interfaz, pagos y resoluciones con decisiones independientes. Dos archivos carecen de `gameOutcome`: corroborar con resúmenes del BO3 y almacenar procedencia/confianza; nunca inferir ganador por marcador final únicamente. Distinguir abandono, concesión, desconexión y partida incompleta si la fuente lo permite. Excluir casos dudosos de entrenamiento. La concesión corta GMDQK no necesariamente refleja una posición ganadora.

El replay no es una prueba de legalidad, de que se hayan capturado todas las ventanas de prioridad ni de que el estado registrado sea correcto. Validar visualmente varias secuencias contra RiftAtlas y reglas de la fecha. No compartir replays crudos ni datos de rivales sin permiso; seudonimizar y excluir metadatos cosméticos/identificadores innecesarios. No subirlos a Git.

## 6. Fuentes complementarias y API

| Fuente | Necesidad | Decisión preliminar |
|---|---|---|
| RiftAtlas exportación nativa | Partidas | Primaria; importar localmente, sin API privada |
| Riot API | Catálogo y activos autorizados | Preferida para una aplicación aprobada; solicitar autorización |
| RiftHunt / OpenRift | Catálogo de cartas no oficial | RiftHunt candidato técnico principal; OpenRift contraste; sin autorización ni cobertura por carta verificada |
| Rules Hub oficial | Reglas, erratas, rulings | Referencia versionada |
| TopDeck.gg API | Torneos, decklists, enfrentamientos | Futura; sujeta a permisos y restricciones de meta |
| Anotaciones / testing | Calidad de decisiones y explicaciones | Indispensable; no sustituible por API |

El catálogo debe incluir identificador normalizado, nombre, tipo, dominios, coste de energía/poder, Might base, texto, keywords, edición, erratas y vigencia. Cruzar por `cardCode` normalizado, comprobando variantes, tokens y códigos no encontrados; se observaron 70 códigos distintos en instancias de cartas de zonas de jugadores, sin incluir necesariamente todos los códigos de listas o battlefields. No asumir cobertura 100%. Descargar un snapshot autorizado y trabajar offline; no consultar una API por frame.

## 7. Permisos y fuentes consultadas (2026-12-07)

- https://developer.riotgames.com/docs/riftbound — exige licencia escrita o clave específica de aplicación; la política general de aprobación incluye restricciones sobre automatización de reglas, audiencia personal y retención/publicación de datos definitorios del meta (no solo simuladores); exige activos oficiales para aplicaciones aprobadas.
- https://riftatlas.com/terms-of-service — revisar uso de replays, privacidad y límites; no se ha localizado autorización específica para entrenamiento en estos términos.
- https://riftatlas.com/changelog/2026/week/43 — exportación JSON nativa.
- https://riftatlas.com/privacy-policy — retención de replays de 6 horas o 90 días cuando un jugador es miembro de pago, según política.
- https://playriftbound.com/en-us/rules-hub/ — referencia de reglas.
- https://rifthunt.com/api/ — catálogo no oficial, bulk JSON documentado, sin clave; no equivale a licencia de Riot.
- https://openrift.app/developers — catálogo no oficial documentado.
- https://topdeck.gg/api/docs/ y https://topdeck.gg/developer-terms/ — documentación y condiciones de datos competitivos.

Se han consultado respuestas JSON públicas de RiftHunt (/sets y /cards/named?exact=Blind%20Fury); no se ha podido descargar el bulk completo ni se han obtenido licencias. No se ha encontrado documentación de API pública de replays soportada por RiftAtlas; no implica que no exista. Consultar a RiftAtlas y Riot sobre análisis privado postpartida, uso de manos ocultas, entrenamiento local y eventual distribución antes de implementar usos condicionados.

## 8. Arquitectura lógica candidata (sin implementación)

Bronze: exportaciones originales, hash, versión, procedencia, fecha y permisos.
Silver: replays, series, games, players seudonimizados, decks/versiones, frames, eventos, estados, instancias, observaciones por perspectiva y catálogo versionado.
Gold: métricas descriptivas, candidatos a decisiones, features temporales, anotaciones y resultados con procedencia.

Granos: replay/game; frame por replay y secuencia; carta por instancia y frame; decisión por segmento de eventos; anotación por decisión y revisor. Separar las tablas de observación de las etiquetas y resultados.

## 9. Siguiente paso y criterios de aceptación

1. Confirmar Kennen y versión de decklist como primer caso de estudio.
2. Resolver autorización de uso y seleccionar catálogo autorizado.
3. Auditar cobertura de códigos y datos de cartas; verificar 10 decisiones y 2 secuencias de rewind contra reproducción original.
4. Contrastar resultados con historial de RiftAtlas; registrar resultado, origen, confianza y modo de cierre.
5. Validar máscaras de visibilidad y que las features no acceden a estados futuros.
6. Aplicar revisión manual SQP a 10 decisiones, incluyendo buenas decisiones, errores y casos indeterminados. Registrar alternativas, evidencia, supuestos, condición de reversión y confianza.
7. Ampliar muestras: partidas completas, distintos rivales, matchups y versiones, con permisos. Separar entrenamiento y prueba por serie/partida y fecha.

**Estado:** viabilidad técnica inicial favorable; estudio documental de APIs completado y acceso parcial verificado. Cobertura por carta, permisos y volumen de entrenamiento aún no validados. Fase 0.3 no cerrada completamente.

## 10. Estudio ampliado del catálogo de cartas — 2026-12-07

### 10.1. Inventario real de códigos a enriquecer

Se recorrieron los nodos de objetos de los cuatro JSON v2 y se recogieron todos los valores string de `cardCode`, distinguiendo aquellos objetos que contienen `ownerPlayerId` (instancias). La ampliación respecto a la auditoría inicial incluye los códigos presentes en listas y otros objetos, no solo instancias. Esta extracción no certifica que no existan otros identificadores en campos de distinto nombre.

| Set | Códigos distintos totales | Códigos de instancias | Presencia en respuesta pública `/sets` de RiftHunt |
|---|---:|---:|---|
| OGN — Origins | 27 | 24 | Sí |
| SFD — Spiritforged | 22 | 17 | Sí |
| UNL — Unleashed | 10 | 9 | Sí |
| VEN — Vendetta | 12 | 8 | Sí |
| RAD — Radiance | 15 | 12 | Sí |
| Total | 86 | 70 | 5/5 sets |

No se observaron nombres diferentes para un mismo `cardCode` en los objetos examinados. Los 16 códigos adicionales respecto a instancias son OGN-224, OGN-294, OGN-298, RAD-020, RAD-041, RAD-166, SFD-023, SFD-212, SFD-213, SFD-217, SFD-221, UNL-169, VEN-015, VEN-040, VEN-061, VEN-131. El denominador de la prueba de cobertura inicial debe ser 86, no 70. La cobertura de sets no demuestra cobertura de cartas individuales.

### 10.2. Comparativa y elección técnica provisional

| Proveedor | Acceso y formato | Ventajas | Limitaciones |
|---|---|---|---|
| Riot Developer API | Clave específica o licencia escrita; portal oficial | Fuente autorizada si se aprueba el uso; cartas y reglas oficiales | Sin credenciales ni respuesta real disponible; no se ha comprobado el esquema ni la descarga masiva |
| RiftHunt | GET JSON público, sin clave; bulk de ~2 MB según documentación | Costes, Might, dominios, texto, identidad de carta e impresión; rulings separados | No oficial; cambios de esquema; derechos de Riot; bulk no descargado en esta sesión |
| OpenRift | GET JSON público para catálogo; /api/v1/catalog?langs=EN | Catálogo separado en cartas e impresiones, reglas históricas, ETag; alternativa para contraste | No oficial; catálogo de ~8 MB sin comprimir según documentación; respuesta no obtenida |
| Riftcodex | REST público según su sitio | Otra alternativa para contraste | No se ha auditado su cobertura actual ni su esquema; no seleccionado |

Decisión propuesta: RiftHunt es el candidato técnico para validar el enriquecimiento offline; OpenRift, candidato secundario para comprobaciones de discrepancias. Riot es la vía prioritaria de autorización y fuente definitiva si es aprobada. No integrar proveedores no oficiales en una aplicación sujeta a la política de Riot sin aclarar expresamente los derechos. No es necesario pagar por una API de cartas para probar un catálogo público cuando su uso esté autorizado. No usar precios, imágenes ni datos comerciales para este MVP.

### 10.3. Endpoints y evidencia efectiva

RiftHunt, base `https://api.rifthunt.com`:

| Endpoint | Objetivo | Estado |
|---|---|---|
| GET /sets | Inventario de sets | Respuesta JSON pública recuperada; incluye los cinco sets de la muestra |
| GET /cards/named?exact=Blind%20Fury | Comprobar estructura de ficha | Respuesta JSON recuperada; ficha de ejemplo ajena a la muestra |
| GET /cards/named?exact=Trifarian%20Captain | Probar carta real de muestra | No recuperada; no implica que la carta falte |
| GET /bulk/cards | Descarga masiva | Documentado; no recuperado |
| GET /bulk/rulings | Aclaraciones de cartas | Documentado; no probado |
| GET /cards/search?q=banned:any | Legalidad / fechas de prohibiciones | Documentado; no probado |

OpenRift: `https://openrift.app/api/v1/catalog?langs=EN`, `/api/v1/rules`, `/api/v1/rules/versions`, `/api/v1/sets`. Catálogo y sets no recuperados; documentación sí consultada. No interpretar los errores de acceso como indisponibilidad del proveedor. La ejecución local de peticiones HTTP falló por resolución DNS en el entorno de análisis; la navegación recuperó respuestas parciales. No se ha realizado un join real con un catálogo completo. Cobertura por código: **no medida**, no 0% ni 100%.

La ficha real de Blind Fury muestra `printing_id`, `oracle_id`, `riftbound_id` (ogn-025-298), `set` (ogn), `collector_number` (025), `energy` (4), `power` (2), `might` (null), `type`, `domains`, `keywords`, `rules_text` y `legalities`. Esto permite comprobar la estructura del endpoint individual, no la del archivo bulk. La documentación de bulk indica 1.732 impresiones y 1.112 cartas distintas a fecha de consulta; son cifras del proveedor, no un recuento propio.

### 10.4. Contrato lógico y claves de cruce

| Columna canónica | RiftHunt bulk (documentado) | RiftHunt ficha (observado/documentado) |
|---|---|---|
| card_code | set + num (candidato, validar variantes) | set + collector_number |
| provider_printing_id | printing_id | printing_id |
| provider_card_id | oracle_id | oracle_id |
| source_riot_id | riftboundId | riftbound_id |
| name | cleanName / name | oracle_name / name |
| card_type | type, supertype | type; subtipos según fuente |
| domains | domains | domains |
| energy_cost | energy | energy |
| power_cost | power | power |
| base_might | might | might |
| rules_text | text | rules_text |
| keywords | derivar del texto o fuente complementaria | keywords |
| legalities | No incluido según documentación | legalities |
| release_date | sets[].released | /sets |
| catalog_fetched_at | fetched | fecha de ingesta local |

Clave inicial: set en mayúsculas y número de coleccionista normalizado (con ceros y sufijos cuando correspondan). Ejemplo de formato: `RAD-129`, no un UUID del proveedor. La documentación advierte que `riftboundId` puede repetirse entre impresiones y que `num` comparte número entre variantes. No se permite escoger arbitrariamente el primer resultado. Resolver con identidad lógica, variante, nombre y edición; si hay conflicto semántico, poner en cuarentena. Conservar código original y tabla de aliases versionada. No eliminar sufijos de tokens o promociones indiscriminadamente. Separar identidad de carta, impresión, versión de reglas e instancia de partida.

Los valores nulos de coste o Might pueden ser legítimos según el tipo; no sustituir por cero automáticamente. Conservar dominios y restricciones de pago, texto original y erratas. El coste impreso y Might base no equivalen a coste efectivo ni fuerza efectiva: descuentos, equipamiento, efectos temporales y habilidades necesitan contexto y reglas.

### 10.5. Protocolo reproducible de validación (pendiente de ejecutar con catálogo autorizado)

1. Obtener la autorización aplicable. Descargar un único snapshot del proveedor autorizado; guardar origen, hora UTC, hash SHA-256, versión/ETag, fecha de ingesta del proveedor y estado HTTP. No guardar secretos en Git.
2. Comprobar estructura, número de filas, campos obligatorios y tipos. Versionar el esquema; distinguir bulk y ficha individual.
3. Normalizar códigos, separar identidades lógicas e impresiones, detectar conflictos y construir mapping de códigos sin multiplicar filas.
4. Hacer left join desde los 86 códigos de replay. Contar encontrados inequívocos, ambiguos y no encontrados por set. Fórmula de cobertura = códigos resueltos inequívocamente / 86. Objetivo de aceptación del piloto: 86/86, o excepciones documentadas con exclusión de análisis afectados. Informar por separado 70 códigos de instancias.
5. Revisar a mano al menos 10 cartas de diferentes tipos y sets con fuente oficial: nombre, coste energía/poder, Might si aplica, dominios, texto y erratas. Incluir Kennen VEN-155, Ornn SFD-189, Trifarian Captain RAD-129, Defy OGN-045, Sterak's Gage SFD-056, Gust OGN-169, Lightning Rush VEN-156, Scuttle Crab UNL-053, Chaos Rune OGN-166 y Ornn's Forge SFD-213.
6. Verificar cardinalidad de join: no aumentar el número de instancias/frame; registrar ausencias y discrepancias. Probar nulos, variantes, tokens y códigos desconocidos.
7. Conservar versiones de catálogo y reglas válidas en fecha de partida. Si falta histórico, marcar incertidumbre; no atribuir erratas actuales a partidas antiguas. No usar datos de futuro para features.

Descargas ilustrativas para ejecutar solo cuando esté autorizado, desde VS Code/terminal; no se han ejecutado con éxito aquí:

```bash
# Candidato técnico. Añadir contacto real al User-Agent si procede.
curl --fail --location --compressed -A 'RiftboundAnalyst/0.1' \
  'https://api.rifthunt.com/bulk/cards' -o cards.json
# Alternativa de contraste
curl --fail --location --compressed -A 'RiftboundAnalyst/0.1' \
  'https://openrift.app/api/v1/catalog?langs=EN' -o openrift_catalog.json
```

RiftHunt pide máximo una descarga completa diaria, cachear y moderar tráfico (aprox. 10 peticiones/s); OpenRift documenta caché de una hora y ETag. Para el piloto basta una descarga; futuras actualizaciones por nueva expansión/errata, con comprobación condicional cuando proceda. No hacer llamadas por frame ni enviar replays a los proveedores. No descargar imágenes masivamente.

### 10.6. Autorización: bloqueo de alcance, no solo técnico

La política específica actual de Riot (`https://developer.riotgames.com/policies/riftbound`) incluye entre los usos no aprobados aplicaciones de audiencia pequeña/personal y aplicaciones que publican o retienen datos definitorios del meta (incluye tasas de uso/victoria y diferenciales por matchup), además de restricciones a simulación con reglas automáticas. Su requisito de activos procedentes de Riot API y la exigencia de licencia escrita o clave específica impiden asumir que un catálogo público de terceros sea un sustituto autorizado. No limitar la restricción de meta a simuladores: la lista general es más amplia. La aplicación concreta postpartida, la investigación privada y el entrenamiento requieren aclaración; no hay aprobación verificada. Las condiciones de RiftHunt y OpenRift también reservan los derechos de Riot sobre cartas. El permiso de acceso técnico no concede derechos de entrenamiento, distribución ni reutilización de datos del rival.

Solicitar a Riot (https://support-developer.riotgames.com/) autorización o aclaración escrita para análisis postpartida privado y local, uso de catálogo y reglas, entrenamiento/validación ML, métricas personales y por matchup, retención de datos y eventual publicación. A RiftAtlas, aclarar uso de exportaciones propias para investigación, manos ocultas de oponentes, consentimiento/privacidad, entrenamiento y resultados derivados. No solicitar ni utilizar endpoints internos no documentados. No presumir que agregar/anonymizar los datos del meta elimina la restricción. Mantener el módulo de meta y el entrenamiento condicionado a estas respuestas. Si no se concede autorización, reconsiderar alcance o abandonar usos no autorizados.

### 10.7. Referencias de la ampliación

- https://rifthunt.com/api/ — endpoints, campos bulk, identificación de variantes y caché.
- https://api.rifthunt.com/sets — respuesta JSON pública recuperada, cinco sets de interés confirmados.
- https://api.rifthunt.com/cards/named?exact=Blind%20Fury — ejemplo JSON recuperado, no carta de la muestra.
- https://rifthunt.com/terms/ — condiciones, límites de acceso y derechos de Riot.
- https://openrift.app/developers — catálogo, reglas históricas, ETag y condiciones.
- https://riftcodex.com/ — alternativa REST, no auditada en detalle.
- https://developer.riotgames.com/docs/riftbound y https://developer.riotgames.com/policies/riftbound — requisitos de aprobación y alcance.

### 10.8. Decisión de paso a fase 0.4

Se puede preparar el protocolo conceptual de revisión estratégica y organizar las muestras existentes sin implementar el producto. La aplicación de datos reales para los usos condicionados exige aclarar permisos. Para el análisis manual, contrastar las cartas de las decisiones seleccionadas con el texto oficial vigente. La validación integral del catálogo es un criterio de aceptación abierto, no un resultado positivo de esta auditoría. No hace falta una API de RiftAtlas para el MVP; sí una fuente autorizada de catálogo y reglas. El modelo, los pesos y las decisiones definitivas de arquitectura siguen abiertos.
