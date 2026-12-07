# RiftboundAnalyst — Product Requirements

| Campo | Valor |
|---|---|
| Documento | `docs/PRODUCT_REQUIREMENTS.md` |
| Versión | 0.1 |
| Fecha | 2026-12-07 |
| Fase | 0.6 — Diseño del producto y arquitectura |
| Estado | Propuesta para aprobación; validaciones 0.3 y 0.4 abiertas |
| Documento técnico asociado | `ARCHITECTURE.md` v0.1 |

## 1. Propósito y fuentes de decisión

RiftboundAnalyst es un entrenador estratégico personal de Riftbound, orientado al análisis posterior a la partida. Debe ayudar a entender por qué una decisión es buena, qué alternativa tenía sentido con la información disponible y qué aprendizaje puede trasladarse a nuevas situaciones. El usuario juega de forma autónoma; el producto no juega ni recomienda acciones durante la partida.

Este documento traduce los objetivos OBJ-01 a OBJ-07 de `PROJECT_VISION.md` en requisitos verificables. Respeta los diez principios aprobados. Se apoya en `DOMAIN_KNOWLEDGE.md` (conceptos, perspectiva, SQP y taxonomía), `DATA_DISCOVERY.md` v0.2 (auditoría y restricciones), `STRATEGIC_REVIEW_FRAMEWORK.md` v0.1 (protocolo y anotaciones) y `ML_STRATEGY.md` v0.1 (experimentos y gates G0–G5). No sustituye una spec de implementación.

Evidencia disponible según las auditorías: cuatro juegos RiftAtlas v2, 1.138 frames, 43 tipos de eventos, dos series independientes, nueve retrocesos y 86 códigos de cartas en el inventario ampliado. Las manos y el orden del mazo de ambos jugadores están presentes en las muestras. Dos resultados se corroboraron con el BO3 y otros dos se registraron como concesiones. SR-001 tiene veredicto indeterminado. No existe aún un modelo entrenado, catálogo con cobertura verificada ni autorización confirmada. Estos datos sustentan la viabilidad inicial, no una garantía de cobertura de todos los replays.

## 2. Usuarios, alcance y trabajo a resolver

Usuario principal: jugador competitivo individual que quiere estudiar sus partidas, inicialmente con Kennen como piloto provisional. El desarrollador es también aprendiz de ML y necesita reproducir y comprender los experimentos. Revisores invitados pueden aportar partidas y anotaciones con permisos suficientes; no se contempla portal colaborativo ni cuentas de terceros en el MVP.

Trabajos del jugador:

- Después de jugar: importar una partida, localizar los momentos relevantes y entender qué cambió.
- Revisar una decisión: congelar el contexto anterior, plantear alternativas realistas y distinguir hechos de inferencias.
- Preparar futuras partidas: consultar aprendizaje y evidencia histórica de un matchup, sin asistencia durante el juego.
- Mejorar: registrar errores, buenas decisiones, dudas y ejercicios; comprobar si disminuyen los errores recurrentes en oportunidades comparables.

Se recopilarán replays de varias barajas (propios y aportados con autorización). El procesamiento será independiente de la leyenda, pero la primera revisión profunda se centrará en Kennen y provisionalmente Ornn. Confirmar baraja y versión antes de cerrar las fichas de matchup. No exigir distribución fija de 100 partidas ni interpretar las cifras orientativas de volumen como suficiencia estadística.

## 3. Entregas incrementales

| Release propuesta | Valor entregado | Dependencia |
|---|---|---|
| V0.1 Replay Analyst (MVP) | Importar, consultar, inspeccionar posiciones desde una perspectiva y registrar revisiones reproducibles | G0–G3 según la operación y el nivel de enriquecimiento; ver sección 9 |
| V0.2 Statistical Analyst | Descriptivos, casos similares, primeros experimentos de valor de estado | Calidad de dato; G4 antes de validar/publicar predicciones |
| V0.3 Strategic Analyst | Inferencia rival, análisis de cartas, patrones, evaluación de alternativas y errores | Evidencia y gates específicos EXP-002–007, G5 para supervisión estratégica |
| V1.0 Strategic Coach | Explicaciones híbridas, ejercicios y seguimiento; meta si autorizado y validado | Proveedor LLM y permisos; evidencia por módulo; investigación EXP-008 aparte |

El MVP no depende de un LLM, de una API de replays en vivo ni de un modelo entrenado. Un prototipo de explicación basado en hechos podría adelantarse si respeta todos los contratos y permisos; no es requisito de salida del MVP. Las versiones son propuestas, no fechas ni promesas de precisión.

### 3.1 Fuera de alcance inicial

Cliente jugable, bot, overlay, captura o lectura en directo, automatización de reglas, resolución exhaustiva de acciones legales, recomendaciones durante juego, scraping de API privada, publicación de datasets, cuentas multiusuario, servicios cloud, predicciones sin validar, optimización de decklists y meta en producción. No incluir ninguna funcionalidad condicionada por las políticas de las fuentes hasta resolver su alcance. Las reglas se consultan y contrastan por revisión humana, no mediante un simulador implícito.

## 4. Flujo de usuario del MVP

1. Exportar replay completado desde RiftAtlas y depositarlo en `replays/own/` o `replays/contributed/` (locales, ignorados por Git). Registrar procedencia y permiso de uso. Si no está autorizado, no incorporarlo al corpus analítico.
2. Importar lote local. Mostrar éxitos, duplicados, versiones incompatibles y cuarentena. Volver a importar no debe duplicar partidas.
3. Consultar histórico por fecha, serie, leyenda, matchup y resultado con procedencia; seleccionar juego y perspectiva.
4. Inspeccionar estado de un frame o ventana estable, avanzar/retroceder; ver puntos, zonas, recursos, cadena y cambios observados. No confundir eventos técnicos con decisiones.
5. Seleccionar una decisión y congelar su estado previo. Ocultar resultado, futuros eventos y secretos del rival durante la revisión ex ante; elegir otra perspectiva mediante una operación explícita, no mezclarlas.
6. Consultar identidad, coste y texto de cartas con referencia al catálogo versionado si disponible; marcar desconocidos y alternativas pendientes de verificar. Aplicar terminal scan manual, objetivos, alternativas, respuestas y SQP.
7. Guardar revisión, evidencia, veredicto condicionado, confianza y aprendizaje. Revelar ex post solo explícitamente; si se revela, marcar revisión no ciega y no sobrescribir la original. Consultar revisiones después de cerrar y reabrir el programa.

## 5. Requisitos funcionales del MVP

P0 = imprescindible para el MVP completo; P1 = deseable, puede aplazarse con justificación; F = posterior. Los identificadores son estables y se usarán en specs, tests y trazabilidad de arquitectura. Cualquier uso de datos está sujeto a autorización aplicable. Los criterios son objetivos de prueba, no resultados ya alcanzados.

| ID | Prioridad | Requisito | Criterio de aceptación |
|---|---|---|---|
| FR-001 | P0 | Registrar procedencia y permiso por fuente y finalidad (revisión, análisis, ML, divulgación, uso remoto) | Un fichero con permiso pendiente/denegado no genera derivados para esa finalidad; prueba con manifiesto sintético |
| FR-002 | P0 | Importar exportaciones locales RiftAtlas v2 sin llamadas externas | Con fixture válida, devuelve identificador, hash y resumen; una entrada inválida se registra sin detener otros archivos |
| FR-003 | P0 | Decodificar nodos y preservar el origen y versión | Frames y referencias reproducibles; rechaza referencias inválidas, ciclos y versiones no soportadas, sin inventar estados |
| FR-004 | P0 | Identificar juegos, series, exportaciones y duplicados | Reimportación idéntica no cambia conteos; vistas de mismo juego se vinculan sin duplicarlo; colisión ambigua se revisa manualmente |
| FR-005 | P0 | Conservar secuencia, eventos y correcciones | Retrocesos conservados en bruto; línea canónica trazable; si no se puede resolver, no emitir decisión final de esa rama |
| FR-006 | P0 | Identificar participantes, leyendas y versiones de deck | Mostrar ambas listas solo en contexto permitido; separar registrada/efectiva; cuantificar diferencias de sideboard con evidencia |
| FR-007 | P0 | Resolver y registrar resultado y modo de cierre | Resultado explícito o corroborado, con fuente y confianza; empate/desconocido/concesión no se convierten en victoria por puntos automáticamente |
| FR-008 | P0 | Histórico local filtrable | Buscar por leyenda, matchup, serie, fecha y estado de resultado; una serie BO3 conserva sus tres juegos sin duplicar conteos |
| FR-009 | P0 | Navegación y reconstrucción factual | Elegir frame y ver estado registrado, turno, fase y puntos; distinguir actor de jugador activo; contrastar contra replay visual cuando esté autorizado |
| FR-010 | P0 | Mostrar zonas, instancias, runas, contadores y cadena | Transiciones verificables por IDs de instancia; indicar campos ausentes y efectos no calculados; nunca llamar Might efectivo al Might base |
| FR-011 | P0 | Construir observaciones por actor y tiempo | Una vista ex ante no contiene identidades ocultas rivales, orden desconocido, futuro, resultado ni metadatos que los revelen; pruebas de no interferencia |
| FR-012 | P0 | Enriquecer cartas con catálogo autorizado local/versionado | Cada código normalizado tiene un mapeo único válido o estado explícito missing/ambiguous; informe de cobertura y contraste de costes/textos |
| FR-013 | P0 | Seleccionar una decisión con límites revisables | Una secuencia de pago, movimiento y resolución puede agruparse manualmente con pre_frame y evidencias; no asumir que un frame = decisión |
| FR-014 | P0 | Aplicar protocolo de revisión estratégico | Capturar terminal scan, objetivos, alternativas, legalidad, respuestas y siete dimensiones SQP con justificaciones; admitir desconocidos |
| FR-015 | P0 | Guardar veredicto y aprendizaje | Etiquetas del dominio, severidad y confianza separadas; veredicto no indeterminado exige evidencia, alternativa, supuesto decisivo y condición de reversión |
| FR-016 | P0 | Mantener revisiones independientes/versionadas | Dos revisores o dos versiones no sobreescriben evidencias; distinguir revisión ciega, parcial y no ciega; recuperación tras reinicio |
| FR-017 | P0 | Separar revisión ex ante y ex post | Resultado/futuros/secretos no aparecen al iniciar revisión; revelar explícitamente cambia estado de cegamiento y queda registrado |
| FR-018 | P0 | Exponer calidad y limitaciones | Informe de errores de parser, replays incompletos, retrocesos, resultados dudosos, cobertura de cartas y visibilidad; estados parcial/unknown/blocked |
| FR-019 | P1 | Exportar revisiones permitidas para lectura local | Exportación estructurada y legible con IDs seudonimizados, versiones y evidencias; no incluir datos ocultos o privados por defecto |
| FR-020 | P1 | Consultar resumen descriptivo personal | Conteos por juego/serie con denominadores, exclusiones y versiones; no afirmar causalidad ni mostrar meta global |

### 5.1 Reglas de negocio

- FR-003/005: el parser reproduce el estado registrado, no valida legalidad del juego. Nunca corregir silenciosamente una acción o rellenar un hueco con predicción.
- FR-004: hash de fichero detecta copia exacta; identidad de juego y serie necesita validación adicional. No agrupar por nombre de sala o lista de jugadores exclusivamente.
- FR-006/011: la lista rival puede estar en el JSON sin ser conocida durante la partida. La política de lista abierta/cerrada y revelaciones debe declararse. Desconocido no equivale a vacío.
- FR-007: conservar ganador, motivo de cierre, fuente y elegibilidad separadamente. La victoria por concesión temprana no demuestra ventaja estratégica.
- FR-013: agrupar acción, pagos, azar, elecciones internas y respuestas sin atribuirlos todos al jugador original. Registrar pases observables y no inventar ventanas omitidas.
- FR-014: primero revisar estados terminales (victoria y derrota inmediata), legalidad y respuesta; no certificarlos si falta información. Las dimensiones SQP no se suman en una nota universal.
- FR-015: usar `best_among_reviewed`, `reasonable`, `improvable`, `error`, `indeterminate`; severidad `low/medium/high/unknown`, confianza `low/medium/high` con razón. No declarar error solo por perder o por desviarse de la línea frecuente.
- FR-017: ocultar futuro tanto en la interfaz como en el objeto de datos servido. El usuario puede recordar la partida; revisión ciega de interfaz no garantiza cegamiento humano.

### 5.2 Experiencia de uso y superficies propuestas

| Pantalla/operación | Contenido | Exclusiones |
|---|---|---|
| Importación y diagnóstico | Carpeta local, resumen por archivo, códigos sin catálogo, advertencias y estado de permisos | No autoimportar desde juego activo |
| Histórico | Series/juegos, filtros, resultado y evidencia de cierre | No ranking público |
| Visor | Línea temporal, fase, zonas, cartas propias, información rival visible, diferencias | No mostrar mazo futuro ni manos rivales ocultas |
| Revisión | Estado congelado, plantilla SR, SQP, veredicto y revisión ex post explícita | No sugerencias automáticas no validadas |
| Conocimiento | Fichas de cartas y matchup, fuentes y vigencia | No mostrar texto/activos no autorizados |

Se prioriza una CLI y consultas reproducibles para desarrollar primero los fundamentos. Una interfaz local mínima para histórico, visor y formulario de revisión es una propuesta para completar la experiencia del MVP; se puede implementar tras validar la capa de aplicación. No se exige réplica visual de RiftAtlas ni imágenes de cartas. Navegación y formularios deben permitir revisar sin revelar la información que se intenta ocultar.

## 6. Requisitos funcionales posteriores y ML

| ID | Release orientativa | Capacidad | Condición de aceptación / límite |
|---|---|---|---|
| FR-101 | V0.2 | Estadística por matchup, mulligan, sideboard y cartas | Denominadores por juego y exposición; versiones, sesgo y soporte visible; permisos; no causalidad |
| FR-102 | V0.2 | State Value Model (EXP-001) | Gates G0–G4; comparación con B0/B1, log loss ponderada, Brier/calibración, cobertura; modelo no aprobado no se sirve como predicción fiable |
| FR-103 | V0.2 | Recuperar situaciones similares (EXP-002) | Vecinos trazables con diferencias, relevancia revisada, abstención sin soporte; sin buscar por resultados futuros |
| FR-104 | V0.3 | Inferencia rival (EXP-003) | Etiquetas privadas autorizadas separadas; evaluar calibración/cobertura; no afirmar mano exacta |
| FR-105 | V0.3 | Valor de cartas y matchups (EXP-004) | Separar inclusión, robo, mulligan, uso y momento; asociaciones contextualizadas, no efecto causal |
| FR-106 | V0.3 | Patrones de posiciones (EXP-005) | Estabilidad y utilidad de clusters; no equivalen a clases de habilidad ni calidad |
| FR-107 | V0.3 | Ranking de alternativas (EXP-006) | G5; alternativas verificadas, comparación y anotaciones suficientes; empate/abstención y desacuerdos |
| FR-108 | V0.3 | Identificar errores y patrones de aprendizaje (EXP-007) | Etiquetas revisadas; detectar por oportunidades y no solo derrotas; precisión/recobrado por tipo y evaluación humana |
| FR-109 | V1.0 | Coach LLM posterior a la partida | Evidencias y fuentes versionadas, perspectiva, veredicto condicionado, explicación y pregunta de aprendizaje; abstención si insuficiente |
| FR-110 | V1.0 | Seguimiento personal y ejercicios | Mostrar evolución por concepto en oportunidades comparables; prueba de transferencia a nueva situación; win rate solo complemento |
| FR-111 | Futuro | Datos competitivos y meta | Permiso específico, ventana temporal y representatividad; no integrar si prohibido |
| FR-112 | Futuro | Modelos avanzados (EXP-008) | Nueva spec y aprobación; soporte de acciones, incertidumbre contrafactual, restricciones de reglas/simulación; no asumir que RL resuelve el problema |

El coach debe distinguir hechos, resultados de modelos, reglas verificadas e hipótesis; no inventar estadísticas ni citas. Para cada estimación mostrar versión, contexto de validación y límites. No interpretar SHAP como causalidad ni una caída de V como prueba de error. Con modelos no disponibles o fuera de dominio, utilizar hechos autorizados y revisión humana; permitir `indeterminate`. El usuario debe poder cuestionar y corregir una explicación sin modificar la evidencia original.

## 7. Requisitos no funcionales

| ID | Requisito | Criterio de aceptación propuesto |
|---|---|---|
| NFR-001 | Local-first y offline | Con datos autorizados ya disponibles, importar, consultar y anotar sin internet; ninguna dependencia obligatoria de LLM o API |
| NFR-002 | Privacidad y control de finalidad | Raw y derivados privados fuera de Git; permisos separados; ninguna llamada remota por defecto; no secretos en logs; prueba de filtrado |
| NFR-003 | Trazabilidad | Revisión y feature recuperan juego/serie, frame, perspectiva, catálogo, reglas y versiones de transformación |
| NFR-004 | Reproducibilidad | Mismo input y configuración producen mismos datos lógicos y splits; timestamps operativos no se confunden con contenido |
| NFR-005 | Idempotencia y recuperación | Interrupción o error no duplica filas ni publica snapshot parcial; importación repetida y recuperación probadas |
| NFR-006 | Robustez | Versiones desconocidas, datos incompletos, errores de referencias y ausencia de catálogo se manejan explícitamente; no silenciosamente |
| NFR-007 | Rendimiento local razonable | Medir importación, memoria y navegación con 4 y luego ~20 replays; objetivo piloto tentativo < 2 s p95 para consultas simples calentadas en equipo registrado; ajustar tras benchmark, no garantía |
| NFR-008 | Mantenibilidad | Núcleo desacoplado de UI/ML/proveedores; dependencias fijadas al implementar; tests unitarios e integración con fixtures sintéticas |
| NFR-009 | Explicabilidad | Cada veredicto cita evidencia y supuestos; ausencia de evidencia implica abstención; no probabilidades inventadas |
| NFR-010 | Seguridad temporal | Tests de observaciones por actor, exclusión de futuro y splits por serie; ningún acceso al bruto desde UI ex ante/feature builder |
| NFR-011 | Capacidad de aprendizaje técnico | Cada spec y experimento explica algoritmo, pérdida/métrica, alternativas, limitaciones y resultados reproducibles |
| NFR-012 | Retención y revocación | Identificar qué datos derivan de una fuente; suspender usos revocados, retirar derivados/modelos afectados según permiso; documentar procedimiento y límites |

## 8. Escenarios de aceptación (Given / When / Then)

| ID | Given | When | Then | Requisitos |
|---|---|---|---|---|
| AT-01 | Fixture v2 sintética autorizada | Importo dos veces | Un juego y dos intentos auditados; conteos estables | FR-001–004 |
| AT-02 | Dos exports de un mismo juego y uno ambiguo | Importo lote | Vinculo los dos confirmados; tercero a revisión, no fusión falsa | FR-004 |
| AT-03 | Secuencia con pago, movimiento, resolución y rewind | Selecciono decisión | Preestado correcto, ramas y evidencias; retroceso no contado como elección final sin verificación | FR-005/013 |
| AT-04 | Dos estados con distinta mano oculta rival y futuro pero misma historia visible | Construyo observación/consulto visor | Misma información ex ante; tampoco se filtra mediante logs, IDs, listas o resúmenes | FR-011/017, NFR-010 |
| AT-05 | Códigos válidos, desconocidos y ambiguos | Enriquezco | Cobertura y estado por código, sin duplicar instancias | FR-012 |
| AT-06 | Concesión, resultado explícito y juego incompleto | Consulto histórico | Cada resultado tiene fuente y cierre; desconocido no inferido por marcador | FR-007/018 |
| AT-07 | Posición sin alternativas verificadas | Intento cerrar como error | Validación exige evidencia o queda indeterminado; conserva borrador | FR-014/015 |
| AT-08 | Dos revisiones y revelación ex post | Guardo/reabro | Ambas revisiones trazables; la revelación no altera revisión previa | FR-016/017 |
| AT-09 | Fuente con uso ML pendiente o revocado | Solicito dataset | Se excluye o bloquea; informa motivo y dependencias | FR-001, NFR-002/012 |
| AT-10 | Datos locales y red deshabilitada | Recorro flujo MVP | Histórico, visor y anotación operativos sin API/LLM | NFR-001 |
| AT-11 | Si se autoriza el corpus inicial | Audito sus cuatro exports | Comparo 1.138 frames y 43 tipos con auditoría; preservo discrepancias y valido secuencias visualmente, no fuerza números | FR-003/005/009/018 |
| AT-12 | Modelo no aprobado o caso fuera de soporte | Solicito valoración futura | No ofrece probabilidad fiable ni veredicto automático; explica limitación | FR-102/109 |

Caso de referencia SR-001: el estado previo del frame 6 y la secuencia 7–17 de Trifarian Captain de 35EYZ permiten probar navegación, cambios de recursos y agrupación. La prueba de datos no implica aprobar la jugada: el veredicto sigue indeterminado. Los datos reales solo se incorporarán a tests locales según permisos; en Git se usarán fixtures sintéticas.

## 9. Gates, alcance aceptable y pendientes

Usar los mismos G0–G5 que `ML_STRATEGY.md` para no crear dependencias contradictorias:

| Gate | Condición | Qué bloquea |
|---|---|---|
| G0 | Permisos por fuente/participante/finalidad confirmados | Tratamiento real condicionado, distribución y entrenamiento; se permite diseño y fixtures sintéticas |
| G1 | Parser, resultados, series, rewind y estados contrastados | Declarar reconstrucción fiable |
| G2 | Catálogo autorizado y cobertura/reglas comprobadas | Análisis enriquecido y conclusiones tácticas dependientes |
| G3 | Máscara temporal y por perspectiva probada | Revisión ex ante fiable y datasets ML |
| G4 | Series independientes, soporte y splits adecuados | Publicar/validar predictor generalizable |
| G5 | Revisiones, alternativas y anotaciones consistentes | Ranking y detector estratégico supervisado |

Para aceptar el MVP: requisitos P0 cumplidos (o cambio de alcance explícitamente aprobado), AT-01–11 ejecutados en lo aplicable, G0–G3 para las operaciones ofrecidas, trazabilidad y revisión humana de casos reales autorizados. G4/G5 no son requisitos para guardar revisiones manuales, sí para afirmar validez de los futuros modelos. La muestra de ~20 juegos y 10 decisiones sirve para explorar fallos; no demuestra cobertura estadística. Si G0 impide tratar datos reales, solo se podrá entregar prototipo sintético, no afirmar que el MVP está validado con partidas reales. Si G2 no se supera, ofrecer visor factual parcial con limitaciones, no dar por aceptado el enriquecimiento P0.

Métricas de éxito de producto: proporción de importaciones elegibles exitosas, reconciliación de estados, cobertura catálogo, fallos de privacidad (objetivo cero en pruebas definidas), proporción de revisiones completas, tiempo y facilidad de revisión, acuerdo y desacuerdos de revisores, comprensión y transferencia del aprendizaje. Las métricas de ML se definen en sus specs; no son métricas de lanzamiento del MVP.

Pendientes de 0.3/0.4: validar los 86 códigos, reglas y replay visual, máscara, resultados y deduplicación, autorización, ampliar muestra, confirmar Kennen/lista y matchup, completar nueve revisiones exploratorias y contrastar anotaciones. Pendientes de producto: aprobar las releases, UI mínima, política de conservación y borrado, decisión de LLM local/remoto, población objetivo y criterios de soporte del ML.

## 10. Control documental y paso siguiente

- 0.1: primera propuesta de requisitos, derivada de los cinco entregables previos. No se ha implementado, entrenado ni validado un nuevo modelo.
- `ARCHITECTURE.md` asigna módulos y contratos a los FR/NFR anteriores; las specs los convierten en tareas y pruebas.
- En 0.7 se prepararán `DEVELOPMENT_GUIDELINES.md`, `AGENTS.md`, `ROADMAP.md` y primera spec de datos. No arrancar implementación real condicionada sin los permisos/gates pertinentes.
- Las decisiones nuevas (nombres de releases, CLI primero, interfaz local mínima, objetivo tentativo de latencia) son propuestas revisables. No alteran los principios aprobados ni sustituyen el consentimiento del usuario.
