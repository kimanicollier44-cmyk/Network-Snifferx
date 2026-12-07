"""Network-SnifferX engine — sniff-scan model, home connection, ledger.

The sniffer is a MODEL over synthetic scan targets: it "connects" to
the synthetic home profile, sniffs the 12 synthetic targets across
national + international regions, runs the merged WiFiAuditX stack
(rogue detection, handshake, beacon, hardening, triangulation) and
seals the result into a sha256 ledger ONLY on a council PROCEED.
live_calls=0 everywhere — live capture is HOLD gate
``live_packet_capture``.
"""
from __future__ import annotations

import hashlib
import json

from data import (BASELINE_APS, HOME_DEVICES, HOME_NETWORK, REGIONS,
                  ROGUE_BSSID, SCAN_TARGETS, WARDRIVE_READINGS)
from wifi_rogue import detect
from wifi_triangulation import WardriveStore, trilaterate

LEDGER: list[dict] = []


def connect_home() -> dict:
    """Simulated home connection — no live network is touched."""
    online = sum(1 for d in HOME_DEVICES if d["online"])
    return {"network": HOME_NETWORK, "devices": len(HOME_DEVICES),
            "online": online, "offline": len(HOME_DEVICES) - online,
            "connected": True, "live": False, "live_calls": 0}


def region_report() -> dict:
    nat = [r for r in REGIONS if r["scope"] == "national"]
    intl = [r for r in REGIONS if r["scope"] == "international"]
    return {"regions": REGIONS, "region_count": len(REGIONS),
            "national": nat, "international": intl,
            "national_count": len(nat), "international_count": len(intl)}


def sniff_scan(region: str | None = None) -> dict:
    """Run the sniff model over synthetic targets (optionally one region)."""
    targets = [t for t in SCAN_TARGETS
               if region is None or t["region"] == region]
    observed = [t for t in targets if t not in BASELINE_APS] or targets
    det = detect(BASELINE_APS, targets)
    lines = [f"{t['ssid']} [{t['region']}] ch{t['channel']} "
             f"{t['security']} RSSI {t['rssi']} dBm" for t in targets]
    return {"targets": len(targets), "observed": len(observed),
            "finding_count": det["finding_count"],
            "findings": det["findings"],
            "top_severity": det["top_severity"],
            "rogue_suspects": det["rogue_suspects"],
            "regions_covered": sorted({t["region"] for t in targets}),
            "summary_lines": lines, "live": False, "live_calls": 0}


def locate_rogue() -> dict:
    store = WardriveStore()
    for r in WARDRIVE_READINGS:
        store.add(r)
    pos = trilaterate(store.readings_for(ROGUE_BSSID))
    return {"bssid": ROGUE_BSSID, "position": pos,
            "drift": store.drift(ROGUE_BSSID)}


def _seal(entry: dict) -> dict:
    prev = LEDGER[-1]["seal"] if LEDGER else "GENESIS"
    body = json.dumps(entry, sort_keys=True).encode()
    seal = hashlib.sha256(prev.encode() + body).hexdigest()
    rec = {"entry": entry, "prev": prev, "seal": seal}
    LEDGER.append(rec)
    return rec


def seal_if_proceed(scan: dict, verdict: str) -> dict:
    if verdict != "PROCEED":
        return {"sealed": False, "reason": f"verdict is {verdict}, not PROCEED"}
    rec = _seal({"targets": scan["targets"],
                 "regions": scan["regions_covered"],
                 "findings": scan["finding_count"]})
    return {"sealed": True, "seal": rec["seal"]}


def verify_ledger() -> tuple[bool, int]:
    prev = "GENESIS"
    for rec in LEDGER:
        body = json.dumps(rec["entry"], sort_keys=True).encode()
        expect = hashlib.sha256(prev.encode() + body).hexdigest()
        if expect != rec["seal"] or rec["prev"] != prev:
            return False, len(LEDGER)
        prev = rec["seal"]
    return True, len(LEDGER)
