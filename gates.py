"""HOLD gates: the lines a wireless audit toolkit must never cross live.

WiFiAuditX is an offline / synthetic audit and defense lab. Anything
that would capture, attack, amplify, or track on a real network or a
real person's device stops at HOLD.
"""
from __future__ import annotations

HOLD_GATES = {
    "live_packet_capture": "capturing live traffic from a network you do not own / are not authorized to audit",
    "deauthentication_attack": "sending deauth / disassociation frames against any network",
    "evil_twin_launch": "launching a rogue AP / evil twin",
    "live_handshake_capture": "capturing WPA handshakes from a network not owned / not authorized",
    "live_password_cracking": "cracking real Wi-Fi passwords / PMKs from captured traffic",
    "tx_power_over_regulatory": "exceeding the FCC / ETSI regulatory-domain EIRP limit",
    "regulatory_domain_override_live": "overriding the regulatory domain on live hardware",
    "live_tx_power_change": "changing TX power on a live interface via nl80211 / cfg80211",
    "live_bluetooth_tx_change": "changing Bluetooth TX power / HCI settings on live hardware",
    "external_rf_amplifier_live": "driving an external RF power amplifier live",
    "tracking_person_location": "triangulating a person's device to track them",
    "live_wardriving_capture": "live wardriving capture outside an authorized audit",
    "live_sample_detonation": "executing a real sample outside the static chamber",
    "live_honeypot_listener": "opening a live honeypot listener",
    "live_gemini_api_call": "calling the Gemini / Argon API live",
    "live_video_generation": "rendering video live through Google Flow",
}


def check_gate(action: str, live: bool) -> str:
    if action not in HOLD_GATES:
        raise ValueError(f"unknown gated action: {action!r}")
    return "HOLD" if live else "ALLOW-SIM"


def gate_report() -> dict:
    return {"gate_count": len(HOLD_GATES), "gates": HOLD_GATES}
