# RiftboundAnalyst

Proyecto personal de aprendizaje estratégico de Riftbound mediante análisis posterior a la partida, ML local y futuro entrenador LLM. El alcance actual es el arranque técnico de T01.

## Inicio
1. Revisar `docs/PROJECT_VISION.md`, `docs/ROADMAP.md`, `docs/DEVELOPMENT_GUIDELINES.md` y `AGENTS.md`.
2. Conservar replays privados en `replays/own/` y `replays/contributed/` fuera de Git y del contexto de agentes remotos. Confirmar permisos por finalidad. No incluir archivos reales en tests.
3. Abrir la raíz en VS Code y consultar las instrucciones del proyecto al comenzar una sesión de Codex.
4. Consultar el alcance aprobado y la evidencia de T01 en [la spec 001](specs/001-replay-ingestion/tasks.md).

## Entorno y comprobaciones

Instala Python 3.12 y [uv](https://docs.astral.sh/uv/getting-started/installation/). En macOS con Homebrew, ejecuta `brew install uv` si la herramienta aún no está instalada. La primera sincronización puede descargar paquetes. El entorno del proyecto se crea en `.venv`.

Desde la raíz del repositorio, ejecuta lo siguiente.

```sh
uv --version
uv sync --locked --python 3.12 --no-python-downloads
uv run --no-sync python --version
uv run --no-sync python -m pytest -q
uv run --no-sync ruff check src tests
uv run --no-sync ruff format --check src tests
```

`pyproject.toml` declara las dependencias y `uv.lock` fija las versiones resueltas. `--locked` exige que el bloqueo esté al día. `--no-python-downloads` usa un Python 3.12 ya instalado. Después de sincronizar, `--no-sync` ejecuta las comprobaciones con ese entorno. La prueba de humo verifica que Python puede importar el paquete y encontrar los metadatos de su instalación.

El ZIP de fase 0.7 contiene solo archivos de planificación/configuración, sin datos ni código del producto. Si ya hay README/.gitignore, fusionarlos manualmente. No sustituir documentos anteriores. Ver `docs/AGENT_WORKFLOW.md` para agentes y skills.
