# examples/grok

Optional smoke against the public xAI API. The harness does not import this directory, and `./init.sh` does not run it.

| File | Role |
| --- | --- |
| `smoke.py` | One Responses API call if `XAI_API_KEY` is set. If it is missing, print setup steps and exit 0. |
| `.env.example` | `XAI_API_KEY=` and nothing else. Copy to `.env` locally. |
| `sample_session.md` | A session reconstructed from this repo’s history (the 2026-11-25 sandbox notes). Not a transcript and not a benchmark. |

## No key

```bash
python3 examples/grok/smoke.py
```

Exit code 0. That is the result CI and a fresh clone should see. `.env` is gitignored.

## With a key

Create a key in the [xAI console](https://console.x.ai). Official setup: [quickstart](https://docs.x.ai/developers/quickstart).

```bash
cp examples/grok/.env.example examples/grok/.env
# put the key in examples/grok/.env — do not commit it
# optional: export GROK_MODEL to an id from the console or
# https://docs.x.ai/developers/models
python3 examples/grok/smoke.py
```

The script sends `POST https://api.x.ai/v1/responses` with `Authorization: Bearer $XAI_API_KEY`. xAI’s current docs prefer Responses over legacy `POST /v1/chat/completions` ([comparison](https://docs.x.ai/developers/model-capabilities/text/comparison)).

If `GROK_MODEL` is unset, the script calls `GET /v1/models` and selects a text Grok id from the list it gets back. It prints that id. Set `GROK_MODEL` when you want a specific one. This example does not hard-code a model name, because those names move.

A 200 from that call means the key and the endpoint answered. It is not a claim about production traffic, latency, or an official integration.
