# RETRO_ROUND.md — Round Retrospectives

Newest at the top. Substantive rounds require an entry here in addition to state-file updates.

---

## 2026-12-05 — Public Grok packaging

**What was attempted**  
Make the GitHub face readable, in about a minute, as an OSS harness for building with Grok, without rewriting `AGENT.md`’s operating contract.

**What landed**  
README; `docs/GROK.md`; a thicker `.grok/README.md`; `examples/grok` smoke that exits 0 with no key; adopters note naming Agent-GUI only; v0.1.0 notes; local-checks workflow (init, audit, assert_no_stub, structural eval). E3 in `docs/EXIT_CRITERIA.md` now matches `feature_list.json`. The Orches companion link was removed because no public repository by that name exists under this account. Check scripts are executable in git so the audit’s `+x` check can pass on a fresh checkout.

**What did not**  
No official Grok integration, no claim of API traffic, no new eval campaign, no F007, no public Orches repo. E3’s strict isolation bar stays open.

**Lessons**  
The public README had drifted from `feature_list.json` (E3 still said “S1 done”) and pointed at a companion repo that is not on GitHub. Packaging has to quote the files, including the partial credit.

**Next**  
`bash eval/tasks/ms02_todo/verify.sh` score file if wanted, without calling E3 met; or F007.

---

## 2026-11-24 — Orches + Skills layer

**What was attempted**  
Initialize Orches as multi-agent orchestration home; add a quality-first skills layer (≤20) to agent-harness; strengthen anti-drift.

**What landed**  
- Orches: AGENT.md, registry.md, schemas/identity.md, agents/example-orchestrator-001.md. Unique-identity-per-dialog rule documented and enforced by contract.
- agent-harness: skills/ with 15 SKILL.md + README; AGENT.md skills section + mandatory anti-drift assertion; README copy surface updated; MEMORY/progress/feature_list/session-handoff/runs/HARNESS_LESSONS updated; F011 marked done.

**What did not**  
MS02 S2/S3 still open (intentionally left for a fresh dialog to preserve fair multi-dialog measurement). No real work identity beyond the example was created (waiting for a concrete task).

**Lessons**  
Progressive disclosure is the right default for skills. Anti-drift assertion closes a real gap. Unique identities scale better than shared ones for management order.

**Next**  
Fresh dialog: MS02 S2 or first real Orches work identity.

---

## Earlier retros

(See git history for Phase 1/2 and prior entries if present.)
