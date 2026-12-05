# GROK.md — Running this harness with Grok

Two different things share the name Grok. This file keeps them apart.

The harness was written so a Grok dialog can resume from the repository. That path uses the GitHub connector. An optional smoke script can call the public xAI API if you bring a key. The script is not wired into `init.sh`, the audit, or CI. Nothing here is an official Grok integration, and this repository does not claim live production API traffic.

Longer sandbox rules: [`SANDBOX_CONTROL.md`](SANDBOX_CONTROL.md). Short pointer for the dialog: [`../.grok/README.md`](../.grok/README.md). Contract: [`../AGENT.md`](../AGENT.md).

## Path A — Grok Bot and the GitHub connector

This is the workflow the files assume.

1. Open Grok at [grok.com](https://grok.com) and attach the GitHub connector to the repository you are working in (this one, or a repo you copied the harness into).
2. Start a dialog. The first instruction is to read `AGENT.md` and follow its startup workflow. Do not paste the tree into the chat. The repo is the copy the next dialog will see.
3. The agent runs `./init.sh`, reads `feature_list.json`, and works on exactly one feature. State goes into `progress.md`, `MEMORY.md`, `session-handoff.md`, and `runs.md`.
4. Sync is local first, then push through the connector. `AGENT.md` says not to batch that until the end of the dialog.
5. End the dialog only after `progress.md` contains **Next exact**. A new dialog, with no access to this chat, must be able to continue from the files.

Skills stay unloaded until one is selected. `skills/README.md` is the index. The full `SKILL.md` body is for the skill in use.

If a human asks for a compliance review of the dialog, the checklist is `docs/COMPLIANCE_REVIEW.md`. Misses belong to that dialog. They are not, by themselves, a reason to edit the harness.

## Sandbox limits

`docs/SANDBOX_CONTROL.md` records what a Grok dialog sandbox actually did, sourced from `Beckettsapere824/P-NP` notes on 2026-11-24/25 and written into this repo on 2026-11-25 (`fc170a5`, `ffd4b77`).

Read that file before a heavy build. The short form, so you do not rediscover it by killing the session:

- Usable RAM on that VM was about 1.2 GiB.
- One heavy job at a time. For Lean, `LEAN_NUM_THREADS=1`.
- Build a leaf module. Building or importing a full aggregator root recycled the host.
- `/tmp` was wiped when the VM recycled. Durable output belongs in the project tree or an artifacts directory that survives.
- If the sandbox cannot finish a check that a larger machine or CI can, say so and hand off. Do not report the check as passed.

A sample write-up of that session, reconstructed from git history and those docs, is [`../examples/grok/sample_session.md`](../examples/grok/sample_session.md).

## Path B — optional API smoke

xAI publishes an OpenAI-compatible HTTP API.

| Item | Value |
| --- | --- |
| Base URL | `https://api.x.ai/v1` |
| Auth | `Authorization: Bearer $XAI_API_KEY` |
| Key | Create one in the [xAI console](https://console.x.ai). The quickstart uses the name `XAI_API_KEY`. |
| Call this repo makes | None, unless you run `examples/grok/smoke.py` yourself |
| Preferred generation route in current xAI docs | `POST /v1/responses` |
| Older route, still documented | `POST /v1/chat/completions` (legacy; xAI’s migration note prefers Responses) |

The smoke script uses the Responses route and the Python standard library. It does not install an SDK.

Model ids and aliases are published by xAI and they move. This file does not name a “current” model. Before you send a request, check:

- [console.x.ai](https://console.x.ai) for the models on your account
- [Models](https://docs.x.ai/developers/models) for the published list and aliases

Set `GROK_MODEL` to the id you intend to call. If you omit it, `smoke.py` asks `GET /v1/models` and picks a text Grok id from that response (it skips ids that look like image, video, or voice). The script prints the id it used. Override it when the choice is wrong.

### Run the smoke

```bash
cp examples/grok/.env.example examples/grok/.env
# edit examples/grok/.env so XAI_API_KEY has your key — do not commit that file
python3 examples/grok/smoke.py
```

Or export the variables in the shell. With `XAI_API_KEY` unset or empty, the script prints these steps and exits 0.

Official references, which override this page if they disagree:

- [Quickstart](https://docs.x.ai/developers/quickstart) — account, `XAI_API_KEY`, `base_url` `https://api.x.ai/v1`
- [Migrating to the Responses API](https://docs.x.ai/developers/model-capabilities/text/comparison) — `input` vs `messages`, `POST /v1/responses`
- [Chat Completions reference](https://docs.x.ai/developers/rest-api-reference/inference/chat-completions) — legacy `POST /v1/chat/completions`
- [Models](https://docs.x.ai/developers/models) — ids and aliases as xAI lists them now

## What this page does not say

- It does not say xAI hosts, endorses, or supports this harness.
- It does not say the GitHub connector and the API are the same product surface. The connector path needs no API key. The smoke path needs one and talks only to `api.x.ai`.
- It does not report latency, cost, or an acceptance rate. No such measurement is in this repo.
