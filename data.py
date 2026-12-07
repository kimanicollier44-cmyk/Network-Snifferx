"""Network-SnifferX data — synthetic only.

Home profile is a SYNTHETIC home lab (10 devices, documentation IPs in
192.168.99.0/24). Darion's real home LAN data is private and is NEVER
stored in this repo. All scan targets use locally-administered BSSIDs
and documentation-style SSIDs — no real network, place or person.
"""
from __future__ import annotations

# --- Regulatory regions: 1 national (US) + 7 international --------------
REGIONS = [
    {"code": "US", "name": "United States", "scope": "national",
     "domain": "FCC", "wifi_max_eirp_dbm": 30, "channels_24": "1-11"},
    {"code": "CA", "name": "Canada", "scope": "international",
     "domain": "ISED", "wifi_max_eirp_dbm": 30, "channels_24": "1-11"},
    {"code": "GB", "name": "United Kingdom", "scope": "international",
     "domain": "ETSI", "wifi_max_eirp_dbm": 20, "channels_24": "1-13"},
    {"code": "EU", "name": "European Union", "scope": "international",
     "domain": "ETSI", "wifi_max_eirp_dbm": 20, "channels_24": "1-13"},
    {"code": "JP", "name": "Japan", "scope": "international",
     "domain": "JP", "wifi_max_eirp_dbm": 20, "channels_24": "1-13"},
    {"code": "AU", "name": "Australia", "scope": "international",
     "domain": "ACMA", "wifi_max_eirp_dbm": 20, "channels_24": "1-13"},
    {"code": "BR", "name": "Brazil", "scope": "international",
     "domain": "ANATEL", "wifi_max_eirp_dbm": 27, "channels_24": "1-13"},
    {"code": "IN", "name": "India", "scope": "international",
     "domain": "WPC", "wifi_max_eirp_dbm": 20, "channels_24": "1-13"},
]

# --- Synthetic home lab: the "connect to home network" profile ----------
HOME_NETWORK = {
    "ssid": "HomeLab-Synthetic",
    "subnet": "192.168.99.0/24",
    "gateway": "192.168.99.1",
    "security": "WPA3",
    "pmf": "required",
    "connection": "simulated — no live connection is made",
    "live": False,
}
HOME_DEVICES = [
    {"name": f"home-device-{i:02d}", "ip": f"192.168.99.{10 + i}",
     "kind": k, "online": i != 9}
    for i, k in enumerate([
        "router", "iphone-sniffer", "laptop", "desktop", "smart-tv",
        "printer", "camera", "speaker", "tablet", "iot-sensor"])
]

# --- Scan targets: 12 synthetic networks, 6 national + 6 international ---
def _ap(ssid, bssid, channel, security, pmf, band, rssi, region):
    return {"ssid": ssid, "bssid": bssid, "channel": channel,
            "security": security, "pmf": pmf, "band": band,
            "rssi": rssi, "region": region}

BASELINE_APS = [
    _ap("SnifferLab", "02:00:00:00:02:01", 6, "WPA3", "required", "2.4GHz", -48, "US"),
    _ap("SnifferLab-5G", "02:00:00:00:02:02", 36, "WPA3", "required", "5GHz", -52, "US"),
    _ap("SnifferGuest", "02:00:00:00:02:03", 11, "WPA2", "capable", "2.4GHz", -60, "US"),
]
SCAN_TARGETS = BASELINE_APS + [
    # national (US) observations
    _ap("SnifferLab-5G", "02:00:00:00:02:02", 36, "OPEN", "disabled", "5GHz", -41, "US"),   # downgrade
    _ap("SnifferLab", "02:00:00:00:99:01", 1, "WPA2", "capable", "2.4GHz", -35, "US"),       # evil twin
    _ap("SnifferGuest", "02:00:00:00:02:03", 6, "WPA2", "capable", "2.4GHz", -63, "US"),     # channel drift
    # international observations (one clean AP per region)
    _ap("SnifferLab-CA", "02:00:00:00:03:01", 6, "WPA3", "required", "2.4GHz", -55, "CA"),
    _ap("SnifferLab-GB", "02:00:00:00:03:02", 13, "WPA3", "required", "2.4GHz", -57, "GB"),
    _ap("SnifferLab-EU", "02:00:00:00:03:03", 13, "WPA2", "capable", "2.4GHz", -59, "EU"),
    _ap("SnifferLab-JP", "02:00:00:00:03:04", 13, "WPA3", "required", "2.4GHz", -54, "JP"),
    _ap("SnifferLab-AU", "02:00:00:00:03:05", 11, "WPA2", "capable", "2.4GHz", -61, "AU"),
    _ap("SnifferLab-BR", "02:00:00:00:03:06", 11, "WPA3", "required", "2.4GHz", -58, "BR"),
]

ROGUE_BSSID = "02:00:00:00:99:01"
WARDRIVE_READINGS = [
    {"bssid": ROGUE_BSSID, "ssid": "SnifferLab", "x": 0.0, "y": 0.0, "rssi": -74},
    {"bssid": ROGUE_BSSID, "ssid": "SnifferLab", "x": 60.0, "y": 0.0, "rssi": -74},
    {"bssid": ROGUE_BSSID, "ssid": "SnifferLab", "x": 0.0, "y": 80.0, "rssi": -74},
    {"bssid": ROGUE_BSSID, "ssid": "SnifferLab", "x": 60.0, "y": 80.0, "rssi": -74},
]

HARDENING_GOOD = {
    "pmf": "required", "wpa3": True, "wpa2": True, "wep": False,
    "tkip": False, "wps": False, "admin_https_only": True,
    "default_admin_password_changed": True,
    "legacy_80211b_rates": False, "remote_admin_wan": False,
}
HARDENING_WEAK = {
    "pmf": "disabled", "wpa3": False, "wpa2": True, "wep": True,
    "tkip": True, "wps": True, "admin_https_only": False,
    "default_admin_password_changed": False,
    "legacy_80211b_rates": True, "remote_admin_wan": True,
}
