# RiftboundAnalyst — Architecture

| Campo | Valor |
|---|---|
| Documento | `docs/ARCHITECTURE.md` |
| Versión | 0.1 |
| Fecha | 2026-12-07 |
| Fase | 0.6 — Diseño del producto y arquitectura |
| Estado | Arquitectura candidata para aprobación; sin implementación |
| Contrato funcional | `PRODUCT_REQUIREMENTS.md` v0.1 |

## 1. Objetivo, contexto y restricciones

Diseñar una aplicación local, reproducible y modular para importar replays autorizados, representar el estado registrado, reconstruir la información disponible por jugador, permitir revisiones estratégicas y desarrollar experimentos de ML progresivamente. El objetivo es aprender y explicar, no automatizar el juego. La arquitectura debe aportar valor sin un modelo entrenado ni LLM.

Base documental: `PROJECT_VISION.md` v1.0, `DOMAIN_KNOWLEDGE.md`, `DATA_DISCOVERY.md` v0.2, `STRATEGIC_REVIEW_FRAMEWORK.md` v0.1, `ML_STRATEGY.md` v0.1 y `PRODUCT_REQUIREMENTS.md` v0.1. Se mantienen los gates G0–G5 de ML. Las decisiones técnicas de este documento son propuestas; las tablas, módulos y contratos no existen aún.

Según la auditoría previa de RiftAtlas v2, cuatro replays contienen 1.138 frames, 43 tipos de eventos y 86 códigos de cartas incluyendo listas y battlefields; hay nueve retrocesos, manos ocultas de ambos jugadores, resúmenes de BO3 y resultados con procedencia heterogénea. Se puede partir de snapshots registrados, sin simular el juego para reproducirlo. No se dispone de contrato oficial estable del formato ni de cobertura de catálogo validada. Los cuatro juegos pertenecen a solo dos series. Kennen vs. Ornn es piloto provisional, no restricción del parser. SR-001 es una revisión exploratoria indeterminada, no ground truth.

Restricciones: CPU y almacenamiento local; sin servicios externos obligatorios, recomendaciones en directo, motor de reglas automático, cliente jugable ni acceso a APIs privadas. No enviar replays ni información privada a LLM remotos por defecto. Tratamiento de datos reales condicionado a permisos específicos (G0); no asumir excepción por uso personal. Diseño y tests sintéticos pueden avanzar mientras se aclara la autorización. No tratar esta arquitectura como autorización para ML, simulación o uso competitivo/meta.

## 2. Decisiones arquitectónicas propuestas

| ADR candidato | Decisión | Justificación | Alternativas / cuándo revisar |
|---|---|---|---|
| ADR-001 | Monolito modular Python | Un usuario, local, fácil de depurar y aprender | Servicios separados solo si aparecen necesidades de concurrencia/despliegue |
| ADR-002 | Bronze/Silver/Gold lógico con Parquet + DuckDB | Aprovecha patrones de Data Engineering sin infraestructura distribuida | SQLite como alternativa a catálogo transaccional; Spark solo si volumen medido lo justifica |
| ADR-003 | Replays por exportación local | Fuente candidata auditada; evita dependencia de API de partidas | Nueva fuente autorizada mediante adapter, no scraping privado |
| ADR-004 | Snapshots observados y deltas derivados | El replay contiene estados; evita resolver reglas para reproducirlos | Motor de simulación fuera de MVP y condicionado a nueva autorización |
| ADR-005 | Separación física/lógica de datos completos, observaciones y etiquetas | Reducir leakage y exposición de información privada | No usar un único dataset ancho con campos prohibidos |
| ADR-006 | CLI primero; UI local posterior (Streamlit candidato) | Validar el núcleo antes del frontend | FastAPI solo si hay consumidor independiente; frontend separado no necesario ahora |
| ADR-007 | Catálogo local versionado | Cruce reproducible y sin llamadas por carta | RiftHunt candidato técnico, OpenRift contraste, Riot vía oficial; selección y permisos pendientes |
| ADR-008 | Modelos independientes, registro y gates de aprobación | Baselines primero, explicaciones comparables | No redes neuronales/servicios MLOps sin evidencia |
| ADR-009 | Coach modular, sin orquestación multiagente inicial | Flujo estructurado y auditable; desarrollo multiagente es distinto | Evaluar orquestación si un caso concreto lo requiere |
| ADR-010 | Manifiestos, snapshots y publicación controlada | Idempotencia, trazabilidad y recuperación sin lakehouse complejo | Revisar con benchmark si snapshots completos crecen demasiado |

Registrar decisiones definitivas en `docs/decisions/` durante 0.7 y specs. No introducir todas las dependencias desde el primer commit.

## 3. Arquitectura lógica

```mermaid
flowchart TD
  A[replays locales autorizados] --> P[Ingestión y decoder v2]
  C[Catálogo y reglas autorizados] --> I[Ingestión de referencias]
  P --> B[Bronze: bytes y manifiestos]
  I --> B
  B --> N[Normalización y controles de calidad]
  N --> S[Silver restringida: estados completos y resultados]
  N --> K[Silver: catálogo y contexto versionados]
  S --> O[Projection: observaciones por actor y tiempo]
  K --> O
  O --> D[Decisiones y revisión manual]
  D --> R[Revisiones versionadas]
  O --> F[Gold: features y descriptivos]
  R --> L[Etiquetas estratégicas autorizadas]
  S --> L
  F --> M[Experimentos ML y evaluación]
  L --> M
  M --> G[Registro de modelos aprobados]
  O --> APP[Servicios de aplicación / CLI / UI local]
  R --> APP
  F --> APP
  G --> E[Evidence Builder]
  O --> E
  R --> E
  K --> E
  E --> H[Coach LLM futuro]
  H --> APP
```

La flecha S→L representa extracción controlada de etiquetas de resultado o manos objetivo cuando autorizada, nunca features. UI ex ante, coach y feature builder no tienen dependencia directa de estados completos ni resultados futuros. El backend de aplicación expone métodos diferentes para histórico, revisión ex ante y contraste ex post. La salida del histórico puede contener resultados, pero al iniciar revisión se entra en un contexto separado. Las revisiones entregadas al coach o a la UI ex ante deben estar filtradas por perspectiva, corte temporal y modo de revisión: ni las anotaciones ex post ni los resultados de precedentes se incorporan a features actuales. No confundir aislamiento de aplicación local con garantía criptográfica frente al propietario del ordenador.

### 3.1 Componentes y responsabilidades

| Componente | Responsabilidad | Entrada → salida | Requisitos |
|---|---|---|---|
| Ingestor | Descubrir archivos, manifiesto, permisos, hash, versión, cuarentena | bytes → import_attempt / replay | FR-001–004 |
| Decoder RiftAtlas | Resolver grafo de referencias y conservar estructura | JSON v2 → payload tipado | FR-003 |
| Canonicalizer | Identidades, BO3, duplicados, resultados, ramas y orden | frames → línea canónica trazable | FR-004/005/007 |
| Normalizer | Extraer estados, instancias, eventos, versiones de deck | payload → Silver | FR-006/009/010 |
| Catalog adapter | Importar snapshot autorizado y reconciliar códigos | catálogo → dim y mapping | FR-012 |
| Observation builder | Proyección por actor, cutoff y visibilidad | estado completo → observación allowlist | FR-011/017 |
| Decision segmenter | Candidatos y límites, corrección humana | eventos/observaciones → decisión | FR-013 |
| Review service | Protocolo SR/SQP, validación, revisiones y ex post | decisión + evidencia → anotación | FR-014–019 |
| Feature builder | Variables temporales y descriptivos | observaciones → datasets X | FR-020/101–108 |
| Label builder | Resultado, objetivos ocultos permitidos, preferencias | fuentes restringidas/revisiones → Y separado | FR-102/104/107/108 |
| ML trainer/evaluator | Splits, baselines, métricas, registro local | X/Y → artefactos y evaluación | FR-102–108/112 |
| Evidence builder / Coach | Consultar hechos, modelos aprobados y conocimiento | evidencia tipada → explicación y aprendizaje | FR-109/110 |
| Application service | Casos de uso CLI/UI, control de finalidad y errores | consultas/comandos → vistas | FR-001/008–020 |
| Data quality | Reconciliación, cobertura, validación y reportes | todos los niveles → incidentes | FR-018; NFR-003–006/010 |

Dependencias: dominio y contratos no importan infraestructura, UI ni ML; los adapters implementan interfaces; application coordina; interfaces externas llaman application. No hacer SQL arbitrario contra raw desde la UI. La capa de revisión no depende de entrenamiento; el entrenamiento no llama al LLM.

## 4. Estructura propuesta del repositorio

```text
RiftboundAnalyst/
├── README.md
├── AGENTS.md                          # 0.7
├── pyproject.toml                    # dependencias mínimas + grupos opcionales
├── .gitignore
├── docs/
│   ├── PROJECT_VISION.md
│   ├── DOMAIN_KNOWLEDGE.md
│   ├── DATA_DISCOVERY.md
│   ├── STRATEGIC_REVIEW_FRAMEWORK.md
│   ├── ML_STRATEGY.md
│   ├── PRODUCT_REQUIREMENTS.md
│   ├── ARCHITECTURE.md
│   ├── DEVELOPMENT_GUIDELINES.md      # 0.7
│   ├── ROADMAP.md                    # 0.7
│   ├── decisions/                    # ADRs
│   └── domain/                       # fichas de cartas/matchups con fuentes permitidas
├── specs/
│   └── 001-replay-ingestion/         # requirements.md, design.md, tasks.md
├── replays/                          # local, Git ignored salvo .gitkeep
│   ├── own/
│   └── contributed/
├── data/                             # local, Git ignored
│   ├── bronze/                       # manifiestos y originales autorizados
│   ├── silver/                       # snapshots normalizados / restricted / observations
│   ├── gold/                         # features, etiquetas segregadas y métricas
│   ├── quarantine/                   # incidentes y entradas permitidas en revisión
│   ├── manifests/
│   └── riftbound.duckdb              # metadatos/registro/revisiones
├── src/riftbound_analyst/
│   ├── domain/                       # tipos y contratos independientes
│   ├── ingestion/                    # adapters, decoder, permisos, hashing
│   ├── processing/                   # canonicalización y normalización
│   ├── catalog/                      # snapshots y mappings
│   ├── observations/                 # proyección temporal por actor
│   ├── decisions/                    # segmentación
│   ├── review/                       # SQP y anotaciones
│   ├── features/                     # Gold X
│   ├── models/                       # experimentos posteriores
│   ├── evaluation/                   # splits, métricas y gates
│   ├── coaching/                     # posterior
│   ├── storage/                      # interfaces/adapters DuckDB y Parquet
│   ├── application/                  # servicios de casos de uso
│   └── interfaces/                   # CLI y futura UI
├── notebooks/
│   ├── exploration/
│   └── experiments/
├── tests/
│   ├── fixtures/synthetic/
│   ├── unit/
│   └── integration/
├── artifacts/                        # local; modelos y ejecuciones, Git ignored
└── .agents/skills/                   # 0.7 o cuando se justifique
```

No crear paquetes vacíos solo por completar el árbol. Primera spec: domain, ingestion, storage, tests y CLI mínimos. Notebooks llaman funciones del paquete; no duplicar lógica productiva. `replays/` es la bandeja de originales del usuario, no la base analítica. Evitar doble copia innecesaria: Bronze puede referenciar por hash un original local inmutable o conservar una copia autorizada content-addressed según spec. No borrar/mover archivos de entrada automáticamente.

Reglas Git mínimas: ignorar `/replays/**` (salvo `/replays/.gitkeep`), `/data/`, `/artifacts/`, `.env`, entornos virtuales, caches y notebooks con salidas privadas. Mantener código, docs, specs, lockfile, fixtures sintéticas y configuraciones sin secretos. Usar chequeo de archivos antes del commit; .gitignore no protege archivos ya rastreados ni elimina historial. No copiar PDFs, catálogos, replays ni activos de terceros a Git sin permiso.

## 5. Modelo de datos lógico

Convenciones: claves opacas locales, timestamps UTC (mostrar local en UI), unidades declaradas, `schema_version`, `source_version`, `created_at` operativo separado de tiempo de juego, `unknown` explícito, no convertir ausente a cero. Las PK indicadas son lógicas; restricciones físicas y particiones se fijarán en specs. `canonical_game_id` representa juego, `series_id` enfrentamiento, `replay_id` exportación de origen, `source_replay_id` identifica su procedencia. No usar identificadores de jugador como feature por defecto. No confundir IDs de instancia con códigos de carta.

### 5.1 Bronze: origen inmutable y permisos

| Tabla/artefacto | Grano / clave | Campos centrales |
|---|---|---|
| `source_permissions` | fuente/contribución × finalidad × revisión | scope, status, evidencia, vigencia, restricciones, revocación; privado |
| `raw_replays` | fichero único (`sha256`) | ruta relativa, tamaño, formato, versión, importación, permiso, original autorizado |
| `import_attempts` | intento (`attempt_id`) | hash, parser_version, status, error_code, timestamps, snapshot publicado |
| `raw_card_catalog` | proveedor × snapshot (`catalog_version`) | hash, obtenido_at, licencia/permiso, formato y referencia local |
| `rule_sources` | fuente × versión | fecha efectiva, referencia, permiso, hash si almacenamiento permitido |

Estados de permisos: pending, granted, denied, revoked, expired; registrar por finalidad (revisión, análisis descriptivo, ML, divulgación, uso remoto). No basta un booleano global. La primera barrera debe ocurrir antes de generar derivados; no importar a Bronze un archivo cuyo almacenamiento no está permitido. Si la entrada ya se encuentra localmente, marcarla como no elegible sin copiarla. Los logs no incluirán secretos ni manos privadas.

### 5.2 Silver: entidades y observaciones

| Tabla lógica | Grano / clave | Campos centrales |
|---|---|---|
| `replays` | exportación (`replay_id`) | sha256, source_replay_id, viewer pseudónimo, capabilities, times, parser_version |
| `series` | enfrentamiento (`series_id`) | formato, fecha, identidad corroborada, número de juegos conocido, reglas/format version si conocidos |
| `games` | juego (`canonical_game_id`) | series_id, game_number, first_player, completion_status, canonical_source_replay_id, quality_status |
| `game_replays` | juego × exportación | evidencia de enlace, dedup_status, selección canónica, diferencias |
| `players` | participante seudonimizado (`player_id`) | identidad local; cross-source link solo si verificado/permitido |
| `game_players` | juego × jugador | asiento, leyenda, campeón, versiones de deck, perspectiva disponible |
| `game_outcomes` (restringida) | juego × revisión de evidencia | winner_id, termination_reason, evidence_ref, confidence, verified, adjudication_version |
| `decks` | composición/versionado (`deck_version_id`) | fingerprint canónico, leyenda, formato, origen, vigencia |
| `deck_cards` | deck_version × sección × card_code | count, printing/oracle mapping si válido; sección preservada |
| `game_deck_versions` (restringida) | juego × jugador × intervalo de frames | deck_version_id, kind: registered/submitted/effective, evidence_ref |
| `game_frames` (restringida) | replay_id × sequence | index, elapsed_ms, action_type, actor, active_player, turn, estado/ref, canonical_status |
| `game_events` (restringida) | replay_id × sequence × event_ordinal | tipo, actor, origen, destino, instancia, before/after, extracción y calidad |
| `game_states` (restringida) | replay_id × sequence | phase, active_turn_step, puntuación, recursos, cadena y referencias a snapshot |
| `card_instances` (restringida) | replay_id × sequence × instance_id × ubicación | código, owner/controller si conocido, zona, flags, attached_to, contadores, visibilidad |
| `player_observations` | observation_id = juego × perspectiva × cutoff × versión | campos públicos, mano propia, información rival revelada legítima, unknown flags; sin resultado ni futuro |
| `cards` | card_identity × catalog_version | nombre, dominios, coste de energía/poder, Might base, tipo, texto/keywords autorizados |
| `card_code_mapping` | source_system × normalized_code × catalog_version | identity/printing/oracle, status mapped/missing/ambiguous, evidencia |
| `quality_issues` | issue_id | entidad, severidad, código, detalle seguro, status y versión |

No materializar todas las combinaciones carta × frame necesariamente. El contrato permite obtenerlas desde snapshots comprimidos/estructurados o deltas con checkpoints, según benchmark. Conservar snapshots originales para trazabilidad. No expandir el grafo repetido sin límite. La ubicación de instancias no se toma del propietario: una carta puede cambiar de controlador o tener relaciones de equipamiento. Si esos campos no están disponibles, se marcan desconocidos. Duplicados de instancia dentro de distintas representaciones auxiliares (p.ej. deckPeek) deben interpretarse antes de imponer unicidad de zona. Las observaciones persisten en un área independiente, no como una vista que devuelve todas las columnas restringidas.

### 5.3 Gold: conocimiento, revisiones y datasets

| Tabla | Grano | Uso |
|---|---|---|
| `decisions` | decision_id × versión | juego, actor, pre_frame, compromiso/resolución, observación, tipo, calidad y relaciones con subdecisiones |
| `decision_candidates` | decisión × alternativa × revisión | descripción, legalidad, costes, respuestas, evidencias, supuesto, observado/hipotético |
| `decision_annotations` | decisión × reviewer × revision | protocolo, SQP, veredicto, confianza, severidad, taxonomía, reversión, aprendizaje |
| `review_ex_post` (restringida) | review_id × revisión | resultado, transición posterior, contrastes y evento de revelación |
| `strategic_states` | observación × versión de interpretación | objetivos, amenazas, roles e hipótesis; no hechos por defecto |
| `decision_features` | observación/decisión × feature_set_version | variables permitidas, source_ref, availability_time, null_reason |
| `matchup_features` | ventana histórica × matchup × versiones | métricas descriptivas, denominador y soporte, sin datos posteriores al corte |
| `card_performance` | carta × contexto × exposición × ventana | inclusión, robo, mulligan, uso y momento; asociaciones |
| `training_datasets` | dataset_id × versión | manifiesto de X/Y, cohortes, hash, snapshot, features, elegibilidad, splits |
| `model_runs` | run_id | commit, configuración, seed, métricas, coste, artefactos, aprobación |
| `learning_records` | jugador × revisión/ejercicio | concepto, oportunidad, feedback y evolución; posterior |

Datasets de ML de `ML_STRATEGY.md`: `state_value_samples`, `opponent_hand_samples`, `response_samples`, `similarity_index`, `card_exposure_samples`, `decision_candidates`, `decision_annotations`, `meta_snapshots` (solo permitido y posterior). Físicamente separar X de Y aunque compartan ID de muestra. Nunca exponer `game_outcomes` como feature ni incorporar `review_ex_post` a anotación ciega. Las revisiones son opiniones con evidencia y procedencia, no verdad absoluta.

### 5.4 Relaciones principales

```mermaid
erDiagram
  SERIES ||--o{ GAMES : contiene
  GAMES ||--o{ GAME_REPLAYS : vincula
  REPLAYS ||--o{ GAME_REPLAYS : exportacion
  GAMES ||--o{ GAME_PLAYERS : participantes
  PLAYERS ||--o{ GAME_PLAYERS : identidad
  GAME_PLAYERS ||--o{ GAME_DECK_VERSIONS : usa
  DECKS ||--o{ GAME_DECK_VERSIONS : version
  DECKS ||--o{ DECK_CARDS : contiene
  REPLAYS ||--o{ GAME_FRAMES : registra
  GAME_FRAMES ||--o{ GAME_EVENTS : deriva
  GAME_FRAMES ||--o{ CARD_INSTANCES : snapshot
  GAME_FRAMES ||--o{ PLAYER_OBSERVATIONS : proyecta
  PLAYER_OBSERVATIONS ||--o{ DECISIONS : contexto
  DECISIONS ||--o{ DECISION_ANNOTATIONS : revisa
  DECISIONS ||--o{ DECISION_CANDIDATES : compara
  DECISION_ANNOTATIONS ||--o{ REVIEW_EX_POST : contrasta
  GAMES ||--o{ GAME_OUTCOMES : evidencia
```

Diagrama lógico simplificado. El enlace frame–observación conserva provenance de replay canónico y puede necesitar historia hasta cutoff; no implica que baste un snapshot para reconstruir conocimiento. No se deduce una serie únicamente por nombres de sala o por coincidencia de participantes.

## 6. Pipeline de ingesta y reconstrucción

1. Descubrir archivos JSON finalizados bajo carpeta explícita. Validar extensión, tamaño, formato, finalidad y permiso. Calcular hash de bytes. Registrar intento antes de publicar derivados.
2. Decoder v2: validar `format`, `version`, `nodes`, `root`; resolver referencias `{r: i}` con memoización y comprobaciones de rango/tipo/ciclo; distinguir nodos `o` y `a`; limitar profundidad/expansión. Preservar campos nuevos como evidencia o marcarlos no soportados; nunca convertirlos silenciosamente a estados válidos. No ejecutar código de la entrada.
3. Normalizar replay y frames: conservar index/sequence, actor/active, elapsed y estado. Validar monotonicidad, continuidad o gaps, tipos y valores; no reordenar por timestamp si contradice secuencia. Log de 100 entradas observado: usar frames, no el log final como historial.
4. Resolver identidad: hash detecta copia exacta; identificadores nativos y evidencias (seriesStartedAt, gameNumber, participantes, fecha, secuencia) permiten proponer vínculo. Si falta evidencia, crear estado ambiguous y revisión, no fusión. Conservar múltiples exports y elegir una línea canónica justificadamente; evitar mezclar identidades de instancia de distintas exportaciones sin mapping verificado.
5. Tratar rewinds: mantener todos los frames brutos; detectar punto restaurado con evidencia del replay/delta, etiquetar rama invalidada, registrar referencia al frame restaurado y motivo. No asumir que rewind elimina solo el evento anterior. Si es ambiguo, excluir segmentos afectados de decisiones/ML. El estado canónico es una interpretación auditada, no una historia corregida inventada.
6. Extraer eventos y deltas de snapshots consecutivos canónicos: cambios de zona, mano, puntuación, runas, contadores, cadena y fase. Un delta puede incluir varios efectos y no atribuye causalidad a un único actor. No contar operaciones de UI como decisiones estratégicas sin comprobación.
7. Resolver outcomes: explícitos, corroborados mediante resúmenes de serie o desconocidos. Conservar fuente, verificación y modo de cierre. No completar ganador con marcador; discrepancias a revisión. Asociar resultados futuros exclusivamente al área de etiquetas/histórico permitido.
8. Enriquecer códigos con catálogo versionado autorizado. Normalización reversible, exact match primero, mapeo de printing/oracle comprobado, tokens y variantes como casos especiales. LEFT JOIN lógico con cardinalidad validada; missing/ambiguous no se sustituye por carta parecida. Might base, coste impreso y texto no garantizan Might efectivo ni coste de la jugada.
9. Proyectar observaciones y generar candidatos de decisión. Crear informes de calidad y gates por juego/segmento, no un único indicador global. Validar snapshot de salida antes de publicar. Registrar conteos, versiones, incidentes, hash lógico y trazabilidad.

Pruebas de referencia condicionadas: 4 exports, 1.138 frames, 43 tipos de eventos, 9 rewind y 86 códigos según `DATA_DISCOVERY.md`. Si se reproduce un número distinto, investigar definición y discrepancia; no ajustar a la fuerza. Contrastar visualmente, incluyendo SR-001 y dos rewinds como mínimo exploratorio. Resultado del BO3 y concesión temprana deben tener trazabilidad, no etiquetas simplistas.

## 7. Frontera de información y privacidad

Modelo conceptual: `S_t` estado completo registrado (no necesariamente realidad perfecta); `O_(p,t)` observación del jugador p en t; `H_(p,t)` historial legítimo hasta t; `X_(p,t)` features derivadas de O/H. Belief State añade inferencias explícitas; Strategic State interpreta objetivos y futuros. Nunca representar una inferencia como observación.

| Campo | Estado completo restringido | Observación propia ex ante |
|---|---|---|
| Mano propia | Identidades registradas | Identidades disponibles en ese instante |
| Mano rival | Identidades registradas | Conteo visible; identidades reveladas y aún deducibles, resto unknown |
| Deck propio/rival | Orden registrado | Composición propia conocida; rival solo si abierto/revelado; no orden futuro |
| deckPeek / hidden / targetArrows / logs | Payload original | Solo información cuya visibilidad esté verificada; resto omitido |
| Resumen BO3 / resultados | Puede contener futuro | Solo contexto de juegos previos conocido antes del corte, nunca cierre actual/futuro |
| Contadores/recursos | Estado registrado | Subconjunto visible, sin inferir automáticamente legalidad |

Implementar allowlist de salida, no blacklist de campos peligrosos. Reconstruir conocimiento persistente de revelaciones anteriores solo si continúa deducible (movimientos, barajado, cambios de zona). Si la app no registra cuándo se vio algo, adoptar política conservadora y explicitar incertidumbre. No incorporar orden interno, IDs de cartas ocultas, hashes de datos privados, listas completas, tiempo final, resultados o campos correlacionados con futuro por conveniencia. IDs de trazabilidad y localizadores de raw se conservan en metadatos internos, no en X ni prompts.

Pruebas obligatorias: cambiar mano oculta y futuro en dos fixtures con historia visible idéntica no modifica los valores de observación/features; probar deckPeek, ocultación, sideboard, lista abierta/cerrada, log, flechas, reveal y resúmenes. Comparar vistas desde ambos actores, comprobar ausencia de columnas no autorizadas en API/UI y exportaciones. Validar que la extracción de Y no pueda realimentar X. Evitar filtraciones indirectas por longitud de partida, número total de frames o elecciones del muestreo. Cegamiento humano no garantizado si el jugador recuerda la partida.

Privacidad: seudonimización local de participantes (mapeo privado si necesario), minimizar cosméticos y otros datos personales, permisos por propósito, backups locales protegidos, no red por defecto, no secretos en Git. DuckDB y Parquet no garantizan por sí mismos cifrado ni control de acceso multiusuario; confiar en permisos del SO y, si necesario, cifrado de disco. Revocación: bloquear nuevas operaciones y localizar snapshots, revisiones, datasets y modelos derivados; retirar o reentrenar conforme a permisos y política acordada, documentar backups. No prometer borrado de influencia de un ejemplo en un modelo sin retirada/reentrenamiento verificado.

## 8. Contratos entre módulos

Tipos lógicos orientativos; usar dataclasses o Pydantic para validación de frontera, sin fijar implementación final. Los campos abajo son interfaces propuestas, no payloads exactos de RiftAtlas.

```text
ImportRequest(path, purpose, permission_ref)
ImportResult(attempt_id, status, replay_id?, canonical_game_id?, issues[])
FrameRef(replay_id, sequence, parser_version, snapshot_id)
ObservationRequest(game_id, perspective, cutoff, policy_version)
Observation(observation_id, perspective, cutoff, public_state,
            own_known, opponent_visible, unknowns, provenance, quality_status)
Decision(decision_id, version, observation_id, actor, pre_frame,
         commitment_frames[], resolution_frames[], child_decision_ids[], status)
Review(review_id, revision, decision_id, reviewer, protocol_version,
       alternatives[], terminal_scan, objectives, sqp, verdict,
       decisive_assumption, reversal_condition, evidence[], confidence)
PredictionResult(model_id, task, feature_version, estimate?, support,
                 status, limitations[], evidence_refs[])
```

`?` indica opcional/desconocido. En revisión se conserva íntegramente la semántica de la plantilla del `STRATEGIC_REVIEW_FRAMEWORK.md`, incluyendo clean/awkward/punish/no_response, ex post separado y severidad. Estados de servicio: success, partial, blocked, failed, indeterminate según tipo; causas estructuradas, no excepciones ocultas por salida vacía. PredictionResult añade unsupported / not_trained / not_approved para abstención. La salida de coach añade fuentes, hipótesis, legalidad pendiente y ejercicio. Evidencia con referencias a frame/regla/catálogo/modelo y versión; no citas fabricadas.

Operaciones de aplicación propuestas: `import_replays`, `list_games`, `get_observation`, `list_decisions`, `save_review`, `reveal_ex_post`, `audit_catalog`, `build_dataset`, `train_experiment`, `get_evidence`. Todas verifican finalidad, gates pertinentes y versión de snapshot; las operaciones de ML y coach no se implementan en primera spec. No API HTTP necesaria inicialmente.

## 9. Arquitectura de almacenamiento y ejecución local

Usar Parquet para snapshots/tablas analíticas y DuckDB embebido para consultas y metadatos transaccionales (manifiestos, import_attempts, revisiones, punteros a snapshots). Propuesta: un proceso escritor/lock local, lectores sobre snapshots publicados; no servidor. Los Parquet se crean en staging bajo un snapshot_id, se comprueba integridad/hash y esquema, se mueven a rutas finales inmutables y solo entonces se publica puntero en transacción DuckDB. DuckDB no da transacción atómica conjunta sobre archivos Parquet: si falla antes de commit, no publicar y limpiar/recuperar huérfanos de staging con proceso controlado. Reiniciar verifica manifiesto y archivos; no editar snapshots publicados. Revisiones se guardan transaccionalmente y con versiones, export a JSON/YAML cuando permitido. Backups coordinados de DB, manifests y snapshots referenciados; probar restore.

Idempotencia: clave de importación derivada de hash, versión del decoder y configuración relevante; duplicado exacto no genera otro juego ni nuevas filas, pero registra otro intento. Reprocesamiento por nueva versión genera derivados nuevos enlazados a fuente. Catálogo con vigencia y snapshot, no overwrite; análisis históricos usan versión aplicable o marcan uncertain. No particionar miles de archivos por frame; iniciar agrupación por snapshot/tabla y medir tamaño, latencia y memoria. Si es necesario, particionar por fecha/lote sin exponer IDs privados en nombres. No usar caché de estado completo en UI ex ante.

Stack inicial candidato:

| Capa | Herramienta | Momento |
|---|---|---|
| Runtime | Python, entorno virtual, pyproject y lockfile | primera spec; comprobar versión compatible local |
| Contratos / tests | Pydantic o dataclasses, pytest | primera spec |
| Procesamiento | stdlib JSON; Polars para transforms y Parquet si aporta valor | primera/segunda spec |
| Exploración | Jupyter y pandas cuando necesario | desde datos validados |
| Persistencia | DuckDB + Parquet | primera/segunda spec |
| CLI | argparse inicialmente; alternativa Typer si se justifica | primera spec |
| UI | Streamlit local, sin acceso directo al raw | MVP tras contratos |
| ML | scikit-learn, CatBoost, SHAP | EXP-001 y posteriores |
| Registro ML | JSON/Parquet/DuckDB local, MLflow opcional | cuando volumen de experimentos lo justifique |
| LLM | adapter local o remoto explícitamente autorizado | futuro; proveedor pendiente |

No fijar versiones de librerías no probadas; resolución y lock se hará en spec/0.7. No Spark, Kubernetes, cloud, servicio vectorial, FastAPI, GPU ni LangGraph en primer alcance. Introducir dependencias opcionales por grupos para que instalar parser no obligue a instalar ML o UI.

## 10. ML y coaching: extensiones previstas

Pipeline ML: seleccionar snapshot autorizado → construir X desde observaciones y Y desde etiquetas separadas → manifiesto de cohortes/eligibilidad → split cronológico agrupado por serie (duplicados y perspectivas juntos) → ajustar transformaciones solo en train → baseline → challenger → evaluación por juego/segmento y calibración → registro y aprobación/rechazo. Guardar versiones de parser, catálogo, reglas, features, commit, seed, entorno, hashes, métricas, soporte y decisión. Test no se usa para selección/early stopping. No usar modelo no aprobado en UI como probabilidad fiable.

Primer experimento EXP-001: muestreo estable por turno antes de decisión principal según spec, excluir terminales, ramas deshechas e incompletos; resultado verificado, política de concesiones predefinida, ponderación por juego. Baselines B0/B1 de ML_STRATEGY, logística después y CatBoost challenger. Log loss ponderada primaria, Brier y calibración, AUC y segmentación; SHAP como explicación asociativa. G4 bloquea afirmación de generalización. EXP-002 precedentes, EXP-003 inferencia, EXP-004 cartas, EXP-005 clustering, EXP-006 ranking, EXP-007 errores; G5 para supervisión de decisiones. EXP-008 avanzado/meta requiere nueva decisión, permisos y diseño específico; no implementar simulación ni asumir contrafactuales identificados por datos observacionales.

Coach futuro: congelar observación → terminal scan y legalidad manual/verificada → recuperar conocimiento permitido y casos comparables → solicitar predicciones solo aprobadas → construir EvidenceBundle con hechos/hipótesis/model_evidence por separado → LLM redacta explicación estructurada → validar referencias y campos obligatorios → feedback y ejercicio. No acceso LLM directo a DuckDB restringida ni raw. No ejecutar instrucciones presentes en texto de replays o fuentes; tratarlos como datos no confiables. Validar JSON de salida, citas y alcance; si no hay evidencias, devolver `indeterminate`, no rellenar con inventos. No requerir LLM para abrir replay, ver hechos o guardar revisión. Proveedor, coste, hardware y licencia por decidir; no enviar datos fuera del entorno local sin aprobación explícita y permisos de fuentes/participantes. El uso de agentes para programar (Codex y revisor) se define en 0.7 y no implica agentes en runtime.

## 11. Estrategia de pruebas y observabilidad

| Suite | Verificaciones | Requisitos / escenarios |
|---|---|---|
| Parser unitario | nodos, referencias, tipos, root, límites, versión no soportada | FR-002/003, AT-01 |
| Identidad y reimportación | hash, dedup de exports, serie BO3, ambigüedad | FR-004, AT-02 |
| Normalización | zona, recurso, actor vs active, deltas, rewind, missing | FR-005/006/009/010, AT-03/11 |
| Outcome | concesión, empate, desconocido, resúmenes, conflicto | FR-007, AT-06 |
| Perspectiva | no interferencia, historia temporal, reveal, UI/API | FR-011/017, AT-04 |
| Catálogo | unicidad, mapeo, cobertura y no multiplicación | FR-012, AT-05 |
| Review | SQP sin suma, veredictos, evidencia, revisiones, ex post | FR-013–017, AT-07/08 |
| Seguridad / permisos | gating, revocación, exportación, red deshabilitada | FR-001, NFR-001/002/012, AT-09/10 |
| Persistencia | transacción de puntero, interrupción, restore, idempotencia | NFR-003–006 |
| ML (futuro) | split, leakage, reproducibilidad, calibración y abstención | FR-102–109, AT-12 |

Fixtures sintéticas versionadas; tests reales locales solo con permiso, no subirlos al repositorio. Validación manual de unas 20 partidas y 10 decisiones como objetivo exploratorio, no umbral estadístico. SR-001, 35EYZ frames 6–17: verificar estado anterior, pago, entrada de unidad y resolución; registrar agrupación y mantener veredicto indeterminado. Documentar diferencias contra reproducción visual y reglas de la fecha. Métricas operativas: archivos leídos/rechazados, duplicados, frames, gaps, outcomes sin confirmar, cobertura catálogo, segmentos ambiguos, observaciones bloqueadas, memoria/latencia, versión y tiempo de ejecución. Logs estructurados mínimos sin datos privados. DQ severity: blocker (no publicar para finalidad), warning (parcial con limitación), info (audit); criterios por spec.

## 12. Secuencia de construcción y gates

| Orden | Spec candidata | Entrega / límite | Gate |
|---|---|---|---|
| 001 | `001-replay-ingestion` | Decoder v2, manifiesto, permisos, hash, import idempotente y auditoría sintética | G0 antes de datos reales |
| 002 | `002-game-normalization` | Juegos/series, estados, eventos, rewind, outcomes y DQ | G1 |
| 003 | `003-card-catalog` | Catálogo autorizado y cobertura de 86 códigos, reglas/versiones | G0/G2 |
| 004 | `004-player-observations` | Perspectiva y proyección temporal, tests no interferencia | G3 |
| 005 | `005-strategic-review` | Candidatos, plantilla SR, guardar/revisar, CLI/visor local | G1–G3 según operaciones |
| 006 | `006-mvp-validation` | Integración y aceptación de FR P0/AT aplicables, contrastes visuales | G0–G3; alcance aprobado |
| 007 | `007-descriptive-features` | Exploración, features reproducibles, dataset y DQ | G0–G3; G4 para experimentos predictivos |
| 008 | `008-state-value-experiment` | EXP-001 baseline/logística; challenger condicionado | G4 |
| posterior | specs EXP-002–008 y coach | según resultados y soporte | G4/G5 y permisos específicos |

IDs y nombres propuestos para coordinación con 0.7; no crear todos los archivos/specs ahora. Catalog y observations podrían avanzar en paralelo tras interfaces y permisos; no es necesario entrenar ni esperar G5 para guardar revisiones manuales. Gate G0 no bloquea la elaboración de specs ni fixtures sintéticas, sí los usos reales no autorizados. Si faltan permisos o catálogo, limitar entrega a prototipo sintético o visor parcial autorizado sin fingir cumplimiento del MVP completo.

## 13. Riesgos y decisiones abiertas

| Riesgo / decisión | Mitigación y evidencia necesaria |
|---|---|
| Formato v2 no contractual | Adapter aislado, tests, fail explícito ante versión nueva |
| Replays con errores, undo y resultado ambiguo | Bruto inmutable, evidencia canónica, revisión humana y exclusión específica |
| Cobertura del catálogo no confirmada | Validar 86 códigos y vigencia; no resolver por fuzzy a ciegas |
| Información oculta y data leakage | Allowlist, aislamiento, tests temporales y de no interferencia |
| Duplicados de replays/BO3 y sesgo de jugador | Vínculos auditados, splits por serie, variedad y permiso |
| Escasez de etiquetas estratégicas | SR y revisión independiente antes de supervisión |
| Coste de materializar snapshots | Medir memoria/tamaño, evaluar proyecciones y checkpoints sin perder trazabilidad |
| Restricciones de fuentes | G0 por finalidad; no acceso privado/entrenamiento/redistribución no autorizado |
| Privacidad de aportaciones y LLM remoto | Consentimiento y minimización, almacenamiento local, proveedor pendiente |
| Sobrearquitectura | Monolito y CLI, añadir herramientas cuando exista caso de uso |
| Kennen y matchup aún provisionales | Confirmar lista, versión y modelo estratégico antes de validar conclusiones |

Pendientes técnicos: versiones exactas de Python/dependencias, layout físico, clave canónica y algoritmo de rewind contrastado, política de visibilidad, pruebas de catálogo y permisos, hardware/benchmark, elección UI, política de retención/backups, proveedor LLM, autorización de corpus de amigos. No declarar resueltas las fases 0.3/0.4. No se ha implementado ni medido el rendimiento de esta arquitectura. Decisiones nuevas (monolito, stack, IDs, contratos, orden de specs, publicación por snapshot y CLI primero) son candidatas revisables.

## 14. Trazabilidad y siguiente paso

- FR-001–007/012 → ingestion, processing, catalog y storage; FR-008–011/017 → application y observations; FR-013–019 → decisions, review y DQ; FR-020/101–108 → features/models/evaluation; FR-109/110 → coaching; FR-111 y FR-112 requieren nueva aprobación.
- NFR-001/002/010/012 → frontera local y control de finalidad; NFR-003–006 → manifiestos, versiones, publicación y pruebas; NFR-007 → benchmark; NFR-008/011 → estructura, specs, notebooks y documentación; NFR-009 → contrato de revisión y EvidenceBundle.
- Los criterios de aceptación están en `PRODUCT_REQUIREMENTS.md`; los detalles por módulo se especificarán antes de implementar. Una modificación de alcance se refleja en requirements, arquitectura, ADR y spec correspondiente, no solo en código.
- Fase 0.7: preparar `DEVELOPMENT_GUIDELINES.md`, `AGENTS.md`, `ROADMAP.md`, instrucciones y skills iniciales justificadas, y spec 001 (requirements/design/tasks) con tests sintéticos y aprobación. No empezar implementando modelos ni el coach.

**Control documental:** v0.1, 2026-12-07. Propuesta derivada de los documentos previos consultados. Sin pruebas de ejecución nuevas, sin validación de APIs nueva y sin permisos obtenidos en esta fase. Aceptación documental por el usuario pendiente.
