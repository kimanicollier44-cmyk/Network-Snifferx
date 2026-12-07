# Network-SnifferX 📡🛰️

![cover](assets/cover.png)

**The national + international network sniff-audit bot** — by Darion Kellar 👨‍💻

![python](https://img.shields.io/badge/python-3.12-blue)
![stdlib](https://img.shields.io/badge/stdlib-only-success)
![pytest](https://img.shields.io/badge/pytest-9%20passed-brightgreen)
![checks](https://img.shields.io/badge/checks-21%2F21-brightgreen)
![live calls](https://img.shields.io/badge/live__calls-0-red)
![regions](https://img.shields.io/badge/regions-8-orange)
![targets](https://img.shields.io/badge/targets-12-blueviolet)
![modes](https://img.shields.io/badge/modes-21-informational)
![HOLD gates](https://img.shields.io/badge/HOLD__gates-21-yellow)
![docker](https://img.shields.io/badge/docker-ready-blue)
![WiFiAuditX](https://img.shields.io/badge/WiFiAuditX-merged-purple)

---

## 🛠️ Updated Tech Stack Badges

![Python](https://img.shields.io/badge/python-3.12-blue)
![stdlib](https://img.shields.io/badge/stdlib-only-success)
![Pillow](https://img.shields.io/badge/Pillow-cover%20art-yellow)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-CI-black)
![Gemini Pro](https://img.shields.io/badge/Gemini%20Pro-decider-blue)
![Muse](https://img.shields.io/badge/Claude-advisor-orange)
![PBKDF2](https://img.shields.io/badge/PBKDF2-handshake-green)
![sha256](https://img.shields.io/badge/sha256-ledger-purple)
![pytest](https://img.shields.io/badge/pytest-9%20passed-brightgreen)
![docker](https://img.shields.io/badge/docker-ready-blue)

| Layer 🧩 | Tech 🔧 | Notes 📝 |
|----------|---------|----------|
| Language | Python 3.12 🐍 | Pure standard library at runtime — zero dependencies |
| Crypto | `hashlib` PBKDF2-HMAC-SHA1 + HMAC + SHA-256 🔐 | Real 802.11 PMK derivation; ledger seals |
| Frame parsing | `struct` TLV unpacking 📦 | Real beacon Information Element parsing |
| Math | Gauss-Newton trilateration 📐 | Log-distance RSSI model |
| Decider | Gemini Pro Extended Thinking 🧠 | MAP → MODEL → STRESS → DECIDE, tiers 2048/8192/32768 |
| Advisor | Muse 🎭 | Exactly 4 notes, tighten-only, authority none |
| Live door | Gemini 2.5 Flash via `urllib` 🚪 | Key-gated (`GEMINI_API_KEY`), NOT verified-live |
| Visuals | Google Flow (4 flows) 🎬 + Pillow cover 🖼️ | Flow is plan-only; cover is generated locally |
| Testing | pytest (8) + built-in checks (20) ✅ | CI on every push |
| Shipping | Docker 🐳 + GitHub Actions ⚙️ | Image tag `credkellar/network-snifferx:latest` |

---

## ❓ What is this about?

Network-SnifferX 📡 is about **honest network auditing**. It connects (in simulation) to a home network 🏠, sniffs national 🇺🇸 and international 🌍 networks across **8 regulatory regions**, and reports through three connection channels — **Gmail 📬**, **YouTube 🎥** and **Apple iPhone 📱**. It merges the complete **WiFiAuditX** stack 🛜, plans visuals with **Google Flow** 🎬, and lets **Gemini Pro Extended Thinking** 🧠 decide every scan, advised by a tighten-only Muse council 🎭.

Everything is **synthetic** 🧪: no real network, place or person appears anywhere in this repo, Darion's real home LAN data is deliberately excluded 🔒, and every live action stops at a **HOLD gate** 🛑 — `live_calls = 0` everywhere.

## ⚙️ What this does?

- 🏠 **Connects to a synthetic home lab** — 10 devices, 9 online, WPA3, PMF required
- 🌍 **Sniffs 12 synthetic targets** across 8 regions (US national + CA · GB · EU · JP · AU · BR · IN international)
- 📬 **Reports via Gmail** — a report draft is built, **never sent** by this code
- 🎥 **Plans YouTube walkthroughs** — rogue-hunt films planned through Google Flow Filmmaking
- 📱 **Seats an iPhone sniffer** — synthetic scan import from the phone seat
- 🤝 **Validates handshakes** — real PBKDF2-HMAC-SHA1 PMK derivation + 4-message EAPOL-Key state machine
- 🕵️ **Detects rogue APs** — downgrade, PMF loss, channel shift, evil twins (demo: 4 findings, 2 suspects, top severity 95)
- 📍 **Triangulates the rogue** — recovers it at synthetic grid (30, 40)
- 🛡️ **Benchmarks hardening** — CIS-style 10 checks; good config 100, weak config 10
- 📶 **Enforces RF ceilings** — per-region EIRP limits; over-ceiling = HOLD
- 🧠 **Decides by council** — Gemini Pro DECIDER + Muse advisor (exactly 4, tighten-only)
- 🔒 **Seals a sha256 ledger** — only on PROCEED, chain-verifiable

## 🔄 How does this works? Step by step

1. 🏠 **Connect** — `connect_home()` opens the simulated home session (no live router is touched)
2. 🗺️ **Load regions** — 8 regulatory profiles load with their EIRP ceilings and channel maps
3. 📡 **Sniff** — the engine models a scan over the 12 synthetic targets, national first, then international
4. 📦 **Parse beacons** — `wifi_beacon` unpacks each frame's TLV Information Elements (SSID, channel, RSN security)
5. 🤝 **Validate the handshake** — `wifi_handshake` derives the PMK with PBKDF2 and checks all 4 EAPOL messages in order
6. 🕵️ **Hunt rogues** — `wifi_rogue` diffs observed APs against the baseline: downgrades, PMF loss, channel drift, evil twins
7. 📍 **Locate** — `wifi_triangulation` trilaterates any rogue from wardrive RSSI readings
8. 🛡️ **Score hardening** — `wifi_hardening` runs the 10 CIS checks; `wifi_rf` clamps TX power to the region's ceiling
9. 🧠 **Decide** — Gemini Pro thinks (MAP → MODEL → STRESS → DECIDE at tier 2048/8192/32768); Muse advises, tighten-only
10. 🚪 **Gate** — any live step (capture, send, pair, scan live) hits one of 21 HOLD gates and stops
11. 🔒 **Seal or hold** — a clean PROCEED seals into the sha256 ledger; a rogue suspect verdict is HOLD and seals nothing
12. 📬 **Report** — the Gmail draft is built, the YouTube film is planned in Google Flow, the iPhone seat receives the summary — all plan/draft only

```mermaid
flowchart TD
    H[🏠 Home lab connect<br/>simulated] --> S[📡 Sniff scan<br/>12 synthetic targets]
    S --> N[🇺🇸 National: US ×6]
    S --> I[🌍 International: CA·GB·EU·JP·AU·BR ×6]
    N --> W[🛜 WiFiAuditX stack<br/>beacon · handshake · rogue · triangulation · hardening]
    I --> W
    W --> C[🧠 Council decide<br/>Gemini Pro + Muse advisor]
    C --> L[🔒 sha256 ledger<br/>seals ONLY on PROCEED]
    C --> G[📬 Gmail draft · 🎬 YouTube plan · 📱 iPhone seat]
```

## 📋 Requirements?

- 🐍 **Python 3.12+** — that's it for running: pure standard library, zero runtime dependencies
- 🖼️ **Pillow** — only to regenerate the cover (`python3 make_cover.py`)
- 🧪 **pytest** — only to run the test suite
- 🐳 **Docker** (optional) — to build and run the image
- 🔑 **`GEMINI_API_KEY`** (optional) — only if you want the live Gemini door ON; with no key the door is OFF and zero calls are made
- 🔑 **`MODEL_API_KEY`** (optional) — names-only seat marker for the Muse advisor; never a free tier, never called by this code
- 💻 Any OS — Windows, macOS, Linux; no admin rights, no Wi-Fi hardware, no monitor mode needed (it's a model, not a live capture tool)

## 👥 Who is this for?

- 🏠 **Home network owners** who want to understand and drill their own Wi-Fi security
- 🛡️ **Security learners and students** studying 802.11 beacons, handshakes and rogue-AP detection safely
- 👨‍💻 **Network engineers and builders** who need a deterministic audit model with a verifiable ledger
- 🔬 **Researchers** comparing regulatory domains (FCC vs ETSI vs JP…) without touching live spectrum
- 🎓 **Instructors** who need a lab where every dangerous step is visibly HOLD-gated

## 🎯 Who is this against?

- 🕵️ **Rogue APs and evil twins** — fake access points impersonating a trusted SSID
- 📉 **Security downgrades** — a known AP silently dropping from WPA3 to OPEN
- 🔓 **Weak configurations** — WEP, TKIP, WPS, default admin passwords, WAN remote admin
- 📶 **Over-ceiling transmitters** — TX power beyond the region's legal EIRP limit
- 🍯 **Probes and scanners** — HoneypotX classifies recorded trap-log attacks (log-only, no listener)
- 🚫 **It is NOT against people**: tracking a person's device is HOLD gate `tracking_person_location`, and scanning networks you don't own or aren't authorized to audit is out of scope entirely

## 📥 Where to install this?

- 💻 **Your own computer** — clone the repo anywhere and run it with Python
- 🐳 **Docker** — build the image and run the self-checks in a container
- ☁️ **A server / VPS** — same Docker route, it needs no special hardware
- 📱 **Not on your phone** — the iPhone in this project is a *channel seat* (synthetic import), not an install target
- 🌐 **Live on Docker Hub** once published: `credkellar/network-snifferx:latest`

## 🧑‍💻 How to install this?

```bash
# 1️⃣ Clone 📥
git clone https://github.com/kimanicollier44-cmyk/Network-SnifferX.git
cd Network-SnifferX

# 2️⃣ Run the self-checks ✅ (no install needed — pure stdlib)
python3 main.py check            # CHECKS 21/21

# 3️⃣ Try the modes 📡
python3 main.py scan             # full sniff scan (synthetic)
python3 main.py home             # home lab connection report
python3 main.py national         # US-only scan
python3 main.py international    # per-region international scans
python3 main.py handshake        # merged WiFiAuditX handshake validation
python3 main.py council          # Gemini Pro decider + Muse advisor

# 4️⃣ Tests 🧪
pip install pytest
python3 -m pytest tests -q       # 9 passed

# 5️⃣ Docker 🐳 (optional)
docker build -t network-snifferx .
docker run --rm network-snifferx

# 6️⃣ Cover 🖼️ (optional, regenerates assets/cover.png)
pip install Pillow
python3 make_cover.py
```

## 🌍 Regions — national + international

| Code | Scope | Domain | Wi-Fi EIRP ceiling | 2.4 GHz channels |
|------|-------|--------|--------------------|------------------|
| US 🇺🇸 | national | FCC | 30 dBm | 1-11 |
| CA 🇨🇦 | international | ISED | 30 dBm | 1-11 |
| GB 🇬🇧 | international | ETSI | 20 dBm | 1-13 |
| EU 🇪🇺 | international | ETSI | 20 dBm | 1-13 |
| JP 🇯🇵 | international | JP | 20 dBm | 1-13 |
| AU 🇦🇺 | international | ACMA | 20 dBm | 1-13 |
| BR 🇧🇷 | international | ANATEL | 27 dBm | 1-13 |
| IN 🇮🇳 | international | WPC | 20 dBm | 1-13 |

## 📬 Connection channels

| Channel | Role | State |
|---------|------|-------|
| Gmail 📬 | Scan-report delivery — draft built, **never sent** by this code | `live_email_send` HOLD 🛑 |
| YouTube 🎥 | Walkthrough / findings film — planned via Google Flow Filmmaking | `live_video_generation` HOLD 🛑 |
| Apple iPhone 📱 | Mobile sniffer client — synthetic scan import from the phone seat | `live_device_pairing` HOLD 🛑 |

## 🌐 Internet connection — Gmail + YouTube sign-in

The **Internet door** (`internet_door.py`) connects Network-SnifferX to the Internet through Darion's own **Google sign-in** 🔐:

- 🔑 Sign in with Google (OAuth) outside the repo, put the access token in `GOOGLE_ACCESS_TOKEN` — the door reads it **at call time only**, never stores it, never logs it
- 📬 **Gmail check:** `GET gmail.googleapis.com/gmail/v1/users/me/profile` — read-only, confirms who is signed in
- 🎥 **YouTube check:** `GET googleapis.com/youtube/v3/channels?mine=true` — read-only, confirms the signed-in channel
- 🔕 **No token = door OFF**, zero network calls, everything else works offline as before
- 🛑 Sending mail and uploading video stay **HOLD-gated** even with the door ON
- ⚠️ Status: *live-capable, sign-in-gated / NOT verified-live* — try it with `python3 main.py internet`

## 🧠 Council — Gemini Pro thinking

```mermaid
flowchart LR
    A[📡 Sniff scan] --> B[🧠 Gemini Pro Extended Thinking<br/>DECIDER: MAP → MODEL → STRESS → DECIDE]
    B --> C{🎭 Muse advisor<br/>exactly 4 notes, tighten-only}
    C -->|PROCEED + clean| D[🔒 sha256 ledger seal]
    C -->|any rogue suspect| E[🛑 HOLD]
```

The **Gemini live door** 🚪 (`gemini_door.py`, gemini-2.5-flash, key read at call time only, no key = OFF) is *live-capable, key-gated / NOT verified-live*.

## 🎬 Google Flow

All 4 flows, plan-only (`rendered=False`, `live_calls=0`): **FlowX** 🌊 (audit workflow graph), **Workspace Studio** 🗂️ (report layout), **Flow Filmmaking** 🎬 (rogue-hunt walkthrough film for the YouTube channel), **DataX** 📊 (telemetry / heatmap data flow).

---

## 📜 Flowchart diagrams — per script (all scripts)

### `main.py` 🖥️ — CLI + self-checks

```mermaid
flowchart TD
    A[python3 main.py MODE] --> B{mode == check?}
    B -->|yes| C[run 21 self-checks ✅]
    B -->|no| D[dispatch to features.py 🎛️]
    C --> E[print CHECKS n/20, exit 0 or 1]
```

### `data.py` 🗃️ — regions, home lab, targets

```mermaid
flowchart LR
    A[data.py] --> B[🌍 8 REGIONS]
    A --> C[🏠 HOME_NETWORK + 10 devices]
    A --> D[📡 12 SCAN_TARGETS + baseline]
    A --> E[📍 wardrive readings + hardening configs]
```

### `engine.py` ⚙️ — scan, home connect, ledger

```mermaid
flowchart TD
    A[connect_home 🏠] --> B[sniff_scan 📡]
    B --> C[wifi_rogue.detect 🕵️]
    B --> D[locate_rogue 📍]
    B --> E{verdict == PROCEED?}
    E -->|yes| F[🔒 seal into sha256 ledger]
    E -->|no| G[seal nothing]
    F --> H[verify_ledger ✅]
```

### `features.py` 🎛️ — 21 CLI modes

```mermaid
flowchart LR
    A[mode name] --> B[DISPATCH table]
    B --> C[home · regions · national · international · scan]
    B --> D[handshake · beacon · rogue · triangulate · hardening · rf]
    B --> E[channels · gmail · youtube · iphone]
    B --> F[council · gemini · flow · gates · ledger]
    C --> G[print JSON 📋]
    D --> G
    E --> G
    F --> G
```

### `council.py` 🧠 — Gemini Pro decider + Muse advisor

```mermaid
flowchart TD
    A[scan result] --> B[MAP 🗺️]
    B --> C[MODEL 🧩]
    C --> D[STRESS 🧪]
    D --> E{rogue suspects?}
    E -->|yes| F[🛑 HOLD]
    E -->|findings only| G[⚠️ CONDITIONAL]
    E -->|clean| H[✅ PROCEED]
    F --> I[🎭 Muse: 4 notes, tighten-only]
    G --> I
    H --> I
```

### `channels.py` 📬 — Gmail / YouTube / iPhone

```mermaid
flowchart LR
    A[scan summary] --> B[📬 Gmail: build draft, sent=False]
    A --> C[🎥 YouTube: Flow film plan]
    A --> D[📱 iPhone: sniffer seat summary]
    B --> E[🛑 live send = HOLD]
    C --> E
    D --> E
```

### `gates.py` 🚧 — 16 HOLD gates (WiFiAuditX)

```mermaid
flowchart TD
    A[action + live?] --> B{action in HOLD_GATES?}
    B -->|unknown| C[raise ValueError ❌]
    B -->|known + live| D[🛑 HOLD]
    B -->|known + simulated| E[✅ ALLOW-SIM]
```

### `gemini_door.py` 🚪 — live Gemini door

```mermaid
flowchart TD
    A[ask prompt] --> B{GEMINI_API_KEY present<br/>at call time?}
    B -->|no| C[door OFF, live_calls=0 🔕]
    B -->|yes| D[generateContent<br/>gemini-2.5-flash 🌐]
    D --> E[text back — tighten-only use]
```

### `internet_door.py` 🌐 — Gmail + YouTube sign-in door

```mermaid
flowchart TD
    A[sign_in_check gmail / youtube] --> B{GOOGLE_ACCESS_TOKEN<br/>present at call time?}
    B -->|no| C[door OFF, live_calls=0 🔕]
    B -->|yes| D[read-only check 🌐<br/>Gmail profile / YouTube channels?mine=true]
    D --> E[connected ✅ — sends nothing, uploads nothing]
```

### `google_flow.py` 🎬 — 4 flows, plan-only

```mermaid
flowchart LR
    A[merged_plan] --> B[🌊 FlowX]
    A --> C[🗂️ Workspace Studio]
    A --> D[🎬 Flow Filmmaking]
    A --> E[📊 DataX]
    B --> F[rendered=False, live_calls=0]
    C --> F
    D --> F
    E --> F
```

### `wifi_beacon.py` 📦 — beacon TLV parser (WiFiAuditX)

```mermaid
flowchart TD
    A[frame bytes] --> B[unpack fixed fields<br/>timestamp · interval · capabilities]
    B --> C[walk TLV IEs]
    C --> D[tag 0 → SSID 🏷️]
    C --> E[tag 3 → channel 📻]
    C --> F[tag 48 → RSN security 🔐]
    D --> G[parsed beacon dict]
    E --> G
    F --> G
```

### `wifi_handshake.py` 🤝 — handshake validator (WiFiAuditX)

```mermaid
flowchart TD
    A[passphrase + SSID] --> B[PBKDF2-HMAC-SHA1<br/>4096 iterations → PMK 🔑]
    B --> C[build msgs 1-2-3-4]
    C --> D{order + replay ok?}
    D --> E{MIC matches<br/>teaching model?}
    E -->|all pass| F[✅ valid]
    E -->|any fail| G[❌ errors listed]
```

### `wifi_rogue.py` 🕵️ — rogue AP detector (WiFiAuditX)

```mermaid
flowchart TD
    A[observed AP] --> B{BSSID in baseline?}
    B -->|no, SSID matches| C[👥 evil-twin suspect · 90]
    B -->|yes| D{security downgraded?}
    D -->|yes| E[📉 downgrade · 95]
    D -->|no| F{PMF lost? / channel shifted?}
    F --> G[findings sorted by severity 📊]
```

### `wifi_triangulation.py` 📍 — rogue triangulation (WiFiAuditX)

```mermaid
flowchart TD
    A[wardrive readings<br/>CSV / JSON] --> B[WardriveStore 🗄️]
    B --> C[RSSI → distance<br/>log-distance model]
    C --> D[Gauss-Newton<br/>25 steps]
    D --> E[position x,y + mean range error 📍]
```

### `wifi_hardening.py` 🛡️ — CIS benchmark (WiFiAuditX)

```mermaid
flowchart TD
    A[router config] --> B[10 CIS-WLAN checks 📋]
    B --> C[PMF · WPA3 · no WEP/TKIP/WPS]
    B --> D[HTTPS admin · password changed · no WAN admin]
    C --> E[score 0-100 🎯]
    D --> E
```

### `wifi_rf.py` 📶 — RF amplifier model (WiFiAuditX)

```mermaid
flowchart TD
    A[requested TX power] --> B{region ceiling?<br/>FCC 30 · ETSI 20 · JP 20}
    B -->|over| C[🛑 HOLD: tx_power_over_regulatory]
    B -->|within + live| D[🛑 HOLD: live change gate]
    B -->|within + sim| E[✅ ALLOW-SIM + headroom]
```

### `sandbox_api.py` 🧫 — static sandbox chamber

```mermaid
flowchart TD
    A[sample bytes] --> B[chamber: temp dir, data only]
    B --> C[analyse statically<br/>never executed 🚫]
    C --> D[telemetry: bytes · hits · FS diff<br/>network attempts = 0]
    D --> E[verdict: ALLOW_STATIC_STUDY / HOLD_IN_CHAMBER]
```

### `honeypotx.py` 🍯 — log-only honeypot classifier

```mermaid
flowchart TD
    A[recorded trap log 🪵] --> B[class weights + regex classifiers]
    B --> C[burst bonus ⚡]
    C --> D[threat scores per IP]
    D --> E[listener_open=False<br/>access_granted=False 🔒]
```

### `make_cover.py` 🖼️ — cover generator

```mermaid
flowchart TD
    A[python3 make_cover.py] --> B[gradient + deterministic dots ✨]
    B --> C[radar rings 🎯]
    C --> D[title + lines + verdict chips]
    D --> E[assets/cover.png<br/>2736×912 🖼️]
```

---

## 🖥️ All 21 CLI modes

`home` 🏠 · `regions` 🌍 · `national` 🇺🇸 · `international` 🗺️ · `scan` 📡 · `handshake` 🤝 · `beacon` 📦 · `rogue` 🕵️ · `triangulate` 📍 · `hardening` 🛡️ · `rf` 📶 · `channels` 📬 · `gmail` ✉️ · `youtube` 🎥 · `iphone` 📱 · `council` 🧠 · `gemini` 🚪 · `flow` 🎬 · `gates` 🚧 · `ledger` 🔒 · `internet` 🌐 — plus `check` ✅.

## 🌲 Full project structure tree diagram

```text
Network-SnifferX/ 📡
├── 📄 README.md                  # this file — full spec
├── 📄 ABOUT.txt                  # exactly 350 characters
├── 🐳 Dockerfile                 # python:3.12-slim, runs the checks
├── 🖥️ main.py                    # CLI entry + 21 self-checks
├── 🎛️ features.py                # 21 CLI modes (DISPATCH)
├── ⚙️ engine.py                  # home connect, sniff scan, rogue location, ledger
├── 🗃️ data.py                    # 8 regions, synthetic home lab, 12 targets
├── 🧠 council.py                 # Gemini Pro DECIDER + Muse advisor
├── 🚪 gemini_door.py             # live Gemini door — key-gated, NOT verified-live
├── 🌐 internet_door.py           # Gmail + YouTube sign-in door — token at call time only, NOT verified-live
├── 📬 channels.py                # Gmail / YouTube / iPhone channels + 5 extra gates
├── 🚧 gates.py                   # 16 HOLD gates (merged from WiFiAuditX)
├── 🎬 google_flow.py             # 4 Google Flows, plan-only
├── 🛜 wifi_beacon.py             # ┐
├── 🤝 wifi_handshake.py          # │
├── 🕵️ wifi_rogue.py              # ├ merged WiFiAuditX stack
├── 📍 wifi_triangulation.py      # │
├── 🛡️ wifi_hardening.py          # │
├── 📶 wifi_rf.py                 # ┘
├── 🧫 sandbox_api.py             # static sandbox chamber (never executes samples)
├── 🍯 honeypotx.py               # log-only honeypot classifier (no listener)
├── 🖼️ make_cover.py              # deterministic 2736×912 cover generator
├── 🖼️ assets/
│   └── cover.png                 # 2736×912 cover (binary — uploaded separately)
└── 🧪 tests/
    └── test_network_snifferx.py  # pytest, 9 tests
```

## 🔒 HOLD gates — 21 🛑

16 from WiFiAuditX (live packet capture, deauthentication, evil-twin launch, live handshake capture, password cracking, over-regulatory TX, regulatory override, live TX changes, external RF amplifier, tracking a person's location, live wardriving, live sample detonation, live honeypot listener, live Gemini call, live video generation…) plus 5 new: `live_email_send` 📬, `live_device_pairing` 📱, `live_home_connection` 🏠, `live_national_scan` 🇺🇸, `live_international_scan` 🌍.

## ⚖️ Honesty notes

- 🧪 All networks, devices, BSSIDs and readings are **synthetic** — locally-administered addresses, documentation ranges, a synthetic grid. No real network, place or person appears in this repo, and Darion's real home LAN data is deliberately excluded.
- 🤝 The handshake MIC is a **teaching model**, labelled as such in code and output.
- 🚪 The Gemini door is **NOT verified-live**; with no key it makes zero calls.
- 🚫 Scanning networks you do not own or are not authorized to audit is out of scope — the council's first advice note, enforced by the gates.

## 🐳 Docker

```bash
docker build -t network-snifferx .
docker run --rm network-snifferx   # runs the 21 self-checks ✅
```

---

*Network-SnifferX 📡 — sniff honestly 🧭, decide carefully 🧠, seal only on PROCEED 🔒.*
