"""Connection channels — Gmail, YouTube, Apple iPhone.

These are the three connection routes Darion named. Each is a
names-only, plan/report channel in this build: no credentials are
stored, no message is sent, no video is uploaded and no live device
connection is made (live_calls=0). Sending / uploading / pairing live
is HOLD-gated and needs Darion's explicit approval per action.
"""
from __future__ import annotations

import internet_door as ID

CHANNELS = [
    {"id": "gmail", "name": "Gmail", "role": "scan report delivery channel",
     "direction": "outbound report (draft only)", "live": False,
     "gate": "live_email_send"},
    {"id": "youtube", "name": "YouTube", "role": "walkthrough / findings film channel",
     "direction": "plan-only via Google Flow Filmmaking", "live": False,
     "gate": "live_video_generation"},
    {"id": "iphone", "name": "Apple iPhone", "role": "mobile sniffer client",
     "direction": "synthetic scan import from the phone sniffer seat",
     "live": False, "gate": "live_device_pairing"},
]

HOLD_GATES_EXTRA = {
    "live_email_send": "sending a Gmail report without Darion's per-send approval",
    "live_device_pairing": "pairing / connecting a live iPhone to the scout",
    "live_home_connection": "connecting to a live home network / router",
    "live_national_scan": "scanning a live national network not owned / authorized",
    "live_international_scan": "scanning a live international network not owned / authorized",
}


def channel_report() -> dict:
    return {"channels": CHANNELS, "channel_count": len(CHANNELS),
            "all_live": False, "live_calls": 0,
            "credentials_stored": False,
            "internet_door": ID.door_status()}


def draft_report_email(scan: dict) -> dict:
    """A Gmail draft — built, never sent by this code."""
    return {"channel": "gmail", "sent": False,
            "subject": f"Network-SnifferX scan: {scan['targets']} targets, "
                       f"{scan['rogue_suspects']} rogue suspects",
            "body_lines": scan["summary_lines"]}
