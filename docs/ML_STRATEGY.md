# RiftboundAnalyst — Machine Learning Strategy

**Versión:** 0.1 · 2026-12-07  
**Fase:** 0.5 — Estrategia de investigación y experimentación ML  
**Estado:** propuesta para revisión; no implica modelos entrenados ni validaciones 0.3/0.4 cerradas.  
**Dependencias:** `PROJECT_VISION.md`, `DOMAIN_KNOWLEDGE.md`, `DATA_DISCOVERY.md`, `STRATEGIC_REVIEW_FRAMEWORK.md`.

## 1. Propósito y decisiones de partida

El objetivo es aprender a construir posiciones favorables, explicar las decisiones propias y rivales, conocer los matchups y entender el valor contextual de las cartas. El aprendizaje del jugador es el resultado principal; predecir victorias es una herramienta de investigación, no el producto completo. El proyecto debe ser a la vez un itinerario de aprendizaje de ML para su desarrollador.

Principios heredados: análisis posterior a la partida, aprendizaje estratégico antes que automatización, sistema híbrido ML/LLM, entrenamiento y almacenamiento local, evidencia y explicaciones contrastables, desarrollo mediante specs, modelos simples antes que avanzados. No construir un asistente en tiempo real ni un simulador automático de reglas como requisito.

Decisiones propuestas en esta fase:

- Recopilar replays autorizados de múltiples barajas y jugadores; investigar inicialmente Kennen y Kennen–Ornn (baraja piloto aún por confirmar). Mantener `replays/own/` y `replays/contributed/` fuera de Git.
- Separar predicción de resultados, inferencia de información oculta y evaluación de decisiones. No entrenar un único modelo para todos los objetivos.
- Primer experimento supervisado: valor de estado mediante regresión logística regularizada, precedida de baselines. CatBoost es un challenger, no un sustituto obligatorio.
- Desarrollar en paralelo una recuperación simple de situaciones similares y análisis descriptivo de cartas, cuando exista volumen. No necesitan un gran modelo neuronal.
- Dejar el ranking de decisiones sujeto a anotaciones fiables; reservar RL offline, modelos secuenciales complejos y búsqueda adversarial para investigación posterior.
- No exigir ML en el MVP de ingesta y revisión manual. Un experimento fallido es un resultado válido de investigación.

## 2. Punto de partida real y puertas de entrada

Según la auditoría documentada en `DATA_DISCOVERY.md` v0.2: 4 juegos, 1.138 frames, 43 tipos de eventos, dos enfrentamientos independientes (un BO3 Kennen–Ornn y un BO1 Kennen–Mordekaiser). Hay dos resultados corroborados mediante el BO3 y dos concesiones explícitas, una muy temprana; nueve retrocesos. Se identificaron 86 códigos de cartas incluyendo listas y battlefields; cobertura individual del catálogo pendiente. Los JSON incluyen información oculta de ambos jugadores. La fase 0.4 contiene una revisión preliminar SR-001 (Trifarian Captain, frames 6–17 de 35EYZ), con veredicto indeterminado, no una etiqueta positiva ni negativa.

Estas cifras proceden de las auditorías previas, no de un nuevo entrenamiento. Un frame no es una decisión ni una observación estadísticamente independiente. No se estimará rendimiento predictivo con cuatro juegos. Las concesiones no se convertirán automáticamente en etiquetas de posición ganadora.

| Gate | Condición antes de pasar | Estado actual |
|---|---|---|
| G0 | Autorización de fuentes, participantes, almacenamiento y usos concretos de ML | Pendiente; bloquea usos condicionados |
| G1 | Parser, deduplicación, resultados, versiones y estados contrastados visualmente | Pendiente de validación integral |
| G2 | Catálogo autorizado, cobertura de las cartas relevantes y reglas versionadas | Pendiente |
| G3 | Observaciones por perspectiva sin fuga de información; tests de enmascarado | Pendiente |
| G4 | Suficientes series independientes, clases y cobertura temporal para splits y métricas | Pendiente |
| G5 | Revisión manual, alternativas verificadas, desacuerdos y anotaciones consistentes | Pendiente; necesario para ranking/errores |

G0–G3 anteceden al uso de los datos en experimentos correspondientes; G4 es necesario para estimar generalización y G5 para supervisión estratégica. Se puede definir la estrategia y las specs sin superar aún estas puertas. No se presume que el permiso para revisar un replay equivale a permiso para entrenamiento, simulación o análisis de meta. Ver `DATA_DISCOVERY.md` para restricciones de Riot/RiftAtlas.

## 3. Formulación matemática: cuatro preguntas diferentes

Sea `t` un instante anterior a una decisión, `p` el jugador evaluado, `S_t` el estado completo registrado, `O_(p,t)` su observación reconstruida y `H_(p,t)` el historial de información legítimamente disponible hasta ese instante. `X_(p,t)` representa las features construidas con esa información; `Y_p` es el resultado posterior válido del juego para ese jugador.

### 3.1. Valor de estado

`V(O,H) = P(Y_p = 1 | O,H, población/política observada)`.

Es una probabilidad condicionada a cómo se juegan los datos históricos y a su población, no la probabilidad de ganar jugando perfectamente. Si cambia el nivel de los jugadores, el formato o las listas, puede cambiar su significado. El objetivo inicial se refiere a ganar el juego individual, no el BO3 entero.

### 3.2. Inferencia de respuestas

`P(C | O,H)` estima la presencia de una carta, clase de respuesta o rango rival. `P(A_rival | O,H)` estima una acción observada bajo una ventana y horizonte definidos. Tener una carta no implica poder pagarla o querer jugarla; estas son tareas distintas. La mano oculta real puede ser etiqueta de la primera, nunca entrada de la perspectiva del otro jugador.

### 3.3. Valor de acción

`Q^π(O,H,a)` representa el resultado esperado si se toma la acción `a` y se continúa bajo políticas y respuestas especificadas. La estimación observacional `P(Y=1 | O,H,A=a)` no identifica por sí sola el efecto de elegir `a`: los jugadores seleccionan acciones usando información, experiencia y objetivos que pueden no estar medidos. Las alternativas no elegidas no tienen resultados observados.

Una diferencia `ΔV = V(O_post) − V(O_pre)` puede servir para localizar momentos interesantes, pero incorpora nueva información, azar y respuestas rivales. No constituye un error ni un efecto causal de la acción. Comparar únicamente estados de ventanas equivalentes y atribuir la transición con cautela. `regret = max Q(a') − Q(a)` solo tendrá sentido con alternativas comparables, estimaciones justificadas y soporte suficiente; no se calculará como verdad en el MVP.

### 3.4. Calidad estratégica

`SQP` describe valor de estado, conversión, información, flexibilidad, restricción, alineación y riesgo. Es un perfil diagnóstico, no siete probabilidades independientes ni un score aditivo calibrado. El veredicto humano condicionado es una etiqueta candidata con confianza, evidencia, supuestos y condición de reversión. Un buen modelo debe poder abstenerse. La prioridad de estados terminales se verifica mediante reglas y revisión humana; no delegarla a un predictor probabilístico.

## 4. Contrato de datos para ML

Entidades conceptuales; no fijan aún el esquema físico ni el motor de almacenamiento.

| Dataset | Grano | Inputs | Etiquetas / salida |
|---|---|---|---|
| `state_value_samples` | juego × perspectiva × snapshot estable | observación hasta el corte, contexto permitido | resultado del juego, procedencia y elegibilidad |
| `opponent_hand_samples` | juego × perspectiva × ventana | historial visible, rango previo | presencia de cartas/clases en mano rival en el mismo instante, si autorizado y fiable |
| `response_samples` | juego × ventana de respuesta × actor observado | información accesible al actor evaluado o al observador según tarea | respuesta observada, incl. pase si registrado; censura si no observable |
| `similarity_index` | juego × posición o decisión | features normalizadas y metadatos de contexto | vecinos históricos; resultados y anotaciones solo para consulta posterior |
| `card_exposure_samples` | juego × jugador × carta × oportunidad definida | lista propia, exposición temporal, contexto anterior a uso | inclusión/robo/mulligan/uso y resultado según pregunta |
| `decision_candidates` | decisión × alternativa | estado previo común, descripción de acción, precondiciones verificadas | preferencia, empate, indeterminado, evidencia y revisor |
| `decision_annotations` | decisión × revisor × versión | hechos y contexto ex ante | veredicto, tipo de decisión, mecanismo, severidad, confianza, reversión |
| `meta_snapshots` | ventana temporal × formato × arquetipo | datos competitivos autorizados hasta fecha de corte | frecuencia y resultados posteriores, solo si permitido |

Cada fila debe poder remontarse a `canonical_game_id`, `series_id`, `frame_sequence` o límites de decisión, perspectiva, versión de deck, formato, reglas, catálogo, parser, features y criterio de elegibilidad. Los identificadores son trazabilidad, no necesariamente predictores. Seudonimizar y restringir datos completos. El dataset de observaciones no debe contener por conveniencia las columnas de resultado o manos ocultas rivales; unir etiquetas con control explícito solo para entrenamiento y evaluación. Nunca usar orden futuro de mazos, logs posteriores, resúmenes BO3 futuros, duración final ni campos que codifiquen ganador. Probar también deckPeek, hidden, flechas, revelaciones, listas abiertas/cerradas y conocimiento persistente de revelaciones anteriores. No asumir que una carta vista sigue en mano cuando pudo cambiar de zona.

### 4.1. Muestreo y normalización de decisiones

Comenzar con cortes comparables en ventanas estables (p. ej. después del robo inicial del turno y antes de la primera decisión principal; definir exactamente el corte conforme al parser y reglas). Excluir estados terminales, pagos/resoluciones parciales y ramas deshechas de este primer dataset. Conservar bruto para auditoría. Registrar ventanas faltantes, no inventar pases. Cuando se estudien decisiones, agrupar acciones técnicas, pagos, elecciones, respuestas y resoluciones sin borrar la cronología. Separar acción elegida, azar y respuesta ajena.

Para el primer predictor, usar una perspectiva piloto por juego si ello reduce duplicación; si se incorporan ambas, agruparlas con el mismo juego/serie y ponderar. Evitar que juegos largos dominen por tener más frames. Reportar métricas tanto por cortes comparables (p. ej. turnos iniciales) como agregadas con peso igual por juego, usando una regla de ponderación congelada. No seleccionar estados retrospectivamente porque acabaron siendo interesantes para un dataset predictivo representativo; el dataset de revisión sí puede seleccionar casos, declarando su sesgo.

## 5. Feature Engineering: del dominio a variables

Cada feature debe documentar ID, pregunta estratégica, fórmula, unidad, perspectiva, instante de disponibilidad, fuente, versión, nulos, rango esperado, casos de test y limitaciones. No se imputará cero cuando un dato es desconocido. Las siguientes son propuestas, no un contrato físico ni proxies validados.

| Familia | Features candidatas | Requisitos / límite |
|---|---|---|
| Puntuación | `own_score`, `opp_score`, `score_diff`, `turn_index`, `is_first_player` | Diferencia no equivale a score clock efectivo; verificar reglas |
| Recursos | `own_ready_runes`, `opp_ready_runes`, conteos por dominio/estado, `floating_energy`, `floating_power` | No equiparar poder con energía ni ignorar fuentes especiales |
| Mano | `own_hand_size`, `opp_hand_size_visible`, coste y tipos de mano propia | No incluir identidades rivales ocultas; costes requieren catálogo |
| Tablero | unidades por zona, preparadas/agotadas, `base_might_sum`, gear asociado, ocupación | Might base no es efectivo; interacciones y modificadores pendientes |
| Interacción | cartas propias de respuesta por categoría, recursos compatibles | Etiquetas de carta versionadas y revisadas; no garantiza legalidad |
| Historial | puntos obtenidos en ventanas anteriores, robos, pagos, movimientos, pases observados | Solo eventos anteriores; agrupar decisiones antes de contar |
| Matchup | leyendas conocidas, arquetipo si identificable, juego de serie, versión de formato | No incluir lista rival cerrada; no confundir legend con variante |
| Economía contextual | recursos gastados, cartas que entran/salen, cambios observados de presencia | Proxy de conversión; no reducir todos los recursos a una unidad arbitraria |
| Presión y tempo | cambios en líneas plausibles, recursos requeridos para recuperar posición | Hipótesis P2; requiere revisión o modelo de respuesta |
| Flexibilidad / inevitabilidad | cobertura de respuestas, horizontes favorables y roles dinámicos | No operacionalizados ni validados; empezar con anotaciones |

Familias F0 (hechos simples), F1 (enriquecimiento de catálogo), F2 (historial) y F3 (proxies estratégicos revisados). Añadir incrementalmente y medir ablaciones en splits idénticos. Conservar la definición de los 34 conceptos y su clasificación observable/derivable/inferida/humana en `DOMAIN_KNOWLEDGE.md`; no convertir una hipótesis en un número sin validación.

## 6. Experimento prioritario EXP-001 — State Value Model

### Pregunta, hipótesis y dataset

¿La información de recursos, mano, tablero y contexto anterior a la decisión mejora la predicción del resultado respecto a usar solo marcador y turno? Hipótesis: sí, pero puede rechazarse. Usar muestras elegibles tras G0–G4, inicialmente de Kennen si hay volumen suficiente. Si no hay suficiente cobertura, mantener el análisis descriptivo; una comparación multibaraja será un experimento separado.

- Baseline B0: frecuencia de victoria del conjunto de entrenamiento (no del test); un predictor constante muestra si aprendemos algo sobre el resultado. Para clases escasas, suavizar y reportar.
- Baseline B1: regresión logística con puntuación de ambos jugadores, turno y primer jugador, o subconjunto disponible. Es una comparación mínima reproducible.
- M1: regresión logística regularizada con F0 y luego F1/F2. Estandarizar variables numéricas cuando proceda y codificar categorías con estrategia ajustada solo en train. Controlar cardinalidad y colinealidad.
- M2: CatBoost de clasificación binaria en CPU, con categorías legítimas y nulos tratados explícitamente; evaluar profundidad, regularización, early stopping y coste frente a M1. No usar test para early stopping. XGBoost puede ser challenger posterior si hay una hipótesis concreta, no por obligación.

### Cómo aprende una regresión logística

Calcula `z = β0 + β1*x1 + ... + βk*xk`; transforma a `p = 1/(1+exp(-z))`. Ajusta coeficientes minimizando log loss más penalización L2 (u otra variante justificada). Un coeficiente representa asociación condicional en log-odds manteniendo las otras variables del modelo constantes; depende de escalas y correlaciones, no implica causalidad. Ejemplo sintético: `z = -0.5 + 0.4*score_diff + 0.2*ready_rune_diff`; con diferencias 2 y 1, `z=0.5` y `p≈0.622`. Pesos inventados con fines didácticos, no probabilidad de Riftbound. La regularización evita que el modelo memorice ruido, sin garantizar generalización.

CatBoost combina árboles pequeños que corrigen iterativamente errores del conjunto previo mediante gradientes de la pérdida. Permite aprender relaciones no lineales e interacciones (p. ej. marcador × turno × leyenda), y maneja categorías. No hace falta un modelo profundo para datos tabulares. Su tratamiento de categorías no sustituye la separación por series y tiempo. Comparar explicaciones con regresión y pruebas de estabilidad; SHAP describe contribuciones a la predicción del modelo, no cuánto aumenta la victoria al intervenir sobre una carta.

### Etiquetas y elegibilidad

`y_win=1/0` solo con ganador fiable; empate/unknown fuera de la tarea binaria. Registrar finalización natural, concesión, desconexión, incompleto y motivo desconocido; distinguir resultado oficial de valor estratégico. Política primaria propuesta: juegos completos con resultado verificado y finalización natural, si hay suficientes. Experimento de sensibilidad separado: incorporar concesiones con resultado conocido y comparar; excluir concesiones tempranas/no representativas según criterio previo y documentar selección. Si el motivo no es conocido, mantener desconocido, no inferir por puntos. El dataset natural puede tener sesgo de selección; declarar población objetivo y cuantificar exclusiones. Nunca cambiar la elegibilidad después de ver qué modelo gana.

### Métricas y aceptación

Primaria: log loss ponderada por juego (menor mejor); secundaria: Brier score y curvas de calibración, ROC-AUC, cobertura y errores por horizonte/segmento. Accuracy solo complementaria con umbral definido. Log loss `-mean(y*ln(p)+(1-y)*ln(1-p))`; Brier `mean((p-y)^2)`. Ambas son reglas de puntuación apropiadas; no miden calibración de forma aislada. Ejemplo ficticio: p=0.8 y victoria da Brier 0.04; derrota da 0.64. Si predicciones 0.7 están bien calibradas, en un conjunto suficientemente grande de casos similares se gana aproximadamente 70%; no valida cada caso individual.

Seleccionar con validación agrupada temporal, fijar hiperparámetros y una política de calibración, evaluar en test reservado una sola vez por ciclo. Calibrar con datos distintos del ajuste de pesos (sigmoid inicialmente; isotonic solo con suficiente evidencia), respetando agrupación y tiempo. No usar test para calibrar ni seleccionar features. Si faltan clases/series, métricas como AUC o curvas segmentadas pueden no ser estimables; reportar no disponible.

Aceptar como modelo experimental únicamente si mejora B0 y, para justificar complejidad, B1/M1 en comparación emparejada, sin fallos de leakage y con incertidumbre y cobertura aceptables. Definir margen práctico y mínimos de soporte en spec antes del test; no inventar un 80% de accuracy objetivo. Un modelo con mejora incierta no se publica como probabilidad fiable. Si CatBoost no aporta mejora robusta y explicable, conservar logística. El primer valor del modelo será localizar estados a revisar, no acusar errores.

## 7. Experimentos complementarios

### EXP-002 — Recuperación de situaciones similares

Objetivo: encontrar precedentes útiles para el jugador. Baseline: filtro por matchup, fase de juego, versión y contexto; luego KNN con distancia sobre variables normalizadas y pesos transparentes. La distancia euclídea mide proximidad numérica; para vectores de composición se puede comparar coseno. Las variables categóricas necesitan representación compatible (p. ej. one-hot o distancia mixta). Escalar usando train, no resultados. No confundir parecido de tablero con parecido estratégico. Incluir vecinos de victoria y derrota, mostrar por qué se parecen y diferencias relevantes. No usar el mismo juego/serie como precedente de evaluación. Test: casos anotados, precision@k/relevancia humana, cobertura, diversidad, comparación con filtro simple. Con pocos casos, devolver pocos vecinos o abstenerse. Este módulo puede ser el primero útil para el coach antes de un predictor sólido.

### EXP-003 — Opponent Model

Separar presencia de cartas/clases en mano de predicción de respuestas. Baseline de presencia: distribución hipergeométrica cuando la lista y cantidades restantes sean legítimamente conocidas y las hipótesis de extracción aleatoria sean razonables. `P(al menos una) = 1 − C(N-K,h)/C(N,h)` para N cartas no observadas, K copias de interés, h tamaño de mano muestreada; mulligan, tutorías y selección cambian esa distribución. Si lista cerrada, usar priors de variantes autorizadas estimados en train y declarar incertidumbre. Bayes: `P(C|E) ∝ P(E|C)P(C)`; pasar con recursos disponibles no prueba ausencia. Likelihoods deben estimarse o justificarse, no inventarse.

Challenger: logística por carta/clase, multietiqueta o CatBoost si hay soporte. Las etiquetas son presencia real en la ventana (sujeto a permisos y visibilidad completa de exportación). Para respuesta observada, fijar horizonte y ventana, diferenciar respuesta legal plausible de respuesta elegida; no registrar ausencia si el replay no captura la ventana. Métricas por clase: log loss/Brier, PR-AUC con soporte, recall@k si lista de respuestas, calibración y cobertura. Separar `P(tener)` de `P(jugar|tener, contexto)`; un modelo de acciones no establece legalidad. No consultar manos ocultas de juegos activos ni desarrollar asistencia competitiva en vivo.

### EXP-004 — Valor contextual de cartas y matchups

Preguntas distintas: (a) inclusión en lista y win rate, (b) robo hasta un corte fijo y resultado, (c) mulligan y decisión, (d) uso en una oportunidad y resultado, (e) timing y contexto estratégico. Denominadores diferentes: juegos con lista, juegos elegibles al corte, manos con carta, oportunidades reales. No mezclar exposición posterior con predictores anteriores. Para robo, evitar sesgo de supervivencia (partidas que duran más tienen más robos); usar horizonte comparable y reportar censura. Para uso, comparar dentro de contextos razonablemente similares; una carta jugada al ir ganando puede mostrar win rate alto por selección, no por causar la victoria. Una carta defensiva puede asociarse a derrotas por jugarse desde posiciones desfavorables.

Primero conteos, intervalos agrupados por serie y tasas suavizadas (p. ej. beta-binomial como aproximación con dependencia declarada; no asumir independencia de frames). Después logística con interacciones carta × matchup, control de versión, turno y estado previo y, si hay datos, modelos jerárquicos para compartir evidencia entre matchups. CatBoost/SHAP como investigación de interacciones predictivas. No atribuir efectos causales ni recomendar cambios de deck por SHAP. Para contrastar efectos, diseñar testing de listas/decisiones controlado con jugadores, registrar asignación y condiciones; no confundir comparación observacional con experimento aleatorizado. Reportar soporte, incertidumbre, exposiciones y posibles confusores. Sin permisos para análisis competitivo, mantener únicamente los usos personales autorizados o abstenerse de esos análisis.

### EXP-005 — Clustering de posiciones

Objetivo exploratorio, no prioridad sobre EXP-001/002. K-means agrupa por distancia a centroides minimizando variabilidad interna, por lo que requiere escala y representación adecuada; no es idóneo para categorías crudas ni clusters de forma arbitraria. Comparar con clustering jerárquico o densidad si se justifica. Usar features ex ante, por fase y contexto; evitar que los grupos sean solo leyendas o número de turno. Estudiar estabilidad en remuestreo por series, separación y utilidad estratégica mediante revisión humana. Silhouette es auxiliar, no prueba de que un cluster sea una posición ganadora. Ejemplos de nombres hipotéticos tras inspección: ventaja de puntos con poca presencia, desarrollo con recursos, presión de cierre. No asignar nombres antes de examinar ejemplos ni usar resultados como features para luego afirmar que se descubrieron patrones de victoria.

### EXP-006 — Ranking de alternativas

Requiere G5 y suficientes grupos de decisión anotados. Baseline: marco humano SQP y reglas verificadas; no suma fija de siete componentes. Para cada decisión comparar alternativas realistas desde el mismo estado previo, con precondiciones y respuestas plausibles; registrar preferencia A/B, empate o indeterminado y confianza. No marcar automáticamente todas las alternativas no elegidas como malas. El LLM puede ayudar a preparar candidatos, no generar verdad sin revisión.

Un modelo pairwise aprende una puntuación `f(O,a)`; minimiza una pérdida sobre pares, por ejemplo `-log(sigmoid(f(A)-f(B)))` cuando A es preferida a B. Empates e indeterminados requieren política explícita, no se fuerzan a una clase. Alternativamente regresión ordinal o CatBoostRanker agrupado por decision_id si existe relevancia graduada consistente. El score de ranking no es probabilidad de victoria. Validar acuerdo de preferencias, pairwise accuracy, NDCG@k solo con etiquetas graduadas y grupos adecuados, cobertura y revisión de desacuerdos. Agrupar todos los candidatos y revisiones de una decisión en el mismo split, y todas las decisiones de una serie juntas. Abstenerse si falta legalidad o evidencia. Las preferencias humanas son estimaciones, no contrafactuales demostrados.

### EXP-007 — Errores y aprendizaje personalizado

Inicialmente taxonomía manual: tipo de decisión y mecanismo estratégico, severidad y confianza. Medir errores por oportunidades revisadas, no por partidas o frames indistintamente. Registrar decisiones buenas y no errores, además de indeterminados. La muestra seleccionada para coaching puede estar sesgada; estimar frecuencia con una muestra comparable o declarar selección. Cuando haya etiquetas suficientes, entrenar clasificación regularizada/multietiqueta o ranking de casos para revisión. Priorizar precisión de alertas de error y recall de errores graves, reportar F1 por clase, PR-AUC y cobertura. Evaluar por jugador y tiempo. Un detector puede señalar candidatos, no sustituir el razonamiento ni convertir una derrota en error. El resultado educativo se mide con ejercicios nuevos, transferencia de conceptos y evolución de tasas comparables; win rate solo complemento.

### EXP-008 — Modelos avanzados y meta (investigación futura)

- Imitation learning: aprender `P(a|O,H)` de acciones observadas. Predice comportamiento, no óptimo. Requiere representación de acciones y candidatos legales verificables, datos de jugadores diversos y revisión; no copiar hábitos propios como estándar de calidad.
- Modelos secuenciales (GRU/Transformer): considerar si historial compacto se queda corto frente a baselines. Requieren más datos y cuidado con máscaras temporales, padding, versiones y fugas. No comenzar por redes neuronales.
- Offline RL: transiciones `O,a,r,O'`, recompensa de resultado y decisiones parcialmente observables; un POMDP o historial/estado de creencia representa mejor la información incompleta. Requiere cobertura de acciones alternativas, política de comportamiento, modelado de incertidumbre y evaluación independiente. Los datos no proporcionan ramas no jugadas. Q-learning/CQL/IQL son hipótesis futuras, no soluciones validadas. La distribución de entrenamiento y la del decisor aprendido pueden divergir. La evaluación off-policy requiere supuestos (soporte, propensiones o modelos fiables, confusión controlada) no demostrados aquí. No construir motor de reglas, agente que juegue ni búsqueda de partidas simuladas sin autorización y nueva decisión de alcance.
- Meta: solo si se resuelven permisos y hay fuentes representativas, definiciones de arquetipo/versiones y tamaños de muestra adecuados. Comenzar con tasas temporales suavizadas y priors bayesianos; contrastar predicciones contra ventanas futuras. Los replays de amigos no representan automáticamente el meta de torneos. No prometer pronóstico ni almacenar datos restringidos.

## 8. Validación común, sesgo y generalización

1. Deduplicar por identidad canónica de partida y serie, no únicamente hash de archivo; exportaciones desde ambas perspectivas, archivos corregidos y copias deben compartir grupo. Evitar agrupar erróneamente partidas de distintos jugadores. Guardar linaje y resolución de conflictos.
2. Separar train, validación y test por series completas y cronología. Propuesta orientativa 70/15/15 por series ordenadas cuando el volumen lo permita. Si una serie cruza cortes, asignarla íntegramente según regla previa; no usar información futura. Con pocos datos, no forzar porcentajes ni entrenar; validación agrupada o bloques temporales en train cuando sea viable, test futuro reservado. No usar GroupKFold aleatorio como única prueba de drift temporal.
3. Ajustar imputación, escalas, codificaciones, priors, selección de features, tuning y calibración solo con subconjuntos permitidos. Ninguna estadística global de test. Entrenar con datos anteriores a cada corte.
4. Test adicional con jugadores no vistos y, cuando tenga sentido, listas/matchups no vistos. Si el objetivo es personalización, evaluar también futuro del mismo jugador, separado del test de generalización. Evitar nombres/IDs como atajos; comparar modelos global y especializado en Kennen sobre el mismo test piloto.
5. Reportar métricas por turno, matchup, versión, jugador, BO1/BO3 y cobertura de catálogo si hay soporte suficiente. No ocultar grupos pequeños; mostrar tamaño e incertidumbre o abstenerse. Detectar cambios de meta, reglas y comportamiento; versionar, no mezclar sin control.
6. Comparar baselines en exactamente el mismo test. Intervalos mediante bootstrap de series completas cuando haya suficientes grupos; usar diferencias emparejadas y reportar limitaciones si pocos grupos. No tratar 1.138 frames como 1.138 partidas ni hacer tests con pseudo-replicación. Curvas de aprendizaje en número de juegos/series y rendimiento temporal para decidir si recopilar más.
7. Tests negativos: alterar mano rival no revelada, orden de mazo futuro, ganador y campos posteriores; las features/predicciones ex ante del observador no deben cambiar. Alterar una revelación legítima sí puede cambiarlas. Verificar que la separación entre entrenamiento y test no comparte grupos ni versiones derivadas del mismo replay. Comparar manualmente cortes de decisiones, retrocesos y concesiones.
8. Controlar confusión por nivel de jugador, selección de partidas, longitud, matchup, versión de lista y disponibilidad de respuestas. Evitar etiquetas de LLM como única verdad y anotar ejemplos sin conocer el resultado final cuando sea posible; separar revisión ex ante y contraste ex post.
9. No declarar éxito por accuracy alta aislada. Si el modelo no supera baseline de forma robusta, no sabe extrapolar o falta cobertura, conservar solución más simple, pedir anotaciones o devolver indeterminado. Fijar criterios y márgenes en spec antes de mirar test.

## 9. Estrategia de recopilación y prioridades

Guardar todas las partidas autorizadas, incluyendo derrotas, victorias, errores y concesiones; anotar procedencia, versión, condiciones de uso y selección de la muestra. Pedir a amigos replays diversos, especialmente Kennen y sus rivales, sin obligar a que todas sean del piloto. Priorizar series nuevas y variedad de jugadores antes que miles de frames redundantes. No transferir datos crudos de amigos a servicios externos sin autorización; eliminar/seudonimizar identificadores innecesarios. No publicar replays ni modelos derivados si no se ha aclarado su permiso.

| Hito orientativo acumulado | Objetivo, no garantía estadística |
|---:|---|
| 4 actuales | Auditoría inicial del formato, no fit |
| 20 | Diversificar casuísticas, completar contraste de estados |
| 50–100 | Exploración descriptiva, vecinos y revisiones manuales |
| 100–500 | Investigar baselines si suficientes series, clases y splits válidos |
| 500–2.000 | Comparar modelos tabulares y respuestas si cobertura suficiente |
| 2.000+ | Evaluar segmentación, generalización y aprendizaje de preferencias si hay anotaciones |

Para modelos de errores/ranking importa el número de decisiones revisadas con alternativas y desacuerdos, no solo el número de juegos. Para inferencia de cartas raras importan positivos y negativos independientes por carta/clase. Para un matchup importa el soporte de ese matchup. No hay un mínimo universal: ajustar con curva de aprendizaje, incertidumbre, población y coste de equivocación. Las diez revisiones de 0.4 son piloto cualitativo, no dataset suficiente para entrenar ranking.

## 10. Integración híbrida y contrato de explicación

El coach posterior a la partida consume observaciones en perspectiva, hechos trazables, catálogo/reglas versionadas, perfil estratégico, predicciones de módulos validados y casos históricos comparables. Los modelos no necesitan ser agentes; la orquestación multiagente del desarrollo es distinta de la arquitectura del producto. Empezar con funciones y contratos estructurados, no con una red de agentes innecesaria.

Flujo: selección de decisión → congelar observación → revisión terminal y legalidad por procedimiento humano inicialmente → recuperar evidencia → obtener estimaciones disponibles → comparar alternativas verificadas → redactar explicación condicionada → ejercicio y revisión ex post opcional claramente separada.

Campos de salida propuestos: `decision_id`, `perspective`, `facts[]` con referencia a frame, `rule_references[]`, `candidate_lines[]` con legalidad verificada/pendiente, `model_evidence[]` con versión/soporte/calibración y límites, `strategic_hypotheses[]`, `verdict`, `decisive_assumption`, `reversal_condition`, `confidence_reason`, `learning_question`. No usar precisión numérica inventada para confianza de veredicto. Si el predictor no existe, el LLM puede explicar hechos y formular hipótesis sin fingir métricas. Si recupera un precedente, indicar similitudes y diferencias. No enseñar la mano oculta como si hubiera sido conocida. Evitar que el LLM recomiende una acción no validada o cite una regla inexistente.

Ejemplo ficticio: dos estados parecen comparables y uno tiene mayor V; se revisa si la diferencia se debe a recursos, cambio de turno o información revelada. El coach explica el hallazgo como asociación y propone comparar alternativas. No dice que una jugada causó una pérdida de X puntos porcentuales sin evidencia causal. En SR-001 real, el veredicto indeterminado se conserva hasta contrastar alternativas y matchup.

Evaluación del coach: fidelidad de hechos y fuentes, respeto de perspectiva, legalidad, calidad de condiciones de reversión, abstención, utilidad de la explicación y transferencia a ejercicios nuevos. Revisión humana ciega cuando sea viable. Separar métricas del predictor de calidad de explicación y aprendizaje del jugador. Uso de LLM local o remoto aún pendiente; no enviar replays completos, identificadores ni manos ocultas a proveedor sin permiso. Inicialmente preferir entradas mínimas seudonimizadas y autorizadas.

## 11. Herramientas, reproducibilidad y aprendizaje del desarrollador

Stack candidato local (no fijar versiones todavía): Python, pandas/Polars, Parquet + DuckDB, Jupyter para exploración, scikit-learn para pipelines/baselines, CatBoost para challenger, SHAP para explicaciones, pytest/Pydantic para validación; registro local con JSON/CSV o MLflow cuando aporte valor. Hardware CPU primero; evitar Spark/Databricks y GPU salvo necesidad demostrada. No introducir LangGraph ni vector DB remota hasta tener un caso justificado. Versiones y dependencias se concretarán en 0.6/0.7 y specs.

Cada experimento debe tener spec, hipótesis, dataset y snapshot autorizado, manifiesto de splits y hashes, commit, seed, configuración, versión de features/catálogo/reglas, métricas y gráficos, tiempos/coste, análisis de fallos, decisión aceptar/rechazar y limitaciones. Persistir métricas y artefactos derivados localmente con el permiso correspondiente. No versionar replays o modelos privados en Git por defecto. Guardar conocimiento y código reproducible en repositorio, datos protegidos aparte.

Secuencia de aprendizaje técnico recomendada:

| Módulo | Aprender el porqué | Aplicación |
|---|---|---|
| Estadística descriptiva | distribuciones, denominadores, dependencia y sesgo | partidas/cartas/turnos |
| Probabilidad y Bayes | priors, actualización, calibración | rango rival |
| Regresión logística | log-odds, sigmoide, función de pérdida, regularización | EXP-001 |
| Árboles y boosting | splits, gradiente, sobreajuste, interacciones | challenger |
| Validación y explicabilidad | splits temporales/agrupados, Brier/log loss, SHAP | selección del modelo |
| Distancias y clustering | escalado, KNN, coseno, centroides | precedentes y patrones |
| Ranking y preferencias | pérdida por pares, etiquetas humanas, abstención | decisiones |
| Causalidad y RL | contrafactuales, soporte, políticas, POMDP | investigación avanzada |

En cada módulo, hacer una cuenta pequeña a mano o notebook con datos sintéticos, implementar baseline con biblioteca, explicar qué optimiza, inspeccionar aciertos y errores, contrastar hipótesis y decidir si añade valor. Codex ayuda a implementar, pero no se avanza a un modelo que el usuario no pueda explicar. No generar datasets estratégicos sintéticos y mezclarlos con evidencia real sin marca explícita y diseño de validación.

## 12. Roadmap de experimentos y criterios de aceptación de 0.5

| Orden | Entregable experimental | Dependencia / decisión |
|---|---|---|
| 0 | Dataset auditado y pruebas de calidad, revisión manual | G0–G3, ampliar replays y completar 0.4 |
| 1 | Estadística descriptiva y baseline de estado | G4; si falta volumen, solo descriptivo autorizado |
| 2 | EXP-001 logística, luego challenger CatBoost | comparar contra B0/B1, calibración y ablaciones |
| 3 | EXP-002 recuperación de precedentes | suficientes casos comparables; puede adelantarse |
| 4 | EXP-003 inferencia y EXP-004 cartas | etiquetas y soporte por clase/contexto |
| 5 | EXP-005 exploración de patrones | utilidad y estabilidad demostrables |
| 6 | EXP-006 ranking y EXP-007 errores | G5, anotaciones independientes suficientes |
| 7 | EXP-008 investigación avanzada | nueva aprobación, datos, evaluación y autorización |

Aceptar 0.5 documental cuando estén revisados los problemas, etiquetas, baselines, criterios de validación, gates y orden de implementación. No equivale a aceptar modelos. La primera spec de implementación será de datos/parser, no de entrenamiento. La primera spec ML será EXP-001 una vez superados los gates correspondientes; incluir cohortes, features exactas, política de finalizaciones, split, margen práctico, artefactos y pruebas.

Pendientes heredados: confirmar Kennen como piloto y lista/versiones; cubrir los 86 códigos con catálogo autorizado; validar visualmente estados y máscara de visibilidad; resolver permisos; completar revisiones SR y ficha matchup; acordar consenso y métricas de anotación; conseguir suficiente evidencia independiente. Pendientes nuevos: fijar corte de snapshot, población primaria, política de concesiones, criterios de soporte/calibración y evaluación del coach; definir proveedor LLM y hardware sin anticipar costes. Ningún algoritmo queda seleccionado definitivamente por este documento.

Siguiente entregable: `PRODUCT_REQUIREMENTS.md` y `ARCHITECTURE.md` (0.6). Definir el MVP y los contratos entre ingesta, revisión y futuros experimentos. Mantener el producto operativo sin modelos aún entrenados.

## 13. Referencias y control documental

Fuentes del proyecto revisadas para esta versión: `PROJECT_VISION.md` (visión y límites), `DOMAIN_KNOWLEDGE.md` (secciones 3, 4, 6, 8), `DATA_DISCOVERY.md` v0.2 (auditoría, cobertura y permisos), `STRATEGIC_REVIEW_FRAMEWORK.md` (SR-001, plantilla y gates). Marco conceptual de Mateo Ferreira, *The Mathematics of Winning Positions*, especialmente SQP y límites de validación; su uso se toma de la documentación de dominio existente, no como modelo calibrado.

Referencias metodológicas consultadas o de consulta recomendada:
- scikit-learn, Probability calibration: https://scikit-learn.org/stable/modules/calibration.html (consultada 2026-12-07).
- scikit-learn, Common pitfalls: https://scikit-learn.org/stable/common_pitfalls.html (consultada 2026-12-07).
- CatBoost, categorical features y parámetros: https://catboost.ai/docs/en/features/categorical-features ; https://catboost.ai/docs/en/references/training-parameters/common (consultadas 2026-12-07).
- scikit-learn, cross-validation: https://scikit-learn.org/stable/modules/cross_validation.html (lectura recomendada).
- SHAP documentación: https://shap.readthedocs.io/ (lectura recomendada; explicaciones de predicción, no inferencia causal).
- Distribution shift, generalization and OOD challenge in offline reinforcement learning: a comprehensive survey: https://link.springer.com/article/10.1007/s00521-026-11966-8 (referencia exploratoria, consultado resumen de búsqueda 2026-12-07).

**Historial:** v0.1 — primera estrategia, hipótesis y protocolo de evaluación. No se han ejecutado entrenamientos, pruebas de rendimiento, validaciones de catálogo ni nuevos análisis de legalidad. Los ejemplos numéricos didácticos y los hitos de volumen son propuestas explícitas.
