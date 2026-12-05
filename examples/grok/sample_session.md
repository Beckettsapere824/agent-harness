# Sample session — recording the Grok sandbox limit

Reconstructed from this repository on 2026-12-05. This is not a chat transcript, not an API log, and not a benchmark. No latency, cost, or acceptance figure is added here. Measurements that appear in `docs/SANDBOX_CONTROL.md` stay in that file; they were copied from the P-NP notes it cites, and this page does not re-measure them.

## What the history shows

On 2026-11-25 the harness recorded lessons from Lean work in [Beckettsapere824/P-NP](https://github.com/Beckettsapere824/P-NP) that had been running inside the Grok dialog sandbox.

Commits in this repo:

- `fc170a5` — add `docs/SANDBOX_CONTROL.md` from those notes
- `ffd4b77` — point `AGENT.md` at that file

`docs/HARNESS_LESSONS.md` (section “2026-11-25 — Extreme utilization of Grok 1.2GiB sandbox”) states the failure class in the ledger: a full aggregator build killed the VM. The mitigation written down for the next dialog is leaf modules, `LEAN_NUM_THREADS=1`, and an honest handoff when the sandbox cannot match a check that needs a larger machine.

`docs/SANDBOX_CONTROL.md` names its source: P-NP `notes/SANDBOX_BUILD_MILESTONE.md` and `OPERATING_NOTES.md` (2026-11-24/25). The same file records the practical rules: about 1.2 GiB, one thread, leaf builds, `/tmp` wiped on recycle, durable output kept in the project tree.

## What the agent did with the harness

The system of record was the repository, through the GitHub connector:

1. The limit was written into `docs/SANDBOX_CONTROL.md` and the failure ledger so the next dialog would not rediscover it by being killed.
2. `AGENT.md` gained a pointer to that file.
3. No `XAI_API_KEY` was involved. This is the connector workflow in `docs/GROK.md`, not the optional API smoke.

## What a later dialog is supposed to do

Read `AGENT.md`, then `docs/SANDBOX_CONTROL.md`, before a heavy build. If the sandbox cannot finish the check, say so in the handoff and stop. Do not report the check as passed.

## A related fact from the same month

MS02 (`work/todo.py`, `work/session_ledger.json`) is the multi-session pack in this repo: ledger phase 1 is add/list, phase 2 is `done`, phase 3 is `rm`. `feature_list.json` marks that pack done and records that S2 and S3 ran in a continued project thread, not in isolated new Grok conversations. That note is about continuity honesty. It is not a score, and `docs/EXIT_CRITERIA.md` does not treat the fair multi-dialog bar as met.
