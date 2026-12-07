#!/usr/bin/env python3
"""Network-SnifferX cover: deterministic 2736x912 PNG.

Radar rings around a home hub, sweeping national + international
regions. Regenerate: python3 make_cover.py
"""
import hashlib
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 2736, 912
img = Image.new("RGB", (W, H), (5, 10, 18))
d = ImageDraw.Draw(img, "RGBA")
for x in range(0, W, 8):
    t = x / W
    d.line([(x, 0), (x, H)], fill=(5 + int(10 * t), 10 + int(16 * t), 18 + int(34 * t)))
for i in range(90):  # deterministic sniff dots
    h = hashlib.sha256(f"nsx-dot-{i}".encode()).digest()
    cx, cy, r = h[0] * 10 % W, h[1] * 3 % H, 3 + h[2] % 9
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(90, 200, 250, 110), width=2)
# radar rings on the right
cx, cy = 2290, 456
for r, col in [(400, (36, 150, 237)), (305, (46, 180, 113)), (215, (255, 190, 90)), (125, (230, 90, 90))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=10)
d.ellipse([cx - 16, cy - 16, cx + 16, cy + 16], fill=(255, 255, 255))
try:
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 138)
    mid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
except Exception:
    big = mid = small = ImageFont.load_default()
d.text((90, 70), "NETWORK-SNIFFERX", font=big, fill=(255, 255, 255))
d.text((90, 235), "National + International Network Sniff-Audit Bot", font=mid, fill=(140, 200, 255))
lines = [
    "HOME — synthetic home lab connect, 10 devices",
    "SCAN — 12 synthetic targets, 8 regions, WiFiAuditX merged",
    "CHANNELS — Gmail reports - YouTube films - iPhone scout",
    "COUNCIL — Gemini Pro thinking decides, Muse tightens only",
]
for i, line in enumerate(lines):
    d.text((90, 365 + i * 62), line, font=small, fill=(225, 233, 246))
for i, (label, col) in enumerate([("PROCEED", (46, 160, 90)), ("CONDITIONAL", (200, 150, 40)), ("HOLD", (190, 60, 60))]):
    x = 90 + i * 540
    d.rounded_rectangle([x, 655, x + 480, 743], radius=26, fill=col)
    d.text((x + 32, 679), label, font=small, fill=(255, 255, 255))
d.text((90, 800), "21 HOLD gates - sha256-sealed ledger - live calls = 0", font=small, fill=(170, 185, 205))
out = os.path.join(HERE, "assets", "cover.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out)
print(out, img.size)
