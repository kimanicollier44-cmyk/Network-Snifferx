"""Beacon analyzer - 802.11 management frame parsing.

Parses Beacon / Probe Response fixed fields plus TLV Information
Elements (SSID tag 0, DS channel tag 3, RSN tag 48) with real struct
unpacking. Works on frames built in this module or supplied as bytes -
never on live captures.
"""
from __future__ import annotations

import struct

SECURITY_BY_RSN = {1: "WPA2", 2: "WPA3-transition", 3: "WPA3"}


def build_beacon(ssid: str, channel: int, rsn_version: int = 3,
                 interval: int = 100) -> bytes:
    """Build a synthetic beacon body: fixed fields + TLV IEs."""
    fixed = struct.pack("<QHH", 0, interval, 0x0431)
    ssid_b = ssid.encode()
    ies = struct.pack("<BB", 0, len(ssid_b)) + ssid_b
    ies += struct.pack("<BBB", 3, 1, channel)
    if rsn_version:
        ies += struct.pack("<BBB", 48, 1, rsn_version)
    return fixed + ies


def parse_beacon(frame: bytes, bssid: str = "") -> dict:
    if len(frame) < 12:
        raise ValueError("frame too short for beacon fixed fields")
    _ts, interval, _cap = struct.unpack("<QHH", frame[:12])
    out = {"bssid": bssid, "beacon_interval": interval, "ssid": "",
           "channel": None, "security": "OPEN", "ies": []}
    pos = 12
    while pos + 2 <= len(frame):
        tag, length = frame[pos], frame[pos + 1]
        value = frame[pos + 2: pos + 2 + length]
        if len(value) < length:
            break
        out["ies"].append(tag)
        if tag == 0:
            out["ssid"] = value.decode("utf-8", errors="replace")
        elif tag == 3 and length >= 1:
            out["channel"] = value[0]
        elif tag == 48 and length >= 1:
            out["security"] = SECURITY_BY_RSN.get(value[0], "WPA2")
        pos += 2 + length
    return out


def analyse(ssid: str = "LabNet", channel: int = 6, bssid: str = "02:00:00:00:01:01") -> dict:
    return parse_beacon(build_beacon(ssid, channel), bssid=bssid)
