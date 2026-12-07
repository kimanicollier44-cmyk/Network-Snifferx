"""Network-SnifferX CLI modes — 20 features, every one offline."""
from __future__ import annotations

import json

import channels as CH
import council as C
import engine as E
import gates as G
import gemini_door as GD
import google_flow as GF
import internet_door as ID
from data import HARDENING_GOOD, HARDENING_WEAK
from wifi_beacon import analyse
from wifi_handshake import build_handshake, validate_handshake
from wifi_hardening import benchmark
from wifi_rf import amplifier_notes, request_tx_power


def _p(obj):
    print(json.dumps(obj, indent=2, default=str))


def m_home(a): _p(E.connect_home())
def m_regions(a): _p(E.region_report())
def m_national(a): _p(E.sniff_scan("US"))
def m_international(a):
    out = {r["code"]: E.sniff_scan(r["code"])
           for r in E.region_report()["international"]}
    _p({"regions": list(out), "live_calls": 0,
        "targets_total": sum(v["targets"] for v in out.values())})
def m_scan(a): _p(E.sniff_scan())
def m_handshake(a): _p(validate_handshake(build_handshake()))
def m_beacon(a): _p(analyse("SnifferLab", 6))
def m_rogue(a):
    s = E.sniff_scan()
    _p({"findings": s["findings"], "rogue_suspects": s["rogue_suspects"],
        "top_severity": s["top_severity"]})
def m_triangulate(a): _p(E.locate_rogue())
def m_hardening(a):
    _p({"good": benchmark(HARDENING_GOOD), "weak": benchmark(HARDENING_WEAK)})
def m_rf(a):
    _p({"fcc_30": request_tx_power("wifi", 30, "FCC"),
        "etsi_30": request_tx_power("wifi", 30, "ETSI"),
        "notes": amplifier_notes()})
def m_channels(a): _p(CH.channel_report())
def m_gmail(a):
    s = E.sniff_scan()
    _p({"draft": CH.draft_report_email(s),
        "sign_in_check": ID.sign_in_check("gmail")})
def m_youtube(a):
    plan = GF.merged_plan()
    _p({"channel": CH.CHANNELS[1], "flow_plan": plan,
        "sign_in_check": ID.sign_in_check("youtube")})
def m_internet(a):
    _p({"door": ID.door_status(),
        "gmail": ID.sign_in_check("gmail"),
        "youtube": ID.sign_in_check("youtube")})
def m_iphone(a): _p({"channel": CH.CHANNELS[2], "home": E.connect_home()})
def m_council(a):
    s = E.sniff_scan()
    _p(C.decide(s))
def m_gemini(a): _p({"status": GD.door_status(), "council": C.council_status()})
def m_flow(a): _p(GF.merged_plan())
def m_gates(a):
    gates = dict(G.HOLD_GATES); gates.update(CH.HOLD_GATES_EXTRA)
    _p({"gate_count": len(gates), "gates": gates})
def m_ledger(a):
    s = E.sniff_scan()
    d = C.decide(s)
    seal = E.seal_if_proceed(s, d["verdict"])
    ok, n = E.verify_ledger()
    _p({"verdict": d["verdict"], "seal": seal, "ledger_ok": ok, "entries": n})


DISPATCH = {
    "home": m_home, "regions": m_regions, "national": m_national,
    "international": m_international, "scan": m_scan,
    "handshake": m_handshake, "beacon": m_beacon, "rogue": m_rogue,
    "triangulate": m_triangulate, "hardening": m_hardening, "rf": m_rf,
    "channels": m_channels, "gmail": m_gmail, "youtube": m_youtube,
    "internet": m_internet,
    "iphone": m_iphone, "council": m_council, "gemini": m_gemini,
    "flow": m_flow, "gates": m_gates, "ledger": m_ledger,
}
MODES = sorted(DISPATCH)
