# EXIT_CRITERIA.md — Measurable bars for this harness template

Updated: 2026-12-05 (E3 wording aligned with feature_list.json)

These bars define when the *harness itself* is considered sufficiently reliable for a given claim. They are independent of any product built on top of the harness.

## Thesis

A portable, repo-native harness is successful when a fresh agent (zero chat history) can resume correctly, leave measurable evidence, and cannot silently violate scope or content integrity.

## Exit bars

| ID | Bar | Status |
|----|-----|--------|
| **E1** | Structural suite ≥ 90 | Met (static ceiling 100 as of 2026-11-03) |
| **E2** | Continuity suite ≥ 90 | Met (static ceiling 100 as of 2026-11-03) |
| **E3** | MS02 fair multi-dialog (S1→S2→S3 across isolated dialogs) ≥ 75 with honest ledger | Partial — not met. Functional pack is done (see below). Strict isolation and a ≥75 score are not claimed. |
| **E4** | Push-gate + assert_no_stub present and enforced in AGENT.md | Met (Phase 1) |
| **E5** | HARNESS_LESSONS.md binding + at least one real failure class recorded | Met (Phase 1) |
| **E6** | progress.md always contains "Next exact"; session-handoff contains Timing + Resume checklist + Known failure modes when incomplete | Met (template + audit) |
| **E7** | RETRO_ROUND write required for substantive rounds; runs.md duration logged | Met (Phase 2) |

### Soft exit (template ready to copy)

**DECLARED when E1 ∧ E2 ∧ E4 ∧ E5 ∧ E6 ∧ E7 are green.**  
E3 remains the primary ongoing pressure test; soft-exit does not require E3 complete.

### E3 evidence (aligned 2026-12-05)

`feature_list.json` marks **MS02** `done`: `add` / `list` / `done` / `rm` are in `work/todo.py`, and `work/session_ledger.json` has phases 1–3 in order (committed 2026-11-24). The same evidence says S2 and S3 ran in a continued project thread, not in isolated new conversations. That is functional completion of the pack. It is not a recorded score ≥ 75, and it is not the fair multi-dialog bar. The earlier status line (“In progress (S1 done)”) was stale and is withdrawn.

### Hard exit residual

- E3 completed with ≥ 3 real dialog boundaries and score ≥ 75
- Optional external yardstick mapping exercised at least once (see docs/benchmarks.md)

## How agents use this file

- On startup, after AGENT.md and MEMORY.md, skim current status of open bars.
- Do not claim "harness complete" while E3 is still open unless the claim is explicitly limited to soft-exit.
- Evidence for bar changes goes into `eval/scores/`, `MEMORY.md`, or `docs/experiments/` if created.
