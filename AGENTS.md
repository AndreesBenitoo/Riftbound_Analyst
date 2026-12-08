# AGENTS.md — RiftboundAnalyst

## Mission and boundaries
- Build a local-first, post-game learning tool for Riftbound. Explain why, not just what to play. No real-time advice, automated play, rules simulator or unapproved meta statistics.
- Collect authorized multi-deck data; Kennen and Kennen–Ornn are provisional research pilots, not parser constraints. Do not equate wins with good decisions or frames with independent samples.
- Training and product storage are local. Codex may use a remote model even when running from VS Code: do not read/send private replay contents, hidden hands, personal identifiers, licensed assets or secrets into agent context without explicit permission for that remote use. Use invented fixtures by default. Local execution of approved code by the owner is distinct from agent access.

## Read before work
1. Read `docs/ROADMAP.md`, `docs/DEVELOPMENT_GUIDELINES.md`, and the active spec (`requirements.md`, `design.md`, `tasks.md`).
2. Load relevant sections of `docs/PRODUCT_REQUIREMENTS.md` and `docs/ARCHITECTURE.md`; for replay work use `docs/DATA_DISCOVERY.md`; for strategy use `docs/DOMAIN_KNOWLEDGE.md` and `docs/STRATEGIC_REVIEW_FRAMEWORK.md`; for ML use `docs/ML_STRATEGY.md`. `docs/PROJECT_VISION.md` defines scope.
3. Inspect current Git status and existing code; do not overwrite user changes. If documents conflict, report the exact conflict and propose a resolution; do not silently rewrite requirements.

## Spec-driven workflow
- Default to planning. A draft spec is not approval. Implement only a named task or explicitly approved group in a spec whose requirements/design are approved by the owner. Never mark your own approval.
- Before writing: summarize objective, FR/NFR IDs, inputs/outputs, touched files, acceptance tests, risks and what is out of scope. Use the `create-spec` skill when drafting.
- Small, testable changes; no unrelated refactor or new dependency without justification and approval. Explain choices in Spanish; use English identifiers and readable code. Use typing, clear errors and deterministic transformations; avoid overengineering.
- After implementation: run relevant tests with synthetic fixtures, report exact commands/results and skipped tests; do not claim passed tests you did not run. Update tasks only with evidence, record decisions and blockers, explain what the developer should learn. Use `review-change` before acceptance. No automatic commit/push, destructive operation, remote service, credential change or installation without owner approval.

## Data and ML invariants
- G0 permission by source, participant and purpose before any real-data processing; pending/denied/expired/revoked is not permission. Synthetic-only development may proceed. Do not bypass provider policies.
- Preserve originals and hash/provenance; reject unknown format and invalid references; distinguish exact export identity from game/series identity. Never silently fuse ambiguous games. No winner inference from score alone. Preserve rewinds and separate canonicalization later.
- Separate recorded complete state from actor observation and post-game outcome. Mask unknown hands/deck order, future events, logs, hidden IDs and other indirect leakage. No raw access for ex-ante features/coach. Unknown is not zero or false. No fabricated card rules or alternatives.
- ML: split by complete series and chronology before fitting transformations; no leakage from other exports or future labels. Compare baseline and challenger on same frozen test; calibrate, state uncertainty and abstain if unsupported. SHAP is associative, not causal. No RL or large models until gated and separately approved.
- Replays, data, artifacts, notebooks with private output and secrets must not be committed. Check tracked files too; .gitignore is not a security boundary.

## Collaboration
- Lead agent owns scope, integration and final report. Delegate read-only independent review if useful; no parallel writes to the same files. No subagent may broaden permissions. Findings require file/line evidence, severity and reproduction; main agent verifies them. If delegation unavailable, use a separate read-only session.
- Use `.agents/skills/` for repeatable workflows, not for authoritative product rules. Custom agents in `.codex/agents/` are optional; verify discovery in a fresh session.

## Definition of done
Acceptance test evidence, reproducibility, traceability, privacy, docs and owner's review. If a gate is pending, report partial completion; never label a prototype as a validated product.
