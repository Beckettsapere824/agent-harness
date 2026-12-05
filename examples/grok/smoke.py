#!/usr/bin/env python3
"""Optional xAI API smoke for this harness.

Exit 0 when XAI_API_KEY is missing (prints how to opt in).
Exit 0 when one Responses API call returns HTTP 200.
Exit 1 when a key was set and the call failed.

Does not pin a model id. Set GROK_MODEL, or the script selects one from
GET /v1/models. Docs: https://docs.x.ai/developers/quickstart
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE = "https://api.x.ai/v1"
HERE = Path(__file__).resolve().parent
TIMEOUT_S = 120

DOCS = """\
examples/grok smoke: XAI_API_KEY is not set.

This harness does not require an xAI API key. The designed path is Grok Bot
with the GitHub connector. See docs/GROK.md and .grok/README.md.

To run this optional check yourself:
  1. Create a key in the xAI console: https://console.x.ai
  2. Copy examples/grok/.env.example to examples/grok/.env
  3. Set XAI_API_KEY in that file or in the environment. Do not commit it.
  4. Optionally set GROK_MODEL to a current model id from the console
     or from https://docs.x.ai/developers/models
     (this script does not hard-code a model name).
  5. python3 examples/grok/smoke.py

The call, when a key is present, is POST https://api.x.ai/v1/responses
with Authorization: Bearer $XAI_API_KEY.
Official references:
  https://docs.x.ai/developers/quickstart
  https://docs.x.ai/developers/model-capabilities/text/comparison
  https://docs.x.ai/developers/rest-api-reference/inference/chat-completions
"""


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):  # noqa: ARG002
        return None


def _load_local_env(path: Path) -> None:
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and key not in os.environ:
            os.environ[key] = value


def _redact(text: str, secret: str) -> str:
    if secret:
        text = text.replace(secret, "[redacted]")
    return text


def _request(method: str, url: str, key: str, payload: dict | None = None) -> tuple[int, str]:
    data = None
    headers = {
        "Authorization": f"Bearer {key}",
        "Accept": "application/json",
        "User-Agent": "agent-harness-smoke",
    }
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(req, timeout=TIMEOUT_S) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, body
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        return exc.code, body
    except urllib.error.URLError as exc:
        reason = _redact(str(exc.reason), key)
        raise SystemExit(f"{method} {url} failed: {reason}") from exc


def _model_ids(payload: object) -> list[str]:
    if isinstance(payload, dict):
        data = payload.get("data") or payload.get("models") or []
    elif isinstance(payload, list):
        data = payload
    else:
        return []
    ids: list[str] = []
    for item in data:
        if isinstance(item, str) and item:
            ids.append(item)
        elif isinstance(item, dict) and item.get("id"):
            ids.append(str(item["id"]))
    return ids


def _is_text_grok(model_id: str) -> bool:
    mid = model_id.lower()
    if "grok" not in mid:
        return False
    skip = ("imagine", "image", "video", "voice", "tts", "audio", "embed")
    return not any(part in mid for part in skip)


def _choose_model(ids: list[str]) -> str | None:
    text = [mid for mid in ids if _is_text_grok(mid)]
    latest = [mid for mid in text if mid.lower().endswith("-latest")]
    if latest:
        return latest[0]
    return text[0] if text else None


def _resolve_model(key: str) -> str:
    chosen = os.environ.get("GROK_MODEL", "").strip()
    if chosen:
        print(f"model: {chosen} (from GROK_MODEL)")
        return chosen
    status, body = _request("GET", f"{BASE}/models", key)
    # xAI answers a bad key with HTTP 400 and "Incorrect API key", not only 401.
    if status in (401, 403) or "api key" in body.lower():
        raise SystemExit(
            f"GET /v1/models rejected XAI_API_KEY (HTTP {status}). "
            "The key was not printed."
        )
    if status != 200:
        snippet = _redact(body, key)[:500]
        raise SystemExit(
            "GROK_MODEL is unset and GET /v1/models failed "
            f"(HTTP {status}). Set GROK_MODEL to an id from "
            "https://console.x.ai or https://docs.x.ai/developers/models\n"
            f"{snippet}"
        )
    try:
        ids = _model_ids(json.loads(body))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"GET /v1/models returned non-JSON: {exc}") from exc
    model = _choose_model(ids)
    if not model:
        preview = ", ".join(ids[:20]) or "(empty list)"
        raise SystemExit(
            "GROK_MODEL is unset and GET /v1/models returned no text Grok id. "
            "Set GROK_MODEL from https://console.x.ai or "
            "https://docs.x.ai/developers/models\n"
            f"ids: {preview}"
        )
    print(f"model: {model} (from GET /v1/models; set GROK_MODEL to override)")
    return model


def _output_text(payload: object) -> str:
    if not isinstance(payload, dict):
        return ""
    direct = payload.get("output_text")
    if isinstance(direct, str) and direct.strip():
        return direct.strip()
    chunks: list[str] = []
    for item in payload.get("output") or []:
        if not isinstance(item, dict):
            continue
        content = item.get("content")
        if isinstance(content, str) and content.strip():
            chunks.append(content.strip())
        elif isinstance(content, list):
            for part in content:
                if isinstance(part, dict) and part.get("text"):
                    chunks.append(str(part["text"]))
                elif isinstance(part, str):
                    chunks.append(part)
    return "\n".join(chunks).strip()


def main() -> int:
    _load_local_env(HERE / ".env")
    key = os.environ.get("XAI_API_KEY", "").strip()
    if not key:
        print(DOCS)
        return 0

    try:
        model = _resolve_model(key)
        status, body = _request(
            "POST",
            f"{BASE}/responses",
            key,
            {
                "model": model,
                "input": "Reply with exactly the word pong.",
                "max_output_tokens": 256,
                "store": False,
            },
        )
    except SystemExit as exc:
        print(str(exc), file=sys.stderr)
        return 1
    redacted = _redact(body, key)
    if status != 200:
        print(
            f"POST /v1/responses failed (HTTP {status}).\n{redacted[:800]}",
            file=sys.stderr,
        )
        return 1

    text = ""
    try:
        text = _output_text(json.loads(body))
    except json.JSONDecodeError:
        text = ""
    print("smoke ok")
    print("endpoint: POST https://api.x.ai/v1/responses")
    if text:
        print("text:", text[:240].replace("\n", " "))
    else:
        print("HTTP 200; no output text field parsed. Body snippet:")
        print(redacted[:500])
    return 0


if __name__ == "__main__":
    sys.exit(main())
