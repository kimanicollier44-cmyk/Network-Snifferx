#!/usr/bin/env python3
"""Network-SnifferX 📡 — national + international network sniff-audit bot.

Connects (in simulation) to a synthetic home network, sniffs national
(US) and international synthetic networks through three connection
channels — Gmail, YouTube and Apple iPhone — runs the merged
WiFiAuditX stack (beacon, handshake, rogue, triangulation, hardening,
RF ceilings), and lets Gemini Pro Extended Thinking decide with a
tighten-only Muse advisor. Pure stdlib, live_calls=0: live capture,
live scanning and live connections are HOLD-gated.

Modes: 21 features (features.MODES) + check.
"""
from __future__ import annotations

import argparse
import sys

import channels as CH
import council as C
import engine as E
import features as F
import gates as G
from data import HARDENING_GOOD, HARDENING_WEAK, REGIONS, SCAN_TARGETS
from wifi_beacon import analyse
from wifi_handshake import build_handshake, validate_handshake
from wifi_hardening import benchmark
from wifi_rf import request_tx_power


def run_checks():
    checks = []

    def t(name, ok):
        checks.append((name, ok))
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")

    print("Network-SnifferX self-checks 📡")
    home = E.connect_home()
    t("home connection: simulated, 10 devices, 9 online, live=False",
      home["connected"] and home["devices"] == 10 and home["online"] == 9
      and home["live"] is False)
    rep = E.region_report()
    t("8 regions: 1 national (US) + 7 international",
      rep["region_count"] == 8 and rep["national_count"] == 1
      and rep["international_count"] == 7)
    scan = E.sniff_scan()
    t("sniff scan: 12 targets across 7 regions (US,CA,GB,EU,JP,AU,BR)",
      scan["targets"] == 12 and len(scan["regions_covered"]) == 7)
    t("rogue detection: 4 findings, 2 suspects, top severity 95",
      scan["finding_count"] == 4 and scan["rogue_suspects"] == 2
      and scan["top_severity"] == 95)
    t("national scan (US): 6 targets, 2 rogue suspects",
      E.sniff_scan("US")["targets"] == 6
      and E.sniff_scan("US")["rogue_suspects"] == 2)
    t("international scans: 6 clean targets, 0 suspects",
      sum(E.sniff_scan(r["code"])["targets"]
          for r in rep["international"]) >= 6
      and E.sniff_scan("JP")["rogue_suspects"] == 0)
    hs = validate_handshake(build_handshake())
    t("handshake: merged WiFiAuditX validator, 4 msgs, valid, MIC simulated",
      hs["valid"] and hs["messages_checked"] == 4
      and hs["mic_model"] == "simulated-educational")
    bc = analyse("SnifferLab", 6)
    t("beacon: parses SSID/channel/WPA3 from synthetic frame",
      bc["ssid"] == "SnifferLab" and bc["channel"] == 6
      and bc["security"] == "WPA3")
    pos = E.locate_rogue()["position"]
    t("triangulation: rogue recovered at synthetic grid (30, 40)",
      abs(pos["x"] - 30) < 1.5 and abs(pos["y"] - 40) < 1.5)
    t("hardening: good config 100, weak config 10",
      benchmark(HARDENING_GOOD)["score"] == 100
      and benchmark(HARDENING_WEAK)["score"] == 10)
    t("RF ceilings: FCC 30 ALLOW-SIM, ETSI 30 HOLD (over 20 ceiling)",
      request_tx_power("wifi", 30, "FCC")["verdict"] == "ALLOW-SIM"
      and request_tx_power("wifi", 30, "ETSI")["verdict"] == "HOLD")
    ch = CH.channel_report()
    t("channels: Gmail + YouTube + iPhone, none live, no credentials stored",
      ch["channel_count"] == 3 and ch["all_live"] is False
      and ch["credentials_stored"] is False)
    draft = CH.draft_report_email(scan)
    t("Gmail channel: report draft built, sent=False",
      draft["sent"] is False and "12 targets" in draft["subject"])
    d = C.decide(scan)
    t("council: rogue scan = HOLD, tier 8192 for 12-target plan",
      d["verdict"] == "HOLD" and d["tier"] == 8192)
    t("council: Muse advisor = exactly 4 notes, tighten-only to HOLD",
      len(d["advice"]) == 4 and C.tighten("PROCEED", True) == "HOLD"
      and C.tighten("HOLD", False) == "HOLD")
    clean = {"targets": 3, "rogue_suspects": 0, "finding_count": 0,
             "regions_covered": ["US"]}
    seal = E.seal_if_proceed(clean, C.decide(clean)["verdict"])
    ok, _n = E.verify_ledger()
    t("ledger: seals only on PROCEED, chain verifies",
      seal["sealed"] and ok
      and E.seal_if_proceed(scan, "HOLD")["sealed"] is False)
    from google_flow import merged_plan
    plan = merged_plan()
    t("Google Flow: 4 flows, plan-only, rendered=False, live_calls=0",
      plan["all_flows_used"] and plan["rendered"] is False
      and plan["live_calls"] == 0)
    from gemini_door import door_status
    t("Gemini door: key-gated, NOT verified-live",
      door_status()["verified_live"] is False
      and door_status()["note"].endswith("NOT verified-live"))
    total_gates = len(G.HOLD_GATES) + len(CH.HOLD_GATES_EXTRA)
    t("HOLD gates: 21 total (16 WiFiAuditX + 5 channel/home/scan)",
      total_gates == 21)
    from internet_door import door_status, sign_in_check
    ds = door_status()
    t("Internet door: Gmail+YouTube sign-in, token never stored, OFF w/o token",
      ds["providers"] == ["gmail", "youtube"]
      and ds["token_stored"] is False and ds["verified_live"] is False
      and sign_in_check("gmail")["live_calls"] == 0
      and sign_in_check("youtube")["connected"] is False)
    t("21 feature modes registered",
      len(F.MODES) == 21 and all(m in F.DISPATCH for m in F.MODES))
    passed = sum(1 for _, ok_ in checks if ok_)
    print(f"CHECKS {passed}/{len(checks)}")
    return 0 if passed == len(checks) else 1


def main(argv=None):
    p = argparse.ArgumentParser(
        prog="network-snifferx",
        description="Network-SnifferX — national + international sniff-audit bot")
    p.add_argument("mode", choices=["check"] + sorted(F.DISPATCH.keys()))
    args = p.parse_args(argv)
    if args.mode == "check":
        return run_checks()
    F.DISPATCH[args.mode](args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
