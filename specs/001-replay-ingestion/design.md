# SPEC-001 — Diseño técnico

v0.1 | aprobado para T01 con alcance sintético | depende de requirements.md

## 1. Decisión propuesta
Python local, CLI argparse, lógica de decodificación pura, archivo raw inmutable y registro Bronze DuckDB. DuckDB es candidato para T04 y requiere aprobación antes de incorporarlo. No Parquet de estados ni Polars hasta 002. Un escritor local; no servicio, UI ni API. Pydantic es candidato futuro para contratos complejos; dataclasses tipadas y validación explícita son suficientes en esta primera frontera. Comparar alternativas SQLite (transaccional, menor dependencia) vs DuckDB (coherencia analítica); si se elige SQLite, registrar ADR y ruta de migración antes de programar.

T01 usa Python 3.12, uv y un archivo de bloqueo versionado. Pytest y Ruff son dependencias de desarrollo. El paquete se instala desde `src/` y las dependencias de ejecución se incorporarán según las necesidades de cada spec.

## 2. Contrato observado y fixture
Envelope exacto observado en los cuatro archivos: claves `format`, `version`, `nodes`, `root`; `format = riftatlas-replay`, versión 2; root es referencia `{ "r": índice }`. Nodo `['o', [[clave, valor], ...]]` para objeto, `['a', [valor, ...]]` para lista. Las referencias reutilizan subestructuras. Payload raíz tiene frames, players, replayId, viewerPlayerId, timestamps y capacidades. `frames` conserva orden, `index`, `sequence`, `actionType`, `state` y otros campos opcionales. No contrato oficial estable; confirmar con pruebas y adaptar versiones explícitamente.

Ejemplo totalmente inventado (mínimo didáctico, no export real):
```json
{"format":"riftatlas-replay","version":2,"nodes":[["o",[["phase","play"]]],["o",[["index",0],["sequence",0],["actionType","synthetic_start"],["state",{"r":0}]]],["a",[{"r":1}]],["a",[]],["o",[["replayId","synthetic-001"],["viewerPlayerId","synthetic-p1"],["players",{"r":3}],["frames",{"r":2}]]]],"root":{"r":4}}
```
El fixture de integración deberá reflejar el contrato mínimo aprobado (p. ej. dos jugadores ficticios si se exige); no afirmar que el ejemplo cumple reglas del juego. No imponer valores de enums de acciones ni formato de IDs sin evidencia. Las capacidades de perspectiva del export no son permisos legales.

## 3. Decoder y límites
1. Leer bytes con límite y verificar UTF-8/JSON estricto, sin NaN/Infinity ni claves duplicadas. Validar envelope; enteros exactos, no bool.
2. Validar cada nodo y pares objeto, etiquetas, tipos y referencias exactas de una sola clave `r`; no aceptar objetos inline inesperados bajo v2 sin decisión de compatibilidad. Comprobar índice entero no negativo en rango, raíz objeto, detectar ciclos con estados white/gray/black o equivalente. Validar incluso nodos no alcanzables; no resolver nodos sobrantes para generar salida.
3. Memoizar nodos resueltos y no mutarlos. El grafo compartido evita repetir memoria; DFS acotado o iterativo, no confiar en límite de recursión de Python. Contabilizar expansión lógica de un DAG (incluyendo multiplicidad) con saturación, no solo número de nodos; no serializar ni imprimir el payload completo. No eval/exec, no seguir instrucciones/URLs del contenido.
4. Validar payload raíz y estructura mínima de frames (`frames` lista, `state` objeto, `index`/`sequence` enteros y `actionType` string; requerir IDs mínimos no vacíos tras verificar contrato). Ausencia de opcionales = unknown. Advertir sobre secuencias no monótonas o duplicadas y conservar evidencia para 002; no cambiar orden ni aplicar rewind.
5. Devolver resumen no sensible (format/version, frame_count, warnings) y estructura interna de acceso restringido, sin export automático de manos ni estados.

Límites iniciales candidatos configurables: archivo 32 MiB, 100.000 nodos, profundidad 128, 5 millones de ocurrencias lógicas expandidas. No son benchmarks; probar casos límites sintéticos, medir posteriormente corpus autorizado y ajustar por ADR. Controlar tamaño antes y durante lectura; un JSON con nesting excesivo debe rechazarse sin crash. Registrar código de error y mensaje constante sin volcar datos.

## 4. Contratos y almacenamiento
- `ImportRequest(path, purpose, permission_ref)`; modo sintético separado con entradas explícitamente de fixture; no es un override para reales. Rutas bajo raíces autorizadas, resolver symlinks y rechazar escapes, no seguir enlaces ni escanear directorios implícitos. Lectura de archivo finalizado; verificar consistencia/hashes al copiar. Permiso se comprueba por contribución/fuente y finalidad de almacenamiento y uso; estado, vigencia, evidencia y revocación. No inferir consentimiento por ruta. Registry y logs privados por permisos SO. El mecanismo de configuración de permisos queda por acordar para T02. El manifiesto real se mantiene fuera de Git.
- `DecodedReplay` restringido: envelope version, payload, summary; `ImportResult`: attempt_id, sha256 opcional, status, frame_count opcional, error_code, warning codes. Estado `imported`, `duplicate`, `blocked`, `rejected`, `failed`, `in_progress`; no mensajes derivados de contenido ni rutas privadas. CLI usa resumen, no payload.
- Bronze `source_permissions` (permission_ref, source/contribution, purpose, status, validity, evidence ref, revision), `raw_replays` (sha256 PK, relative_blob_path, bytes, format, version, frame_count, imported_at, decoder_version), `import_attempts` (attempt_id PK, permission_ref, purpose, status, sha256 nullable, redacted_source_ref, timestamps, code). Vincular varios permisos/procedencias al mismo hash vía intentos; nunca conceder acceso a todos por existencia de blob. Auditoría restringida, no identidades reales en stdout. G0 puede bloquear el corpus completo.
- Raw content-addressed `data/bronze/replays/<sha256>.json` y registry `data/riftbound.duckdb`; staged files en mismo FS. Synthetic namespace separado (p. ej. carpeta temporal) sin mezclar con reales. No DB ni Parquet con datos reales en Git.

## 5. Flujo e idempotencia
Registrar intento de mínima información; verificar permiso antes de leer. Validar/hash y decodificar. Si existe hash, comprobar integridad y permisos, actualizar solo intento; no dedup de juegos. Para nuevo hash, escribir staging, validar digest, fsync según soporte, mover de forma atómica en mismo FS sin sobrescribir raw existente, transacción DB para publicación/estado del intento. FS y DB no forman una sola transacción: fallo antes de commit puede dejar blob huérfano, nunca válido sin registro; recuperar/quarantinar con herramienta explícita, no borrar originales. Fallos después de commit devuelven estado verificable en siguiente ejecución. Simular interrupciones; manejar staging abandonado y `in_progress` con reintento trazable. Verificar permiso también al leer derivados en futuras specs; bloqueo no equivale a borrado automático. No copiar archivos inválidos/denegados a cuarentena si no están autorizados; registro de error basta.

## 6. Interfaz y pruebas
CLI candidata `python -m riftbound_analyst ingest --input <path> --purpose <purpose> --permission-ref <ref>`; para pruebas, usar raíz de fixture separada con permiso sintético explícito. Definir flags definitivos en T04. Salida JSON de resumen por archivo/lote, exit 0 todos válidos o duplicate, 2 parcial/rechazado/bloqueado, 1 fallo operativo; probar códigos. No endpoint de red. Tests unitarios decoder y permisos; integración registry + filesystem en tmp_path, failure injection, hashes, log redaction; test CLI y reproducibilidad. Comparación de logs/fixtures no depende de código real. Real corpus: cuando autorizado, owner ejecuta local y comparte solo agregados permitidos, contrastar 4 exports/1.138 frames/43 tipos como referencia histórica, discrepancias investigadas, no forzar igualdad. Los tipos y secuencia canónica serán responsabilidad de 002.

## 7. Decisiones pendientes
Quedan por aprobar el backend de Bronze, los límites, la configuración de permisos, el contrato mínimo y la recuperación por plataforma. El diseño no prueba que una jugada sea legal ni que un frame represente decisión.
