#!/usr/bin/env python3
"""Report box fit, text overlaps and label positions from measure.js JSON.

Usage: python analyze.py <measure.json> [svg-index]

Prints titles and labels with a right margin under 14 units or tight fits,
every overlapping text pair, and caption and side label positions for one
SVG. The default SVG index is 0.
"""

import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    d = json.load(f)
S = int(sys.argv[2]) if len(sys.argv) > 2 else 0
boxes = [b for b in d["boxes"] if b["svg"] == S]
texts = [t for t in d["texts"] if t["svg"] == S]
if S == 0:
    rooms = [b for b in boxes if b["w"] >= 130 and (b["h"] >= 60 or b["cls"] == "focus") and not (b["x"] == 36 and b["y"] == 34)]
else:
    rooms = [b for b in boxes if b["w"] >= 200 and b["h"] >= 30]
print("ROOM FIT CHECK (margin < 14 or titles) svg", S)
for b in rooms:
    bx, by, bw, bh = b["x"], b["y"], b["w"], b["h"]
    inside = [t for t in texts if t["bx"] >= bx - 1 and t["bx"] < bx + bw and t["by"] >= by - 2 and t["by"] < by + bh]
    for t in inside:
        right = t["bx"] + t["bw"]
        margin = (bx + bw) - right
        if margin < 14 or t["cls"] == "t":
            flag = "  <-- TIGHT" if margin < 10 else ("  <-- tight" if margin < 14 else "")
            print(f"{t['cls']:4s} box({bx:.0f},{by:.0f},{bw:.0f}x{bh:.0f}) '{t['text'][:46]}' right={right:.1f} boxRight={bx+bw:.0f} margin={margin:.1f}{flag}")
print()
print("TEXT-TEXT OVERLAPS svg", S)
for i in range(len(texts)):
    for j in range(i + 1, len(texts)):
        a, b = texts[i], texts[j]
        ox = min(a["bx"] + a["bw"], b["bx"] + b["bw"]) - max(a["bx"], b["bx"])
        oy = min(a["by"] + a["bh"], b["by"] + b["bh"]) - max(a["by"], b["by"])
        if ox > 1 and oy > 1:
            print(f"  '{a['text'][:40]}' @({a['bx']:.0f},{a['by']:.0f})-({a['bx']+a['bw']:.0f},{a['by']+a['bh']:.0f}) vs '{b['text'][:40]}' @({b['bx']:.0f},{b['by']:.0f})-({b['bx']+b['bw']:.0f},{b['by']+b['bh']:.0f}) ox={ox:.1f} oy={oy:.1f}")
print()
print("CAPTION / SIDE positions svg", S)
for t in texts:
    if t["cls"] in ("cap", "side"):
        print(f"  {t['cls']:4s} ({t['bx']:.0f},{t['by']:.0f})-({t['bx']+t['bw']:.0f},{t['by']+t['bh']:.0f}) '{t['text']}'")
