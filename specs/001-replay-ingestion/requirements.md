# SPEC-001 — Ingesta de replays

Versión 0.1 | 2026-12-07 | Estado: aprobado para T01 con alcance sintético

## Objetivo
Construir una primera unidad ejecutable local que descubra, valide, decodifique e ingiera exportaciones RiftAtlas v2 autorizadas de manera idempotente y auditable. Preparar Bronze sin asumir que una exportación equivale a una partida. El alcance inicial aprobado en el futuro puede ser exclusivamente sintético. No hay código ni pruebas ejecutadas todavía.

Fuentes: `docs/DATA_DISCOVERY.md` §2–5, `docs/PRODUCT_REQUIREMENTS.md` FR-001–004/018, NFR-001–006/008/011/012, AT-01/02/09/10/11; `docs/ARCHITECTURE.md` §5.1, 6, 8, 11–12. Esta spec cubre parcialmente dichos requisitos: las identidades de juego/serie y duplicados entre perspectivas se completan en 002; las pruebas integrales AT-01/02/09/10/11 no se dan por superadas aquí.

## Requisitos específicos
| ID | Requisito | Trazabilidad |
|---|---|---|
| R001-01 | Entrada local de ficheros JSON desde ruta explícita; modo lote aislado, sin red ni credenciales. | FR-002, NFR-001 |
| R001-02 | Verificar autorización vigente para almacenamiento y finalidad de la petición antes de leer/copiarlos/derivarlos; synthetic explícito y separado. No aceptar una bandera global como permiso. | FR-001, NFR-002/012 |
| R001-03 | Calcular SHA-256 sobre bytes y tamaño, registrar procedencia y versión; preservar original autorizado sin modificarlo. | FR-002/003, NFR-003/004 |
| R001-04 | Resolver envelope `format`, `version`, `nodes`, `root` y referencias v2 de forma acotada y determinista. Rechazar malformados, ciclos y versiones no soportadas. | FR-003, NFR-006 |
| R001-05 | Verificar estructura mínima de payload y frames sin inventar datos; preservar campos desconocidos sin ejecutar su contenido. | FR-003/018 |
| R001-06 | Reimportación idéntica no duplica contenido Bronze; cada intento queda auditado y permiso se revalida. No deduplicar juegos por hash ni por ID de sala. | FR-004, NFR-005 |
| R001-07 | Registrar estado, contadores y motivos de errores sin datos privados; una entrada inválida no impide otras autorizadas. | FR-018, NFR-002/006 |
| R001-08 | Interrupción no publica importación incompleta; reintento recuperable. | NFR-004/005 |
| R001-09 | Entregar pruebas sintéticas reproducibles y documentación de uso y aprendizaje. T01 cubre entorno, README de arranque y prueba de humo. T03 aporta la explicación del decodificador y T05 verifica la suite sintética integral. | NFR-008/011 |

## Criterios de aceptación locales
| ID | Given | When | Then |
|---|---|---|---|
| A001-01 | JSON inventado válido v2, permiso fixture | importar | resumen correcto, hash verificable, manifest y archivo autorizado |
| A001-02 | mismo fichero dos veces, incluso bajo otro nombre | importar | un blob, dos intentos; no duplicar contenido ni suponer juego único |
| A001-03 | permiso pending/denied/expired/revoked o ausente | solicitar import | bloquear antes de abrir payload; no copiar ni emitir derivados; intento redacted |
| A001-04 | referencias fuera de rango, booleanos/negativos, ciclos, tipos/nodos/root inválidos, versión desconocida | decodificar | error tipado, sin éxito ni publicación |
| A001-05 | JSON corrupto, claves duplicadas, tamaño o expansión excesiva | importar | rechazo explícito acotado, sin traceback privado |
| A001-06 | lote con válido e inválido | importar | válido disponible, inválido registrado, salida de lote no exitosa parcial |
| A001-07 | fallo inyectado entre staging y commit | reiniciar y reintentar | ningún registro válido apunta a archivo ausente; sin duplicados; orphan gestionado |
| A001-08 | campos nuevos y acciones desconocidas | importar | conservar raw, advertir si aplica; no afirmar legalidad ni normalizar silenciosamente |
| A001-09 | red deshabilitada y solo fixtures | ejecutar | suite sin llamadas externas, sin catálogo ni ML |
| A001-10 | dos exports distintos con mismo ID de replay o metadatos compatibles | importar | dos hashes auditados; marcar posible vínculo para 002 sin fusión |
| A001-11 | permiso revocado tras import | volver a solicitar | bloquear aunque hash exista; no exponer datos; registrar necesidad de retirada según política |
| A001-12 | strings con identificadores/manos sintéticos en fallo | revisar stdout/log | ningún contenido sensible ni rutas absolutas se filtran |

## Fuera de alcance
Normalizar juegos, series, zonas, resultados, sideboard y rewind; reconstruir perspectivas; buscar cartas por API; interpretar reglas; generar features, entrenar, LLM o UI. No crear un simulador. No validar los 4 replays reales hasta G0 y autorización del contexto de ejecución. No convertir campos ausentes a cero. No incorporar datos reales al repo ni al contexto de agentes.

## Aprobación
El propietario aprobó los requisitos y el diseño aplicables a T01 el 2026-12-07, con alcance sintético. Las decisiones de T02 en adelante requieren su propia aprobación. G0 sigue pendiente.
