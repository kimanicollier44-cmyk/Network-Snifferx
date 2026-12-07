"""Hardening benchmark - CIS-style Wireless LAN checks.

Each check maps to a WLAN-controller hardening item: Management Frame
Protection (802.11w), legacy protocol deprecation, WPA3, WPS off, and
administrative access controls. Returns a 0-100 score + findings.
"""
from __future__ import annotations

CHECKS = [
    ("CIS-WLAN-1.1", "pmf_required", lambda c: c.get("pmf") == "required",
     "Management Frame Protection (802.11w) must be required"),
    ("CIS-WLAN-1.2", "wpa3_enabled", lambda c: bool(c.get("wpa3")),
     "WPA3 must be enabled"),
    ("CIS-WLAN-1.3", "wep_disabled", lambda c: not c.get("wep"),
     "WEP must be disabled (broken)"),
    ("CIS-WLAN-1.4", "tkip_disabled", lambda c: not c.get("tkip"),
     "TKIP must be disabled (deprecated)"),
    ("CIS-WLAN-1.5", "wps_disabled", lambda c: not c.get("wps"),
     "WPS must be disabled"),
    ("CIS-WLAN-2.1", "admin_https_only", lambda c: bool(c.get("admin_https_only")),
     "Admin access must be HTTPS only"),
    ("CIS-WLAN-2.2", "default_password_changed",
     lambda c: bool(c.get("default_admin_password_changed")),
     "Default admin password must be changed"),
    ("CIS-WLAN-2.3", "legacy_rates_disabled",
     lambda c: not c.get("legacy_80211b_rates"),
     "Legacy 802.11b rates must be disabled"),
    ("CIS-WLAN-2.4", "no_wan_remote_admin", lambda c: not c.get("remote_admin_wan"),
     "Remote admin from WAN must be disabled"),
    ("CIS-WLAN-2.5", "wpa2_minimum", lambda c: bool(c.get("wpa2") or c.get("wpa3")),
     "Security must be WPA2 or better"),
]


def benchmark(config: dict) -> dict:
    results = []
    for cid, _key, fn, desc in CHECKS:
        ok = bool(fn(config))
        results.append({"id": cid, "pass": ok, "description": desc})
    passed = sum(1 for r in results if r["pass"])
    return {"score": round(100 * passed / len(results)),
            "passed": passed, "total": len(results),
            "failures": [r for r in results if not r["pass"]],
            "results": results}
