#!/usr/bin/env python3
"""Inspect one page file and compare its shell with a template page.

Usage: python check_file.py <page.html> <template.html>

Prints byte and line ending counts, non-ASCII lines, lines over 700
characters, inline script blocks and external references, main sections and
SVG tags, colours and inline styles in main, element ids and duplicates, and
a line diff against the template.
"""

import re
import sys
import difflib

page_path, tpl_path = sys.argv[1], sys.argv[2]
with open(page_path, "rb") as f:
    b = f.read()
with open(tpl_path, "rb") as f:
    t = f.read()
print("bytes", len(b), "CR count", b.count(b"\r"), "LF count", b.count(b"\n"))
txt = b.decode("utf-8")
nonascii = [(i + 1, l) for i, l in enumerate(txt.split("\n")) if any(ord(c) > 126 or (ord(c) < 32 and c != "\t") for c in l)]
print("non-ascii lines:", len(nonascii))
for n, l in nonascii[:5]:
    print("  ", n, repr(l[:80]))
long_lines = [(i + 1, len(l)) for i, l in enumerate(txt.split("\n")) if len(l) > 700]
print("lines > 700 chars:", long_lines)
print("inline <script> blocks:", len(re.findall(r"<script>", txt)))
print("script src / link / @import / http:", bool(re.search(r"<script[^>]+src=|<link\b|@import|https?://", txt)))
body = txt[txt.find("<main>"):txt.find("</main>")]
print("sections:", body.count("<section>"), "h1:", len(re.findall(r"<h1\b", body)), "sub:", body.count('class="sub"'), "footer:", len(re.findall(r"<footer", body)))
svgs = re.findall(r"<svg\b[^>]*>", body)
for s in svgs:
    print("  svg tag attrs:", re.sub(r'aria-label="[^"]*"', 'aria-label="..."', s)[:120])
print("map svgs with width/height attrs:", [s for s in svgs if 'viewBox="0 0 1720' in s and re.search(r"\s(width|height)=", s)])
hexes = re.findall(r"#[0-9A-Fa-f]{3,8}\b", body)
print("hex colours in main:", hexes[:10])
print("rgb() in main:", len(re.findall(r"rgba?\(", body)))
print("fill/stroke literals not var/url/none:")
for m in re.finditer(r'(?:fill|stroke)="([^"]+)"', body):
    v = m.group(1)
    if not (v.startswith("var(--") or v.startswith("url(#") or v == "none"):
        print("  ", v)
styles = re.findall(r'style="([^"]+)"', body)
print("inline styles in main:", sorted(set(styles)))
ids = re.findall(r'\bid="([^"]+)"', body)
print("ids in main:", ids, "dups:", [i for i in set(ids) if ids.count(i) > 1])
tl = t.decode("utf-8").replace("\r\n", "\n").split("\n")
pl = txt.split("\n")
sm = difflib.SequenceMatcher(None, tl, pl, autojunk=False)
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != "equal":
        print("DIFF", tag, "tpl", i1 + 1, i2, "page", j1 + 1, j2, "|", (tl[i1:i2][:2] if i2 - i1 else ""), "->", (pl[j1:j2][:2] if j2 - j1 else ""))
