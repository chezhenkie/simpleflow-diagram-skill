#!/usr/bin/env python3
"""Compare an old and a new page and flag new literal colours or classes.

Usage: python diffcheck.py <old.html> <new.html>

Prints hashes and byte sizes, line ending counts, whether the new file is
ASCII, changed line ranges with their first lines, lines added in the new
file, new lines with literal fill or stroke colours, hex colours or classes
other than card, new element counts and the changed old ranges.
"""

import sys
import re
import hashlib
import difflib
from collections import Counter

with open(sys.argv[1], "rb") as f:
    o = f.read()
with open(sys.argv[2], "rb") as f:
    v = f.read()
print("old sha", hashlib.sha256(o).hexdigest()[:16], len(o))
print("new sha", hashlib.sha256(v).hexdigest()[:16], len(v), "CR", v.count(b"\r"), "LF", v.count(b"\n"))
ot = o.decode("utf-8").split("\n")
vt = v.decode("utf-8").split("\n")
print("new ascii only:", all(ord(c) < 127 for c in v.decode("utf-8")))
sm = difflib.SequenceMatcher(None, ot, vt, autojunk=False)
changed_old = []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        changed_old.append((i1 + 1, i2))
        print("DIFF", tag, "old lines", i1 + 1, "-", i2, "new lines", j1 + 1, "-", j2)
        print("   old first:", ot[i1][:96] if i2 > i1 else "(none)")
        print("   new first:", vt[j1][:96] if j2 > j1 else "(none)")
print("changed old line ranges:", changed_old)
old_set = set(ot)
added = [line for line in vt if line not in old_set]
print("new lines:", len(added), "max new line len:", max(len(line) for line in added))
bad = []
for line in added:
    for m in re.finditer(r'(?:fill|stroke)="([^"]+)"', line):
        val = m.group(1)
        if not (val.startswith("var(--") or val == "none"):
            bad.append(line.strip()[:80])
    if re.search(r"#[0-9A-Fa-f]{3,6}\b", line):
        bad.append(line.strip()[:80])
    if 'class="' in line and 'class="card"' not in line:
        bad.append("class? " + line.strip()[:80])
print("literal colour or new class lines:", bad)
shapes = re.findall(r"<(\w+)", "\n".join(added))
print("new element counts:", dict(Counter(shapes)))
for a, b in changed_old:
    print("range", a, b, "->", " ".join(ot[a - 1][:60].split()))
