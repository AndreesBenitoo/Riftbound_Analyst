---
name: review-change
description: "Review a completed approved task or diff for correctness, privacy, regressions and missing tests; not an implementation workflow."
---

# review-change

Follow AGENTS.md and the approved scope. No remote or private data access without explicit authorization.

1. Read active spec, AGENTS.md and permitted diff; check actual changes against scope.
2. Delegate read-only to data-reviewer or later ml-reviewer only if useful and available; do not share restricted data. If unavailable perform explicit independent review in a separate session.
3. Inspect negative paths and tests: permissions, leakage, data contracts, idempotence, missingness, scope and reproducibility. For ML inspect grouped/time splits and metric validity.
4. Report concrete findings ordered by severity with path/line, criterion, reproduction and test suggestion. Clearly distinguish hypothesis from verified failure.
5. Lead verifies findings; no edits during review or self-approval. Owner accepts unresolved risks or approves fixes.
