"""Handshake validator - WPA2/WPA3 4-way handshake (educational).

Real PMK derivation with PBKDF2-HMAC-SHA1 (hashlib, 4096 iterations,
as in 802.11) on a SYNTHETIC passphrase + SSID, plus a 4-message
EAPOL-Key state machine. The MIC check is a teaching model (HMAC over
the message with the derived PMK) - labelled simulated, never used on
captured traffic. Cracking real passwords is a HOLD gate.
"""
from __future__ import annotations

import hashlib
import hmac


def derive_pmk(passphrase: str, ssid: str) -> bytes:
    return hashlib.pbkdf2_hmac("sha1", passphrase.encode(),
                               ssid.encode(), 4096, dklen=32)


def _mic(pmk: bytes, msg_no: int, replay: int) -> str:
    return hmac.new(pmk, f"eapol-msg{msg_no}-replay{replay}".encode(),
                    hashlib.sha1).hexdigest()[:16]


def build_handshake(passphrase: str = "lab-passphrase-synthetic",
                    ssid: str = "LabNet") -> list[dict]:
    pmk = derive_pmk(passphrase, ssid)
    return [{"msg": i, "replay": i, "mic": _mic(pmk, i, i),
             "from": "AP" if i % 2 == 1 else "STA"} for i in (1, 2, 3, 4)]


def validate_handshake(messages: list[dict],
                       passphrase: str = "lab-passphrase-synthetic",
                       ssid: str = "LabNet") -> dict:
    pmk = derive_pmk(passphrase, ssid)
    errors = []
    if [m.get("msg") for m in messages] != [1, 2, 3, 4]:
        errors.append("state machine order is not 1-2-3-4")
    for m in messages:
        if m.get("replay") != m.get("msg"):
            errors.append(f"replay counter mismatch on msg {m.get('msg')}")
        if m.get("msg") in (2, 3, 4):
            expected = _mic(pmk, m["msg"], m["replay"])
            if m.get("mic") != expected:
                errors.append(f"MIC mismatch on msg {m['msg']}")
    return {"valid": not errors, "errors": errors,
            "pmk_sha256_prefix": hashlib.sha256(pmk).hexdigest()[:16],
            "mic_model": "simulated-educational", "messages_checked": len(messages)}
