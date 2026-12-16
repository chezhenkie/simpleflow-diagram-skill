#!/usr/bin/env python3
"""Report side label centering in tag boxes and connector geometry.

Usage: python check_tags.py <measure.json>

Reads the JSON written by measure.js and prints, for each SVG, the left and
right padding of each side label inside its 26-unit tag box (flagging values
outside 11 to 14) and the connector elements with their coordinates.
"""

import json
import sys

with open(sys.argv[1], encoding="utf-8") as f:
    d = json.load(f)
indices = sorted({b["svg"] for b in d["boxes"]} | {t["svg"] for t in d["texts"]})
for si in indices:
    boxes = [b for b in d["boxes"] if b["svg"] == si and b["cls"] == "tag"]
    sides = [t for t in d["texts"] if t["svg"] == si and t["cls"] == "side"]
    print("svg", si)
    for t in sides:
        cand = [b for b in boxes if b["h"] == 26 and t["bx"] >= b["x"] - 1 and t["bx"] < b["x"] + b["w"] and t["by"] >= b["y"] - 2 and t["by"] < b["y"] + b["h"]]
        if not cand:
            print("  NO TAG for", t["text"])
            continue
        b = cand[0]
        left = t["bx"] - b["x"]
        right = (b["x"] + b["w"]) - (t["bx"] + t["bw"])
        flag = "" if (11 <= left <= 14 and 11 <= right <= 14) else "  <-- ADJUST"
        print(f"  {t['text']!r:28s} box x={b['x']:.0f} w={b['w']:.0f} left={left:.1f} right={right:.1f}{flag}")
for si in indices:
    print()
    print("connectors svg%d:" % si)
    for c in d["connectors"]:
        if c["svg"] == si:
            print(" ", c["cls"], c["tag"], c["d"] or (c["x1"], c["y1"], c["x2"], c["y2"]), c["marker"])
