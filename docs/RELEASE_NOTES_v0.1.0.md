# v0.1.0 notes

Notes for the public tree at the Grok packaging pass (2026-12-05). This file does not create a git tag or a GitHub Release.

## What this snapshot is

A copy-in harness: a written contract, state files, a skills pack, push and stub gates, a failure ledger, exit bars, and in-repo eval. A fresh agent can resume from the files without the previous chat.

## In the tree

- Contract: `AGENT.md`
- State: `MEMORY.md`, `feature_list.json`, `progress.md`, `session-handoff.md`, `runs.md`
- Checks: `init.sh`, `audit-harness.sh`, `tools/assert_no_stub.sh`
- Skills: 15 `SKILL.md` files under `skills/`
- Docs: lessons, push gate, exit criteria, retro, sandbox control, `docs/GROK.md`
- Eval, kept in this repo and not part of the default copy: structural and continuity suites, MS01 counter, MS02 todo
- Optional API smoke: `examples/grok/` (no key required; clean exit)
- Local CI: `.github/workflows/local-checks.yml` runs init, audit, assert_no_stub, and the structural suite

The check scripts are marked executable in git so a fresh checkout can run `./init.sh` and pass the audit’s executable-bit check.

## Easy to over-read

- Soft-exit bars E1, E2, and E4–E7 are recorded as met in `docs/EXIT_CRITERIA.md`. Those are file and process checks. They are not a coding-benchmark score.
- E3, the fair multi-dialog bar, is not met. MS02 is functionally done; strict dialog isolation was not claimed. See `feature_list.json`.
- F007 (a version file the audit enforces) is still `todo`. These notes do not close it.
- The designed Grok path is Grok Bot plus the GitHub connector. The API example is optional and local. There is no official Grok integration in this repo.
- There is no public Orches repository. Identity rules live in `AGENT.md`.

## License

MIT. See `LICENSE`.
