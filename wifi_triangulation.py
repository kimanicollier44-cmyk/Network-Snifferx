"""Rogue AP triangulation - RSSI trilateration over wardriving logs.

From the video prompt, in full:
1. Ingest wardriving logs (CSV / JSON / Kismet-style records) with
   BSSID, SSID, timestamps, GPS-style grid points, and RSSI.
2. Store them in an extensible store for historical drift analysis.
3. Trilaterate a BSSID from >= 3 spatially separated RSSI readings
   using the log-distance path-loss model.
4. Fingerprint devices: MAC randomization (locally-administered bit)
   and OUI prefix analysis.

Coordinates are a synthetic local grid in metres - locating a rogue
AP you are authorized to hunt on your own network. Triangulating a
person's device is HOLD gate ``tracking_person_location``.
"""
from __future__ import annotations

import csv
import io
import json
import math
from collections import defaultdict

REFERENCE_DBM = -40.0   # RSSI at 1 metre
PATH_LOSS_EXP = 2.0     # free-space-ish indoor model used by fixtures


def rssi_to_distance(rssi: float, ref: float = REFERENCE_DBM,
                     exponent: float = PATH_LOSS_EXP) -> float:
    return 10 ** ((ref - rssi) / (10 * exponent))


def is_randomized_mac(mac: str) -> bool:
    """Locally-administered bit: 2nd hex digit in {2,6,A,E}."""
    try:
        first = int(mac.split(":")[0], 16)
    except (ValueError, IndexError):
        return False
    return bool(first & 0x02)


def oui_prefix(mac: str) -> str:
    return ":".join(mac.upper().split(":")[:3])


def fingerprint(mac: str) -> dict:
    return {"mac": mac.upper(), "oui": oui_prefix(mac),
            "randomized": is_randomized_mac(mac),
            "note": "randomized addresses rotate - OUI is not a vendor id"
                    if is_randomized_mac(mac) else "globally administered address"}


class WardriveStore:
    """Extensible in-memory store with CSV/JSON ingest + drift history."""

    def __init__(self):
        self.records: list[dict] = []
        self._history: dict[str, list[dict]] = defaultdict(list)

    def add(self, record: dict) -> None:
        rec = {"bssid": record["bssid"].upper(), "ssid": record.get("ssid", ""),
               "x": float(record["x"]), "y": float(record["y"]),
               "rssi": float(record["rssi"]),
               "timestamp": record.get("timestamp", "")}
        self.records.append(rec)
        self._history[rec["bssid"]].append(rec)

    def ingest_csv(self, text: str) -> int:
        rows = list(csv.DictReader(io.StringIO(text)))
        for r in rows:
            self.add(r)
        return len(rows)

    def ingest_json(self, text: str) -> int:
        rows = json.loads(text)
        for r in rows:
            self.add(r)
        return len(rows)

    def readings_for(self, bssid: str) -> list[dict]:
        return list(self._history.get(bssid.upper(), []))

    def drift(self, bssid: str) -> dict:
        recs = self.readings_for(bssid)
        ssids = sorted({r["ssid"] for r in recs})
        return {"bssid": bssid.upper(), "sightings": len(recs),
                "ssids_seen": ssids, "ssid_changed": len(ssids) > 1}


def trilaterate(readings: list[dict]) -> dict:
    """Least-squares position from >=3 readings (Gauss-Newton, 25 steps)."""
    if len(readings) < 3:
        raise ValueError("trilateration needs at least 3 readings")
    pts = [(r["x"], r["y"], rssi_to_distance(r["rssi"])) for r in readings]
    x = sum(p[0] for p in pts) / len(pts)
    y = sum(p[1] for p in pts) / len(pts)
    for _ in range(25):
        # Gauss-Newton on circle residuals
        a11 = a12 = a22 = b1 = b2 = 0.0
        for px, py, d in pts:
            dx, dy = x - px, y - py
            dist = math.hypot(dx, dy) or 1e-9
            resid = dist - d
            gx, gy = dx / dist, dy / dist
            a11 += gx * gx; a12 += gx * gy; a22 += gy * gy
            b1 += -gx * resid; b2 += -gy * resid
        det = a11 * a22 - a12 * a12
        if abs(det) < 1e-12:
            break
        step_x = (b1 * a22 - b2 * a12) / det
        step_y = (a11 * b2 - a12 * b1) / det
        x += step_x; y += step_y
        if math.hypot(step_x, step_y) < 1e-6:
            break
    err = sum(abs(math.hypot(x - px, y - py) - d) for px, py, d in pts) / len(pts)
    return {"x": round(x, 2), "y": round(y, 2), "readings": len(pts),
            "mean_range_error_m": round(err, 3), "model": "log-distance"}
