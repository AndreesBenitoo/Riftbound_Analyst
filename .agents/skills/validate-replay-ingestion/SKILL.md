---
name: validate-replay-ingestion
description: "Validate approved RiftAtlas ingestion/decoder changes using synthetic fixtures, not real data or strategic judgments."
---

# validate-replay-ingestion

Follow AGENTS.md and the approved scope. No remote or private data access without explicit authorization.

1. Read DATA_DISCOVERY and spec 001; confirm permission boundaries and current task.
2. Inspect only approved code and synthetic fixtures. Cover valid v2, malformed JSON, unknown version, reference range/cycle/expansion, duplicate keys, missing fields, permission denial before read, hashes and idempotence, interruption and log privacy as applicable.
3. Run relevant existing tests locally without external services; use temp dirs. If tests do not exist, report gaps and add only if task authorizes edits.
4. Return requirement/criterion, exact test command, result, failure evidence, skipped cases and status. Real replay audit only by owner or explicitly authorized local context; do not print raw or hidden information. Never treat frame count as proof of legal play.
