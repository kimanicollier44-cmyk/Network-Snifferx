#!/usr/bin/env python3
"""Network-SnifferX Internet door — Gmail + YouTube sign-in connection.

Live-capable, sign-in-gated, NOT verified-live. This is the door
Darion ordered: connecting to the Internet via a Gmail / YouTube
Google sign-in.

How it works:
- The token comes from DARION'S OWN Google sign-in (OAuth), obtained
  outside this repo, and is read from the environment at call time
  only: GOOGLE_ACCESS_TOKEN. It is never stored in code, never
  written to disk, never logged.
- No token = door OFF and zero network calls. Every other part of
  Network-SnifferX keeps working offline exactly as before.
- With a token, the door makes ONE read-only sign-in check per
  provider: Gmail profile (who am I signed in as) and YouTube
  channels?mine=true (which channel is signed in). It sends nothing,
  uploads nothing, changes nothing.
- Sending Gmail mail or uploading to YouTube stays HOLD-gated
  (live_email_send / live_video_generation) even with the door ON.
"""
from __future__ import annotations

import json
import os
import urllib.request

PROVIDERS = {
    "gmail": {
        "name": "Gmail",
        "check_url": "https://gmail.googleapis.com/gmail/v1/users/me/profile",
        "scope_needed": "gmail.readonly (profile check)",
    },
    "youtube": {
        "name": "YouTube",
        "check_url": "https://www.googleapis.com/youtube/v3/channels"
                     "?part=id,snippet&mine=true",
        "scope_needed": "youtube.readonly (channel check)",
    }
}


def _token():
    return os.environ.get("GOOGLE_ACCESS_TOKEN")


def door_status() -> dict:
    token = _token()
    return {"door": "ON" if token else "OFF",
            "providers": sorted(PROVIDERS),
            "sign_in": "Google OAuth (Darion's own sign-in)",
            "token_source": "GOOGLE_ACCESS_TOKEN env, call time only",
            "token_stored": False,
            "verified_live": False,
            "note": "live-capable, sign-in-gated / NOT verified-live"}


def sign_in_check(provider: str) -> dict:
    """One read-only connectivity check — only when signed in."""
    if provider not in PROVIDERS:
        raise ValueError(f"unknown provider {provider!r}")
    token = _token()
    if not token:
        return {"provider": provider, "door": "OFF", "live_calls": 0,
                "connected": False,
                "reason": "no GOOGLE_ACCESS_TOKEN — sign in first"}
    url = PROVIDERS[provider]["check_url"]
    req = urllib.request.Request(url, method="GET")
    req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode())
    return {"provider": provider, "door": "ON", "live_calls": 1,
            "connected": True, "profile": data}
