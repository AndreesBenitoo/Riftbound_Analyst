# SPEC-001 — Tasks

Estado de la spec: aprobada para T01 con alcance sintético. Orden de ejecución; aprobación owner antes de implementar cada tarea o bloque acordado. Ninguna tarea obliga a leer datos reales.

| Tarea | Dependencias | Trabajo y entregable | Evidencia esperada |
|---|---|---|---|
| T01 Bootstrap (`validated`) | aprobación req/diseño | preparar Python 3.12, uv, pyproject/lockfile, paquete mínimo, Pytest, Ruff, README e ignore | sincronización desde el lockfile, prueba de humo, lint y formato, reglas de Git comprobadas; contribución a R001-09 (NFR-008/011) |
| T02 Permisos/descubrimiento | T01 | `ingestion/permissions.py`, `discovery.py`, contratos; raíz explícita, deny-by-default, sin red, pruebas antes de apertura | A001-03/11/12; pruebas de symlinks, permisos ausentes, expiración |
| T03 Decoder v2 | T01 | `ingestion/riftatlas_v2.py`, fixtures inventados, límites, referencias, raíz y frames | A001-04/05/08/09; propiedades de DAG, no mutación, campos desconocidos; review data-reviewer |
| T04 Persistencia e import | T02/T03 | `storage/bronze.py`, `ingestion/service.py`, CLI; hash, registro, staging y transacciones | A001-01/02/06/07/10/11/12; fallo inyectado y reintento |
| T05 Validación sintética integral | T04 | suite CLI offline, trazabilidad FR/NFR, revisar diff con reviewer | resultados reales de tests; README comandos; incidencias clasificadas |
| T06 Auditoría real local (condicional) | T05 + G0 | ejecutar únicamente en entorno autorizado por owner; comparar conteos y manifest de 4 archivos; no envío de contenidos | informe agregado, sin identificadores privados, discrepancias y bloqueo si no autorizado |
| T07 Cierre y transición | T05; T06 si autorizado | revisión y explicación del código, aceptación limitada, roadmap, preparar 002 | evidencias, riesgos pendientes, decisión owner; no cerrar G1–G5 |

## Checklist de control
- [x] El propietario aprueba requisitos, diseño aplicable y ejecución de T01 el 2026-12-07, con alcance sintético.
- [x] T01 implementada y validada localmente. Aceptación del propietario pendiente.
- [ ] T02 Permisos y descubrimiento.
- [ ] T03 Decoder y pruebas.
- [ ] T04 Bronze e interfaz.
- [ ] T05 Aceptación sintética y revisión.
- [ ] T06 Autorización G0 y auditoría real (si procede).
- [ ] T07 Cierre por owner; si G0 pendiente, únicamente prototipo sintético.

## Handoff de cada tarea
Task / estado / FR-NFR y A001 / ficheros / comandos y salida real / riesgos / decisiones / explicación técnica / siguiente tarea. No marcar aceptación sin pruebas ni aprobación. T02 y T03 pueden estudiarse en paralelo; integrar secuencialmente y evitar escrituras concurrentes.

### Evidencia de T01 · 2026-12-07

- CPython 3.12.7 y uv 0.13.13 en macOS arm64. `uv lock --check --offline --python 3.12 --no-python-downloads` confirmó el bloqueo.
- `uv sync --locked --offline --python 3.12 --no-python-downloads` instaló el proyecto en un entorno temporal nuevo desde la caché local.
- `uv run --no-sync python -m pytest -q` dio `1 passed`. `uv run --no-sync ruff check src tests` pasó y `uv run --no-sync ruff format --check src tests` dio `2 files already formatted`.
- Una importación aislada con `python -I` desde fuera del repositorio encontró el paquete y su versión instalada. `git check-ignore` con rutas ficticias confirmó reglas de datos, secretos, entornos y cachés. El manifiesto y el lockfile se pueden versionar.
- Revisión local del cambio sin subagentes. Se cubrió la parte de arranque de R001-09. La validación de la ingesta y los gates G0–G5 siguen pendientes.
