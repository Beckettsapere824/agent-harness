# agent-harness

Repo-native harness so **Grok** — and any other coding agent that can read a git repository, including Claude and Codex — can resume work from files alone.

The harness lives in the repository. A new dialog does not need the previous chat. It reads the files, runs `./init.sh`, and continues the one feature those files name.

This is an open-source MIT project. It is a workflow you copy into a repo. It is not an official xAI product, and it does not ship a plugin inside Grok.

## The problem

Chat is not the system of record. When the dialog ends, the context goes with it. The next session has the repository and nothing else. If the contract, the evidence, and the next command are not in files, the agent cannot continue honestly.

## Grok, as it works today

The path this repo was written for is **Grok Bot on [grok.com](https://grok.com) with the GitHub connector**.

1. Connect the repository you want to work in.
2. Tell Grok to read `AGENT.md` and follow the startup workflow.
3. Let it push state back to the repo when it changes files. The next dialog reads those files.

Grok-specific notes: [`.grok/README.md`](.grok/README.md) and [`docs/GROK.md`](docs/GROK.md).

Sandbox limits measured on Grok’s dialog VM (about 1.2 GiB, leaf builds, one thread, `/tmp` wiped) are recorded in [`docs/SANDBOX_CONTROL.md`](docs/SANDBOX_CONTROL.md). That file is a record of a real session, not a promise about every future sandbox.

## Optional API path

Separate from the connector workflow, [`examples/grok/`](examples/grok/) is a short smoke script against the public xAI API at `https://api.x.ai/v1`. You supply `XAI_API_KEY`. With no key, the script prints how to opt in and exits 0. The harness never calls the API on its own, CI does not need a key, and a successful smoke run is not production traffic or an official integration.

Model ids change. The script does not pin one. Read [`docs/GROK.md`](docs/GROK.md) and the current list at [docs.x.ai/developers/models](https://docs.x.ai/developers/models) or [console.x.ai](https://console.x.ai).

## Agent-GUI

[Agent-GUI](https://github.com/Beckettsapere824/Agent-GUI) is the owner’s desktop shell for agent-driven coding (Tauri and React). Its `AGENT.md` copies this pattern and names **this repository as the read-only upstream**. Agent-GUI is a product built on the harness. This repo is the harness.

It is the only public adopter named here. Its own README describes CP0 done and CP1 in progress. See [`docs/ADOPTERS.md`](docs/ADOPTERS.md).

## Quick start — copy into a repo

Copy these files into the target repository root. Leave `eval/` and `work/` behind unless you want the measurement packs. Leave `examples/grok/` behind unless you want the optional API smoke.

- `AGENT.md`
- `MEMORY.md`
- `feature_list.json`
- `progress.md`
- `session-handoff.md`
- `runs.md`
- `init.sh`
- `audit-harness.sh`
- `tools/assert_no_stub.sh`
- `docs/HARNESS_LESSONS.md`
- `docs/HARNESS_PUSH_GATE.md`
- `docs/EXIT_CRITERIA.md`
- `docs/RETRO_ROUND.md`
- `skills/` (the whole directory)

When the agent is Grok, also copy:

- `.grok/README.md`
- `docs/GROK.md`
- `docs/SANDBOX_CONTROL.md`

Edit the mission, `init.sh`, and `feature_list.json` for that project, then:

```bash
chmod +x init.sh audit-harness.sh tools/assert_no_stub.sh
```

Commit. The next dialog starts from `AGENT.md`.

## Verify

```bash
./init.sh
./audit-harness.sh
./tools/assert_no_stub.sh
python3 -m eval.run_suite --suite structural --no-write
```

[`.github/workflows/local-checks.yml`](.github/workflows/local-checks.yml) runs those four commands. No API key is read.

`python3 -m eval.run_suite --suite all` adds the continuity suite. Pack checks:

```bash
bash eval/tasks/ms01_counter/verify.sh
bash eval/tasks/ms02_todo/verify.sh
```

Files under `eval/scores/` are historical structural and continuity records. They are not a leaderboard. The fair multi-dialog bar (E3) is still partial: MS02’s commands and ledger are in the tree, and strict dialog isolation was not claimed. See [`docs/EXIT_CRITERIA.md`](docs/EXIT_CRITERIA.md).

## What the files are

| Piece | Where |
| --- | --- |
| Contract | `AGENT.md` — startup, one feature at a time, evidence before done |
| State | `MEMORY.md`, `feature_list.json`, `progress.md`, `session-handoff.md`, `runs.md` |
| Skills | `skills/` — 15 process skills; the body loads only when that skill is selected |
| Gates | `docs/HARNESS_PUSH_GATE.md`, `tools/assert_no_stub.sh` |
| Lessons | `docs/HARNESS_LESSONS.md` |
| Bars | `docs/EXIT_CRITERIA.md` |
| Measurement (this repo) | `eval/`, `work/`, `TASKS.md` |

## Multi-agent identities

`AGENT.md` describes an optional identity layer, called Orches in the contract, for multi-dialog work: one shared harness per repo, unique identities elsewhere, local mirror, immediate push. No public companion repository is published under this account. The rules that apply inside a single repo are already in `AGENT.md`.

## Release notes

A v0.1.0 snapshot of this tree: [`docs/RELEASE_NOTES_v0.1.0.md`](docs/RELEASE_NOTES_v0.1.0.md). The file is notes only. It does not publish a GitHub Release.

## Lineage

The layout follows the same idea as a Codex-style directory page (`AGENTS.md`), Anthropic’s notes on long-running harnesses, and failure records from using these files on real repositories (ledger, push gate, exit criteria, skills). Those are influences, not affiliations.

## License

MIT — see [`LICENSE`](LICENSE).
