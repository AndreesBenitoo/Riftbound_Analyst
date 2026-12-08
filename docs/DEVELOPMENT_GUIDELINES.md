# RiftboundAnalyst — Development Guidelines

Version 0.1 | 2026-12-07 | Phase 0.7 | Proposed; owner approval pending

## 1. Objective
Develop an understandable, testable, local-first application with Spec-Driven Development (SDD). The developer learns data engineering, ML and agent workflows as well as Riftbound. The seven preceding documents remain the domain/product/architecture basis. SDD here is a project convention, not a requirement to use Kiro or a proprietary framework.

## 2. Authority and scope
`PROJECT_VISION.md` establishes purpose; `PRODUCT_REQUIREMENTS.md` IDs establish observable obligations; `ARCHITECTURE.md` contains candidate design/ADRs; domain, discovery, review and ML docs contain evidence, hypotheses and gates. `ROADMAP.md` sequences work; each approved spec defines the current slice. `AGENTS.md` is operational guidance. If a discrepancy is discovered, stop affected work, list options, obtain approval and revise linked documents together. No agent can self-approve a spec. Owner can approve a limited slice with synthetic data even while gates remain open.

## 3. Workflow
| Stage | Artifact | Exit criterion |
|---|---|---|
| Discover | source/issue notes | problem, known facts, assumptions, unknowns, privacy scope |
| Requirements | requirements.md | IDs, scope, Given/When/Then tests and non-goals agreed |
| Design | design.md | contracts/grain, alternatives, failure modes, tests, migration and decisions reviewed |
| Tasks | tasks.md | small dependency-ordered tasks with evidence and files |
| Approval | spec status and owner/date | explicit approval of scope, no real-data permission inferred |
| Implement | diff, tests | only approved task, repeatable checks |
| Review | findings and fixes | independent review for risky changes; verified findings resolved or accepted by owner |
| Learn/close | notes, task status, roadmap | acceptance evidence, remaining risks, explanation and owner acceptance |

Status vocabulary: `draft`, `approved`, `in_progress`, `blocked`, `implemented`, `validated`, `accepted`, `superseded`. Implemented is not validated. Track status per task plus spec; no fabricated dates or checks. Record material changes as `docs/decisions/ADR-xxx-*.md` with context, alternatives, decision, consequences, status, date and superseded IDs. Architecture ADR-001–010 are already reserved candidates; start new IDs after checking existing ones.

### Requirements conventions
Use stable IDs from product docs and local acceptance IDs. Given/When/Then expresses observable behavior; distinguish required vs deferred. Specify data purpose and negative paths. A spec should be narrow enough to review; split when concerns diverge. Changes to accepted behavior require updated spec and tests before implementation.

### Design and tasks conventions
Explain why the approach fits the data and what it cannot do. Define contracts, key/grain, types, null semantics, lineage, failure mode, dependency boundaries. A task states prerequisites, expected files, tests, and completion evidence. Use a single writer per module/branch; tasks that share data contracts must be serialized until interfaces are approved. Do not create the entire future package tree prematurely.

## 4. Development environment (candidate)
The owner approved Python 3.12, uv, Pytest and Ruff for T01 on 2026-12-07. Version `pyproject.toml` and `uv.lock`. Keep test and lint tools in the development dependency group. Introduce runtime dependencies incrementally when an approved task needs them. Use pathlib, type hints, explicit dataclasses or Pydantic boundary models, pure transformation functions, clear errors. CLI via standard argparse initially; do not add Streamlit/FastAPI until justified. Notebooks for exploration and reproducible explanations; reusable logic belongs in `src/`, no private outputs committed. The lockfile records resolved dependency versions. External installation requires owner authorization.

Git: small feature branches e.g. `spec/001-replay-ingestion`; review diff, run checks, owner decides commit/push. No forced resets/clean or modification of tracked user files without permission. Prefer private repository. Do not commit raw replays, derived datasets, model artifacts, licensed PDF/assets, logs, credentials or identity mapping. A private Git repo is still remote storage. Check `git status --short`, `git diff`, `git ls-files` before staging; ignore rules do not untrack files.

## 5. Data safety and testing
- G0–G5 as defined in ML_STRATEGY and architecture; do not invent a second gate system. G0 blocks actual data use by purpose, not synthetic development. Owner must confirm source terms and participant authority, including remote processing separately. A remote-model coding agent running locally is not a local inference system. Keep private files out of its accessible context where possible; use a separate synthetic-only workspace or mount only approved sanitized artifacts. Instructions are not a technical security boundary.
- Use fixtures invented from observed schema, never copied replay contents. Tests: normal and malformed JSON, unknown version, references/cycles, bounds, permission deny, exact duplicates, batch isolation, interruption, recovery and no log leakage. Later: dual perspectives and future perturbation, rewind, outcomes, catalogue missing/ambiguous, review consistency and grouped/temporal ML splits. Compare real samples only locally with authorization; owner can run approved commands and share redacted aggregate output.
- Tests never call external APIs by default. Real integrations separate and opt-in. Test temp directories; no modification to original sources. Use deterministic IDs/hashes and fixed random seeds when needed; timestamps operational only. Avoid loading entire expanded corpus in memory. Report command, actual count, failures and skipped tests, not only 'looks good'.

## 6. Agents and skills
Lead = Codex session with owner; `data-reviewer` reviews parsing, contracts, permissions and privacy; `ml-reviewer` reviews future leakage, evaluation, statistical claims; both read-only by instruction. They do not gain additional authority or permission. Use one reviewer initially when a review warrants the cost. No agent swarm. Work allocation: parallel read-only discovery/reviews; serialize integration and contract changes. The lead supplies spec, task, permitted inputs, non-goals, expected result and evidence. Reviewers return severity (blocker/high/medium/low), file/line, failure example and test. Lead verifies, fixes only approved scope, records unresolved conflicts. A second model does not replace tests or human acceptance.

Initial skills: `create-spec`, `validate-replay-ingestion`, `review-change`, `close-task`. Each is instruction-only, in `.agents/skills/<name>/SKILL.md`, and has a narrowly defined trigger and output. Add future domain/ML skills after two or more repeated workflows reveal a stable procedure. No extra agents SDK or runtime orchestration. Agent files are optional and should inherit the user's configured model rather than hardcoding one. If IDE cannot spawn/discover custom agents, use separate review chat with same instructions; no remote code execution setup assumed. Open a fresh Codex session after changing root instructions; check skill/agent discovery with a read-only prompt.

Official Codex references (checked 2026-12-07): https://developers.openai.com/codex/guides/agents-md ; https://developers.openai.com/codex/skills ; https://developers.openai.com/codex/subagents . No claim of live IDE validation.

## 7. Definition of done and learning
For each task report: requirement IDs, changed files, behavior before/after, actual test commands and results, limitations, decisions, next unblocked task. Explain in Spanish: why chosen, key data structures/algorithm, alternatives, how to debug, one small verification the owner can do. For ML additionally report dataset version, split units, label eligibility, baseline, loss/metrics and uncertainty. Keep logs free of sensitive data. Update roadmap only with evidence. An owner-approved partial result is labeled partial; no claims of predictive validity without G4, decision supervision without G5.
