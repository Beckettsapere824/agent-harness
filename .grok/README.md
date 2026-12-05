# .grok — notes for a Grok dialog

This directory is the marker a Grok session should notice first. The harness itself is the root files (`AGENT.md`, `MEMORY.md`, `feature_list.json`, `progress.md`, `session-handoff.md`, `runs.md`, `init.sh`). They exist so Grok on [grok.com](https://grok.com), with the GitHub connector, can continue work after the original chat is gone.

Full write-up: [`docs/GROK.md`](../docs/GROK.md). Sandbox measurements: [`docs/SANDBOX_CONTROL.md`](../docs/SANDBOX_CONTROL.md).

## Run with Grok Bot and the GitHub connector

1. Attach the GitHub connector to this repository (or to the repo you copied the harness into).
2. In the dialog, require a read of `AGENT.md` before edits. The mandatory order is in that file: contract, memory, lessons, exit criteria, feature list, progress, handoff, then `./init.sh`.
3. One feature at a time. Record evidence in `feature_list.json` or `progress.md` before calling it done.
4. Push the files you changed. The next dialog has no access to this chat.
5. Before a compile or any other heavy job, read `docs/SANDBOX_CONTROL.md`. The Grok sandbox those notes were measured on had about 1.2 GiB of RAM. Leaf targets and a single thread stayed up; a full aggregator root did not. `/tmp` did not survive a recycle. If the check cannot be finished here, write that down and stop.

`skills/` is a pack of 15 process skills. Keep the index in context. Open a `SKILL.md` only when that skill is the one you are following.

## Optional API

A key and `https://api.x.ai/v1` are a separate, optional check. They are not required to use the harness, and this dialog does not need them.

- Env var: `XAI_API_KEY` (see the [xAI quickstart](https://docs.x.ai/developers/quickstart))
- Smoke: `python3 examples/grok/smoke.py` — with no key, it prints instructions and exits 0
- Model id: do not copy one out of an old doc. Check [the models page](https://docs.x.ai/developers/models) or [the console](https://console.x.ai), or set `GROK_MODEL`

That smoke is not an official Grok integration. The connector workflow above is the one this directory is for.

## Files the dialog should already know

| File | Purpose |
| --- | --- |
| `../AGENT.md` | Operating contract, startup, invariants |
| `../MEMORY.md` | Status, pitfalls, log |
| `../feature_list.json` | Scope and evidence |
| `../progress.md` | Live continuity, including **Next exact** |
| `../session-handoff.md` | Resume checklist for the next dialog |
| `../init.sh` | Startup check |
| `../docs/SANDBOX_CONTROL.md` | Low-RAM Grok sandbox rules |
| `../docs/GROK.md` | Connector path vs optional API |
| `../docs/HARNESS_LESSONS.md` | Binding failure ledger |
| `../docs/HARNESS_PUSH_GATE.md` | No stub content on push |
