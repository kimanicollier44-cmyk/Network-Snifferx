#!/usr/bin/env python3
"""Network-SnifferX Gemini live door — live-capable, key-gated, NOT verified-live.

Pattern (OmniData-X proven door): the key is read from the environment at
call time only, never stored in code or in the repo. No key = door OFF and
zero network calls. When on, it calls Gemini generateContent with
gemini-2.5-flash and can only tighten a council verdict.
"""
from __future__ import annotations

import json
import os
import urllib.request

MODEL = "gemini-2.5-flash"
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"


def door_status():
    key = os.environ.get("GEMINI_API_KEY")
    return {"door": "ON" if key else "OFF", "model": MODEL,
            "verified_live": False,
            "note": "live-capable, key-gated / NOT verified-live"}


def ask(prompt):
    """One live call — only when the key exists at call time."""
    key = os.environ.get("GEMINI_API_KEY")
    if not key:
        return {"door": "OFF", "live_calls": 0, "text": None}
    url = ENDPOINT.format(model=MODEL)
    body = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode()
    req = urllib.request.Request(url, data=body, method="POST")
    req.add_header("Content-Type", "application/json")
    req.add_header("x-goog-api-key", key)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    text = data["candidates"][0]["content"]["parts"][0]["text"]
    return {"door": "ON", "live_calls": 1, "text": text}
