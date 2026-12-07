import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import channels as CH
import council as C
import engine as E
from wifi_handshake import build_handshake, derive_pmk, validate_handshake
from wifi_triangulation import is_randomized_mac, rssi_to_distance


def test_home_simulated_not_live():
    h = E.connect_home()
    assert h["connected"] and h["live"] is False and h["live_calls"] == 0
    assert h["devices"] == 10


def test_regions_national_international():
    r = E.region_report()
    assert r["national_count"] == 1 and r["international_count"] == 7
    assert r["national"][0]["domain"] == "FCC"


def test_scan_findings():
    s = E.sniff_scan()
    assert s["targets"] == 12 and s["rogue_suspects"] == 2
    assert s["top_severity"] == 95 and s["live_calls"] == 0


def test_handshake_real_pbkdf2():
    pmk = derive_pmk("lab-passphrase-synthetic", "LabNet")
    assert len(pmk) == 32
    assert validate_handshake(build_handshake())["valid"] is True
    bad = build_handshake()
    bad[1]["mic"] = "0" * 16
    assert validate_handshake(bad)["valid"] is False


def test_triangulation_recovers_rogue():
    pos = E.locate_rogue()["position"]
    assert abs(pos["x"] - 30) < 1.5 and abs(pos["y"] - 40) < 1.5
    assert rssi_to_distance(-40) == 1.0
    assert is_randomized_mac("02:00:00:00:99:01") is True


def test_council_tighten_only():
    d = C.decide(E.sniff_scan())
    assert d["verdict"] == "HOLD" and len(d["advice"]) == 4
    assert C.tighten("PROCEED", True) == "HOLD"
    assert C.tighten("HOLD", False) == "HOLD"
    assert C.tier_for(25) == 32768 and C.tier_for(3) == 2048


def test_channels_never_live():
    ch = CH.channel_report()
    assert [c["id"] for c in ch["channels"]] == ["gmail", "youtube", "iphone"]
    assert ch["all_live"] is False and ch["credentials_stored"] is False


def test_internet_door_off_without_signin(monkeypatch):
    monkeypatch.delenv("GOOGLE_ACCESS_TOKEN", raising=False)
    import internet_door as ID
    st = ID.door_status()
    assert st["door"] == "OFF" and st["token_stored"] is False
    assert st["providers"] == ["gmail", "youtube"]
    chk = ID.sign_in_check("gmail")
    assert chk["live_calls"] == 0 and chk["connected"] is False
    assert ID.sign_in_check("youtube")["door"] == "OFF"


def test_ledger_seals_only_on_proceed():
    clean = {"targets": 3, "rogue_suspects": 0, "finding_count": 0,
             "regions_covered": ["US"]}
    assert E.seal_if_proceed(clean, "PROCEED")["sealed"] is True
    assert E.seal_if_proceed(clean, "HOLD")["sealed"] is False
    ok, _ = E.verify_ledger()
    assert ok
