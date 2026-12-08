# RiftboundAnalyst — Roadmap

v0.1 | 2026-12-07 | Planning, not implementation status

## 1. Phase 0 handoff
| Block | Deliverable | Status |
|---|---|---|
| 0.1 | PROJECT_VISION.md | documented |
| 0.2 | DOMAIN_KNOWLEDGE.md | documented; empirical concepts pending |
| 0.3 | DATA_DISCOVERY.md | documented; catalogue, permissions, quality pending |
| 0.4 | STRATEGIC_REVIEW_FRAMEWORK.md | documented; SR-001 provisional; nine further reviews pending |
| 0.5 | ML_STRATEGY.md | documented; no training |
| 0.6 | PRODUCT_REQUIREMENTS.md / ARCHITECTURE.md | documented; candidate design |
| 0.7 | guidelines, AGENTS, roadmap, skills, roles, first spec | 001 approved for synthetic T01; other implementation approvals and gates pending |

## 2. Delivery order
| Phase | Spec / work | Depends on | Exit evidence |
|---|---|---|---|
| 1 | 001-replay-ingestion (bootstrap, permissions, decoder, hash, registry) | owner approval; synthetic only until G0 | synthetic suite, idempotent imports, rejected cases |
| 2 | 002-game-normalization | 001 | game and series canonical identity, dedup perspectives, outcomes, rewind, states; G1 after visual checks |
| 2 | 003-card-catalog | 001 + G0 for real catalog | versioned mapping, 86 initial codes as reference not forced target, unknowns and rules; G2 |
| 2 | 004-player-observations | 002; catalogue when relevant | no-interference tests for hidden and future information; G3 |
| 2 | 005-strategic-review | 002/004 and G2 when needed | CLI/visor manual review, structured SQP, SR-001 plus further cases |
| 2 | 006-mvp-validation | 001–005 | FR P0/AT end-to-end, gates G0–G3; V0.1 |
| 3 | 007-descriptive-features | MVP data contracts | quality and eligibility, descriptive stats, frozen features |
| 4 | 008-state-value-experiment / EXP-001 | 007, G0–G4 | baselines, logistic, calibration, challenger if justified |
| 4–5 | EXP-002/003 | relevant data + permissions | similar-state retrieval and rival inference validation |
| 5 | EXP-004/005 | enough independent data | contextual card association and clusters with limitations; V0.2/V0.3 as appropriate |
| 6 | EXP-006/007 | G5, validated alternatives | ranking/diagnosis with uncertainty, not global optimality |
| 7 | coach spec | allowed evidence, provider approval | evidence-linked explanations, abstention, tests; V1.0 |
| 8 | EXP-008 | new approval, data and evidence | research only; advanced RL/meta conditional on policy |

Ordering within phase 2: catalog and normalization can proceed independently once interfaces exist. No actual later specs created yet. No calendar or promised duration. If a gate fails, use a synthetic or partial prototype and log the blocker. ML is not required for MVP.

## 3. Gate register (all pending)
| Gate | Owner evidence | Blocking |
|---|---|---|
| G0 | source terms/permissions per participant and purpose, remote use separately | real processing, training, distribution according to purpose |
| G1 | parser/series/rewind/results plus visual checks (initial ~20 games exploratory) | trusted reconstruction |
| G2 | authorized catalog, mapping and rules check | enriched/tactical claims |
| G3 | actor/time observation with non-interference tests | ex ante analysis and features |
| G4 | independent series, class support, temporal split, metrics and uncertainty | generalizable prediction |
| G5 | ~10 initial reviews, legality, reviewer disagreements, stable annotations | supervised strategic decisions |

## 4. Parallel user work
Keep `replays/own/` and `replays/contributed/` private; request permission for specified use before sharing/processing. Store original names and files unchanged; do not upload private corpus to Git or Codex. Record permitted source, date, game/perspective linkage privately. Collect all matchups and outcomes, prioritize Kennen/Ornn pilot and varied players; dedup series later. No need to hit arbitrary counts to start synthetic coding. Kennen and Kennen–Ornn are approved for initial study. Decklist and format version, catalogue rights, matchup validation and reviewers remain pending. Targets 20 games / 10 reviews are exploratory, not statistical guarantees. See DATA_DISCOVERY and STRATEGIC_REVIEW_FRAMEWORK.

## 5. Next action
T01 was validated locally under the synthetic approval dated 2026-12-07. The owner reviews the evidence in the 001 task list before approving subsequent tasks. G0–G5 remain pending.
