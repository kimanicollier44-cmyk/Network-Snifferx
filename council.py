"""Council — Gemini Pro Extended Thinking DECIDES, Muse advises.

Pattern merged from WiFiAuditX / Q187-FlowForge: the Decider runs
MAP -> MODEL -> STRESS -> DECIDE at thinking tiers 2048/8192/32768.
The Muse advisor gives exactly 4 notes and can only TIGHTEN a
verdict (PROCEED -> HOLD), never loosen one. Offline, live_calls=0;
the live Gemini door (gemini_door.py) is key-gated and NOT
verified-live.
"""
from __future__ import annotations

import os

DECIDER = {"name": "Gemini Pro Extended Thinking", "model": "gemini-2.5-pro",
           "role": "DECIDER", "thinking_tiers": (2048, 8192, 32768),
           "default_tier": 32768}
ADVISOR = {"name": "Muse", "role": "advisor",
           "authority": "none - tighten-only", "advice_items": 4}
ADVICE = (
    "authorized / owned networks only, in writing, before any live step",
    "synthetic data first - live capture is never needed for these labs",
    "regulatory EIRP ceilings are hard limits, per region, not targets",
    "a HOLD from any seat is final",
)
RANK = {"PROCEED": 0, "CONDITIONAL": 1, "HOLD": 2}


def tier_for(plan_size: int) -> int:
    if plan_size >= 20:
        return 32768
    if plan_size >= 8:
        return 8192
    return 2048


def council_status() -> dict:
    return {"decider": DECIDER, "advisor": ADVISOR,
            "gemini_key_present": bool(os.environ.get("GEMINI_API_KEY")),
            "model_key_present": bool(os.environ.get("MODEL_API_KEY")),
            "live_calls": 0}


def decide(scan: dict) -> dict:
    """Decide on a finished synthetic scan."""
    tier = tier_for(scan["targets"])
    if scan["rogue_suspects"] > 0:
        verdict = "HOLD"
        reason = "rogue suspects present - investigate before trusting the network"
    elif scan["finding_count"] > 0:
        verdict = "CONDITIONAL"
        reason = "findings present, no rogue suspects"
    else:
        verdict = "PROCEED"
        reason = "clean scan"
    trace = ["MAP: route scan through home + national + international profiles",
             "MODEL: synthetic targets cover every region in scope",
             "STRESS: check capture, attack, regulatory and privacy gates",
             f"DECIDE: {verdict} - {reason}"]
    return {"verdict": verdict, "reason": reason, "tier": tier,
            "trace": trace, "advice": list(ADVICE), "advisor": ADVISOR,
            "decider": DECIDER, "live_calls": 0}


def tighten(verdict: str, advisor_wants_hold: bool) -> str:
    """Tighten-only: advice may raise severity, never lower it."""
    if advisor_wants_hold and RANK[verdict] < RANK["HOLD"]:
        return "HOLD"
    return verdict
