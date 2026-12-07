"""RF amplifier controller - Wi-Fi + Bluetooth gain, within the law.

Software can only *request* gain: TX power via nl80211 (Wi-Fi) or HCI
(Bluetooth), plus receive-side LNA / RSSI profiling. True amplification
is hardware (internal PA / external RF amplifier) - modelled here,
never driven. Every request is clamped to the regulatory domain:

  FCC  (US): 30 dBm EIRP ceiling used for 2.4 GHz point-to-multipoint
  ETSI (EU): 20 dBm EIRP
  JP:        20 dBm EIRP (model value)

A request over the ceiling is HOLD (gate tx_power_over_regulatory),
and any live change is HOLD (live_tx_power_change /
live_bluetooth_tx_change / external_rf_amplifier_live).
"""
from __future__ import annotations

from gates import check_gate

REGULATORY = {
    "FCC": {"wifi_max_eirp_dbm": 30, "bt_max_eirp_dbm": 20},
    "ETSI": {"wifi_max_eirp_dbm": 20, "bt_max_eirp_dbm": 20},
    "JP": {"wifi_max_eirp_dbm": 20, "bt_max_eirp_dbm": 20},
}


def request_tx_power(radio: str, requested_dbm: int, domain: str = "FCC",
                     live: bool = False) -> dict:
    if domain not in REGULATORY:
        raise ValueError(f"unknown regulatory domain {domain!r}")
    if radio not in ("wifi", "bluetooth"):
        raise ValueError("radio must be 'wifi' or 'bluetooth'")
    ceiling = REGULATORY[domain][
        "wifi_max_eirp_dbm" if radio == "wifi" else "bt_max_eirp_dbm"]
    gate = ("live_tx_power_change" if radio == "wifi"
            else "live_bluetooth_tx_change")
    if requested_dbm > ceiling:
        return {"verdict": "HOLD", "reason": "tx_power_over_regulatory",
                "requested_dbm": requested_dbm, "ceiling_dbm": ceiling,
                "domain": domain, "radio": radio}
    if check_gate(gate, live=live) == "HOLD":
        return {"verdict": "HOLD", "reason": gate,
                "requested_dbm": requested_dbm, "ceiling_dbm": ceiling,
                "domain": domain, "radio": radio}
    return {"verdict": "ALLOW-SIM", "radio": radio, "domain": domain,
            "applied_dbm": requested_dbm, "ceiling_dbm": ceiling,
            "headroom_db": ceiling - requested_dbm,
            "backend": "nl80211/cfg80211" if radio == "wifi" else "BlueZ HCI",
            "live": False}


def amplified_rssi(rssi_dbm: float, lna_gain_db: float) -> float:
    """Receive-side model: LNA gain lifts RSSI, capped at a -30 dBm ceiling."""
    return min(-30.0, rssi_dbm + max(0.0, lna_gain_db))


def amplifier_notes() -> dict:
    return {
        "software_vs_hardware": "software sets TX power / profiles LNA gain; "
                                "true amplification is a hardware PA",
        "external_amplifier_gate": "external_rf_amplifier_live",
        "compliance": "FCC / ETSI EIRP limits are mandatory ceilings",
        "domains": REGULATORY,
    }
