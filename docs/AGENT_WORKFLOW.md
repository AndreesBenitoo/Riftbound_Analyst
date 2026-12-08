# Agent workflow — phase 0.7

Lead: normal Codex chat, no custom coordinator needed. Owner is product owner and reviewer of scope. Start one task at a time; use a second read-only agent after the lead implementation. `data-reviewer` checks ingestion, data contracts, privacy and traceability. `ml-reviewer` is installed as a candidate for later, not used in 001. Agent instructions are behavioral, not a sandbox guarantee. Do not make private data available to agents. Use only synthetic fixtures or approved sanitized data.

Delegation brief: spec/task IDs; allowed files; evidence; explicit non-goals; no edits/network; return findings with severity, line and test. Lead checks actual code/test evidence, resolves disagreements, asks owner before scope changes. If no subagent support in the installed IDE, open a separate read-only Codex chat and paste the brief. No multiagent runtime dependencies or paid orchestration framework.

Example after T03: "Pide a data-reviewer revisar solo el diff y los tests sintéticos de 001/T03. No leas replays ni datos privados. Busca errores de referencias, ciclos, expansión y mensajes que filtren contenido. No modifiques archivos. Devuelve hallazgos con archivo/línea y prueba de reproducción. Contrasta los hallazgos antes de sugerir cambios."

Use skills explicitly via `$create-spec`, `$validate-replay-ingestion`, `$review-change`, `$close-task` if available in installed client; otherwise instruct Codex to read the corresponding SKILL.md. Verify in a fresh session. Agent configuration does not force a particular model or enable network; no custom config.toml needed initially. Official docs: https://developers.openai.com/codex/subagents and https://developers.openai.com/codex/skills .
