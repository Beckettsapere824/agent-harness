# progress.md — Session Continuity

Update at the end of every working session/dialog. Keep entries short and actionable.

---

## Current

- **Active feature:** none `in_progress`. MS02 remains `done` in `feature_list.json` (functional; isolation credit partial). F007 remains `todo`.
- **State:** Public Grok packaging is in the tree (README, `docs/GROK.md`, `examples/grok/`). `work/todo.py` still has add/list/done/rm. Ledger phases 1,2,3 present in order.
- **Next exact:** Run `bash eval/tasks/ms02_todo/verify.sh` and, if it exits 0, write the score under `eval/scores/` without calling E3 met. Otherwise leave MS02 as it is and start F007 only.
- **Blockers:** None. There is no public Orches repo to clone.

---

## Recent

### 2026-12-05 (Grok packaging)

- README and `docs/GROK.md` distinguish the GitHub-connector workflow from the optional `api.x.ai` smoke. E3 wording in `docs/EXIT_CRITERIA.md` matches `feature_list.json`.

### 2026-11-24 (S3)

- Implemented `rm ID`; ledger phase 3; full command set.

### 2026-11-24 (Orches + harness sync contract)

- Identity naming, standby, local-mirror, factory; AGENT.md sync discipline.

### 2026-11-24 (S2)

- `done ID` + ledger phase 2.
