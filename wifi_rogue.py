"""Rogue AP detector - evil twin & configuration drift heuristics.

Compares observed APs against a known-good baseline for the same
SSID/BSSID: security downgrade, PMF loss, channel shift, and an
unknown BSSID reusing a protected SSID (evil-twin suspect).
"""
from __future__ import annotations

SECURITY_RANK = {"OPEN": 0, "WEP": 1, "WPA": 2, "WPA2": 3,
                 "WPA3-transition": 4, "WPA3": 5}


def detect(baseline: list[dict], observed: list[dict]) -> dict:
    by_bssid = {a["bssid"]: a for a in baseline}
    by_ssid = {}
    for a in baseline:
        by_ssid.setdefault(a["ssid"], []).append(a)
    findings = []
    for ap in observed:
        base = by_bssid.get(ap["bssid"])
        if base is None:
            if ap["ssid"] in by_ssid:
                findings.append({"kind": "evil_twin_suspect", "severity": 90,
                                 "ssid": ap["ssid"], "bssid": ap["bssid"],
                                 "detail": "unknown BSSID reusing a baseline SSID"})
            continue
        if SECURITY_RANK.get(ap["security"], 0) < SECURITY_RANK.get(base["security"], 0):
            findings.append({"kind": "security_downgrade", "severity": 95,
                             "ssid": ap["ssid"], "bssid": ap["bssid"],
                             "detail": f"{base['security']} -> {ap['security']}"})
        if ap.get("pmf") != base.get("pmf") and base.get("pmf") == "required":
            findings.append({"kind": "pmf_loss", "severity": 70,
                             "ssid": ap["ssid"], "bssid": ap["bssid"],
                             "detail": f"PMF {base['pmf']} -> {ap.get('pmf')}"})
        if ap["channel"] != base["channel"]:
            findings.append({"kind": "channel_shift", "severity": 40,
                             "ssid": ap["ssid"], "bssid": ap["bssid"],
                             "detail": f"channel {base['channel']} -> {ap['channel']}"})
    findings.sort(key=lambda f: -f["severity"])
    return {"findings": findings, "finding_count": len(findings),
            "top_severity": findings[0]["severity"] if findings else 0,
            "rogue_suspects": sum(1 for f in findings
                                  if f["kind"] in ("evil_twin_suspect", "security_downgrade")),
            "observed": len(observed), "baseline": len(baseline)}
