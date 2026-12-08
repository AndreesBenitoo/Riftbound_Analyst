# Primer arranque con Codex en VS Code

Copia los archivos nuevos a la raíz del repo conservando `.agents` y `.codex`. Fusiona README y .gitignore si existen. Conserva los siete documentos previos en docs/. No copies el ZIP ni este paquete encima de carpetas privadas. No habilites acceso a replays reales desde el agente: una sesión local en VS Code puede utilizar un modelo remoto. Para empezar, usa un workspace separado con docs/código/fixtures sintéticas y sin replays ni datos privados. El propietario podrá correr localmente la herramienta sobre archivos autorizados más adelante.

Abre la raíz correcta del workspace, verifica `git status --short`, `git ls-files`, e ignora rutas privadas (`git check-ignore -v replays/own/example.json data/test.parquet`). Comprueba que no hay archivos privados ya rastreados. Abre una nueva sesión de Codex. No habilites permisos amplios ni ejecutes instalaciones todavía.

## Prompt inicial (solo lectura)

> Estamos empezando RiftboundAnalyst mediante Spec-Driven Development. Lee AGENTS.md, docs/ROADMAP.md, docs/DEVELOPMENT_GUIDELINES.md y specs/001-replay-ingestion/{requirements,design,tasks}.md. Consulta las secciones pertinentes de PRODUCT_REQUIREMENTS, ARCHITECTURE y DATA_DISCOVERY. Confirma qué instrucciones, skills y agentes del repo puedes detectar. No leas replays, datos privados ni PDF, no modifiques archivos, no instales dependencias ni uses servicios externos. Dame un resumen de la arquitectura, las restricciones G0–G5, el objetivo y fuera de alcance de 001, y las decisiones técnicas pendientes antes de T01. Revisa inconsistencias y dime qué comprobaríamos para aceptar T01. No implementes nada aún.

## Segundo prompt (solo después de aprobar)

> Apruebo requirements/design de 001 con el alcance sintético acordado y autorizo únicamente T01 Bootstrap. Usa la versión de Python y gestor que hemos acordado. Antes de editar, presenta los archivos, comandos y tests. No leas replays reales, no ejecutes instalaciones sin autorización, no avances T02–T07. Ejecuta las pruebas sintéticas pertinentes y explícame las decisiones en español. Devuelve evidencia y pendientes.

Si la extensión no detecta skills/agentes, usa sus archivos directamente en un chat separado. La configuración de este paquete no se ha probado en tu VS Code y no contiene un proyecto Python ejecutable. T01 es la primera implementación real.
