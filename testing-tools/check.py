import json, os, re, shutil, subprocess, sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

VERBOSE = "-v" in sys.argv
fails = []
count = 0


def check(ok, label):
    global count
    count += 1
    if not ok:
        fails.append(label)
        print("FAIL " + label)
    elif VERBOSE:
        print("PASS " + label)


def read(name):
    return open(name, "rb").read()


def text(name):
    return read(name).decode("ascii")


def hexes(s):
    return {m.lower() for m in re.findall(r"#[0-9a-fA-F]{6}\b", s)}


def one_hex(css, name):
    m = re.search(r"--" + re.escape(name) + r"\s*:\s*(#[0-9a-fA-F]{6})", css)
    return m.group(1).lower() if m else None


files = ["README.md", "agent-skill/SKILL.md", "agent-skill/template.html",
         "agent-skill/demo.html", "agent-skill/index.html", "docs/index.html",
         "docs/demo.html", "docs/SKILL.html", "docs/style-manual.html",
         "docs/context-performance-report.html", "docs/context-performance-report.md",
         "docs/color-vision-audit-comparison.html",
         "docs/sample-one-diagram.html",
         "docs/sample-build-release.html", "docs/sample-topology.html",
         "docs/freeform-maps.html", "docs/back-button-fix.html",
         "docs/beluga-deep-v2.html",
         "CHANGELOG.md", "LICENSE",
         "agent-skill/style-manual.md", "agent-skill/freeform-maps.md",
         "testing-tools/check.py",
         "testing-tools/validate.py", "testing-tools/harness.js",
         "testing-tools/README.md",
         "testing-tools/helpers/analyze.py",
         "testing-tools/helpers/check_file.py",
         "testing-tools/helpers/check_tags.py",
         "testing-tools/helpers/diffcheck.py",
         "testing-tools/helpers/measure.js"]
for f in files:
    b = read(f)
    check(all(x <= 126 and (x >= 32 or x in (9, 10)) for x in b), f + " ascii")
    check(b"\r" not in b, f + " lf only")

check(not os.path.exists("agent-skill/palettes.html"), "palette sheet removed")

demo = text("agent-skill/demo.html")
tpl = text("agent-skill/template.html")
idx = text("agent-skill/index.html")
skill = text("agent-skill/SKILL.md")
man = text("agent-skill/style-manual.md")
cl = text("CHANGELOG.md")
rd = text("README.md")
fm = text("agent-skill/freeform-maps.md")
topo = text("docs/sample-topology.html")
pages = text("docs/demo.html")

# Page structure
check(demo.count("<h1") == 1, "demo one h1")
check(demo.count('<p class="sub">') == 1, "demo one sub")
check(demo.count("<footer") == 1 and "<footer></footer>" in demo, "demo empty footer line")
check(pages == demo, "pages demo matches demo")
check(re.search(r'<html lang="en">', demo[:200]) is not None, "demo initial html element")
check(len(re.findall(r"<section>", demo)) == 1, "demo one bare section")
check(not re.search(r"<section[^>]+>", demo), "no section attributes")
check('<span class="meta">' not in demo, "no palette meta labels")

# Top bar markup
tb_m = re.search(r'<div id="tb".*?\n</div>', demo, re.S)
tb = tb_m.group(0) if tb_m else ""
check(bool(tb), "demo top bar")
order = [tb.find(x) for x in ('id="back"', 'id="mode"', 'id="theme-btn"', 'id="print"',
                              'id="brightness"', 'id="adjust-btn"')]
check(all(v >= 0 for v in order) and order == sorted(order),
      "bar order back, mode, theme, print row, brightness, adjust")
check(re.search(r'<button class="tb-btn back" id="back"[^>]*disabled[^>]*aria-label="Go back"', tb) is not None,
      "back control starts disabled")
check(re.search(r'<button class="toggle on" id="mode"[^>]*role="switch"[^>]*aria-checked="true"', tb) is not None,
      "mode switch")
check(re.search(r'<button class="tb-btn fold" id="theme-btn"[^>]*aria-expanded="false"'
                r'[^>]*aria-haspopup="true"[^>]*aria-controls="theme-menu"', tb) is not None,
      "theme foldout button")
check(re.search(r'<div class="menu" id="theme-menu" role="menu" aria-label="Theme">', tb) is not None,
      "theme menu shell")
check(re.search(r'<button id="print" type="button" role="menuitemradio" aria-checked="false"'
                r' data-mode="light" data-name="print" title="Print friendly">', tb) is not None,
      "print friendly row")
check(re.search(r'<div class="menu-sep" role="separator"></div>', tb) is not None,
      "menu separator in the markup")
check(re.search(r'<button class="tb-btn fold" id="adjust-btn"[^>]*aria-expanded="false"'
                r'[^>]*aria-haspopup="true"[^>]*aria-controls="adjust-panel"', tb) is not None,
      "adjust foldout button")
check(re.search(r'<div class="slider-panel" id="adjust-panel" role="group"'
                r' aria-label="Saturation, boldness and size">', tb) is not None,
      "adjust panel shell")
for bid in ("back", "mode"):
    m = re.search(r'<button[^>]*id="%s"[^>]*>' % bid, tb)
    tag = m.group(0) if m else ""
    check('aria-label="' in tag and 'title="' in tag, "bar label " + bid)
for bid in ("theme-btn", "adjust-btn"):
    m = re.search(r'<button[^>]*id="%s"[^>]*>' % bid, tb)
    tag = m.group(0) if m else ""
    check('title="' in tag, "bar title " + bid)
check(tb.count("<svg") == 8 and len(re.findall(r'<svg[^>]*aria-hidden="true"', tb)) == 7,
      "bar eight icons with the print icon inside its hidden gutter")
check('stroke-width="1.4"' in tb and '<path d="M20 12H5M11 6l-6 6 6 6"/>' in tb,
      "back thin left arrow")
check(">theme</button>" in tb and ">adjust</button>" in tb, "foldout button text")
theme_btns = re.findall(r'<button class="tb-btn fold".*?</button>', tb, re.S)
check(len(theme_btns) == 2 and all("<svg" not in b for b in theme_btns), "no icons in foldout buttons")
check(re.sub(r"<[^>]+>", "", tb).split() == ["go", "back", "theme", "print", "friendly", "0",
                                             "adjust", "sat", "0", "bold", "400", "size", "16.00"],
      "bar visible text")
check(tb.count('role="menuitemradio"') == 1 and tb.count('data-name="print"') == 1,
      "static print row in the menu")
for sid in ("brightness", "saturation"):
    m = re.search(r'<input[^>]*id="%s"[^>]*>' % sid, tb)
    tag = m.group(0) if m else ""
    check('type="range"' in tag and 'min="-3"' in tag and 'max="3"' in tag
          and 'step="1"' in tag and 'value="0"' in tag and 'aria-label="' in tag,
          "slider " + sid)
check('id="mock-weight"' in tb and 'min="200" max="700" step="10" value="400"' in tb
      and 'id="mock-size"' in tb and 'min="12.25" max="20" step="0.25" value="16"' in tb,
      "adjust slider ranges")
check('id="mock-weight-val"' in tb and '>400</output>' in tb
      and 'id="mock-size-val"' in tb and '>16.00</output>' in tb, "adjust readouts")
check(tb.find('id="theme-btn"') < tb.find('id="print"') < tb.find('id="brightness"')
      and tb.find('id="brightness"') < tb.find('id="adjust-btn"'), "controls in order")
check(tb.count('class="sl"') == 4 and tb.count('class="v"') == 4, "four sliders with readouts")

# Bar and menu CSS
check(re.search(r"#tb\s*\{[^}]*position:\s*fixed", demo) is not None, "bar fixed")
check(re.search(r"#tb\s*\{[^}]*height:\s*24px", demo) is not None, "bar 24 px")
check(re.search(r"#tb\s*\{[^}]*justify-content:\s*flex-end", demo) is not None, "bar right aligned")
check(re.search(r"#tb\s*\{[^}]*font:\s*10px/1 var\(--font-ui\)", demo) is not None, "bar 10 px Geist font")
check(re.search(r"#tb\s*\{[^}]*background:\s*var\(--page-bg\)", demo) is not None,
      "bar page background")
tb_css = re.search(r"#tb\s*\{.*?\}", demo, re.S).group(0)
check("border-bottom" not in tb_css, "bar no divider")
check(re.search(r"#tb\s*\{[^}]*padding:\s*0 28px", demo) is not None, "bar inset")
check("@media (max-width: 780px)" in demo and "flex-wrap: wrap" in demo,
      "bar wraps on a narrow screen")
check(".brk { display: none; }" in demo and "#tb .brk { display: block" in demo
      and "#tb .tb-btn span { display: none; }" in demo, "bar sliders start a second row")
check(re.search(r"\.tb-btn\s*\{[^}]*height:\s*21px", demo) is not None
      and re.search(r"\.tb-btn\s*\{[^}]*padding:\s*0 8px", demo) is not None
      and re.search(r"\.tb-btn\s*\{[^}]*gap:\s*4px", demo) is not None
      and re.search(r"\.tb-btn\s*\{[^}]*font-size:\s*11px;\s*font-weight:\s*600", demo) is not None,
      "bar button size and type")
check(re.search(r"\.tb-btn:disabled\s*\{\s*opacity:\s*0\.4;\s*cursor:\s*default;\s*\}", demo) is not None,
      "back greys out when disabled")
check(re.search(r"\.tb-btn\.back\s*\{\s*font-weight:\s*300;", demo) is not None,
      "back thin lettering")
check(re.search(r"\.tb-btn\.back\s*\{[^}]*margin-right:\s*auto", demo) is not None,
      "back sits at the left end")
check(re.search(r"\.tb-btn\.fold\s*\{\s*min-width:\s*74px;\s*\}", demo) is not None,
      "foldout buttons 74 px wide")
check(re.search(r"\.tb-btn\.fold::after\s*\{[^}]*border-top:\s*4px solid currentColor", demo)
      is not None, "foldout button caret")
check(re.search(r"\.menu\s*\{[^}]*position:\s*absolute", demo) is not None, "menu overlay")
check(re.search(r"\.menu\s*\{[^}]*top:\s*23px", demo) is not None, "menu below bar")
check(re.search(r"\.menu\.open\s*\{\s*display:\s*flex;\s*\}", demo) is not None, "menu open state")
check(re.search(r"\.menu button\s*\{[^}]*height:\s*18px", demo) is not None
      and re.search(r"\.menu button\s*\{[^}]*gap:\s*6px", demo) is not None,
      "menu row size and icon gap")
check(".menu .menu-sep { height: 1px; margin: 3px 0; background: var(--tb-line); }" in demo,
      "menu separators")
check(".menu-ico { display: inline-flex; align-items: center; justify-content: center; width: 13px; height: 13px; flex: none; }" in demo,
      "menu icon gutter")
check(re.search(r'\.menu button\[aria-checked="true"\]\s*\{[^}]*background:\s*var\(--accent\)', demo)
      is not None, "menu selected uses accent")
check(re.search(r'(?<!html\[data-theme="dark"\] )\.menu button:hover:not\(\[aria-checked="true"\]\),\s*'
                r'(?<!html\[data-theme="dark"\] )\.menu button:focus-visible:not\(\[aria-checked="true"\]\)\s*'
                r'\{[^}]*background:\s*color-mix\(in srgb,\s*var\(--accent\) 20%,\s*var\(--page-bg\)\)'
                r'[^}]*color:\s*var\(--page-ink\)', demo) is not None
      and '.menu button:hover, .menu button:focus-visible' not in demo
      and 'html[data-theme="dark"] .menu button:hover' not in demo,
      "menu hover takes the accent tint in both modes")
check(re.search(r"\.toggle\s*\{[^}]*width:\s*44px;[^}]*height:\s*20px", demo) is not None,
      "mode switch 44 x 20")
check(re.search(r"\.toggle-thumb\s*\{[^}]*width:\s*16px;[^}]*height:\s*16px", demo) is not None,
      "mode thumb 16 x 16")
check(".toggle .ico-l { left: 7px;" in demo and ".toggle .ico-r { right: 8px;" in demo,
      "switch icons centered")
check(re.search(r"\.sl input\[type=range\]\s*\{[^}]*width:\s*48px", demo) is not None,
      "slider 48 px track")
check(re.search(r"\.sl input\[type=range\]::-webkit-slider-thumb\s*\{[^}]*width:\s*16px", demo) is not None,
      "slider 16 px thumb")
check(re.search(r"\.slider-panel\s*\{[^}]*width:\s*366px", demo) is not None
      and ".slider-panel.open { display: flex; }" in demo, "adjust panel 366 px")
check(re.search(r"\.slider-panel label\s*\{[^}]*width:\s*42px", demo) is not None
      and re.search(r"\.slider-panel \.sl \.v\s*\{[^}]*min-width:\s*48px", demo) is not None,
      "adjust panel labels and readouts")
check("position: fixed; top: 62px; right: 10px; left: auto;" in demo,
      "flyouts fixed below the bar on mobile")
check(not re.search(r'<svg\b[^>]*\s(?:width|height)="', demo), "no fixed svg size")
check(re.search(r"h2\s*\{[^}]*font-family:\s*var\(--font-mono\)[^}]*font-weight:\s*var\(--mock-weight-strong\)[^}]*border-bottom:\s*2px solid var\(--accent\)", demo, re.S)
      is not None, "h2 title uses Geist Mono and accent rule")

# Fonts and typography
check(demo.count("@font-face") == 2 and demo.count("data:font/woff2;base64,") == 2,
      "two embedded font faces")
check('font-family: "Geist";' in demo and 'font-family: "Geist Mono";' in demo
      and demo.count("font-weight: 100 900") == 2 and demo.count("font-display: swap") == 2,
      "Geist and Geist Mono variable faces")
check('<!-- Geist and Geist Mono fonts: Copyright 2026 The Geist Project Authors (https://github.com/vercel/geist-font), SIL Open Font License 1.1 (https://openfontlicense.org). -->' in demo,
      "concise font notice after the title")
check('--font-ui: "Geist", ui-sans-serif, system-ui, sans-serif;' in demo
      and '--font-mono: "Geist Mono", ui-monospace, SFMono-Regular, "Roboto Mono", Menlo, Consolas, monospace;' in demo,
      "Geist stacks")
check('font: 15px/1.45' not in demo and "Segoe UI" not in demo and "Cascadia Mono" not in demo,
      "OS UI and console stacks replaced")
check("font-family: var(--font-ui);" in demo and "font-size: calc(15px * var(--mock-scale));" in demo
      and "font-weight: var(--mock-weight);" in demo, "body uses Geist and typography vars")
check("svg { display: block; width: 100%; height: auto; }" in demo
      and ".t { fill: var(--ink); font-size: calc(14.5px * var(--mock-scale)); font-weight: var(--mock-weight-strong); }" in demo
      and ".d { fill: var(--muted); font-size: calc(12.5px * var(--mock-scale)); }" in demo
      and ".cap { fill: var(--muted); font-size: calc(11.5px * var(--mock-scale)); }" in demo
      and ".side { fill: var(--muted); font-size: calc(11.5px * var(--mock-scale)); }" in demo,
      "flow diagram text scales with the typography vars")
check('html[data-layout="freeform"] svg { font-weight: 400; }' in demo
      and 'html[data-layout="freeform"] .t { font-size: 14.5px; font-weight: 600; }' in demo
      and 'html[data-layout="freeform"] .d { font-size: 12.5px; }' in demo
      and 'html[data-layout="freeform"] .cap { font-size: 11.5px; }' in demo
      and 'html[data-layout="freeform"] .side { font-size: 11.5px; }' in demo,
      "freeform layout keeps the map canvas text fixed")
check('<html lang="en" data-layout="freeform">' in topo
      and '<html lang="en" data-layout="freeform">' in text("docs/beluga-deep-v2.html")
      and '<html lang="en" data-layout="freeform">' not in demo, "map samples mark the freeform layout")
check("--mock-weight: 400;" in demo and "--mock-weight-strong: 600;" in demo and "--mock-scale: 1;" in demo,
      "typography defaults")

# Print rules: layout-only for every theme, print friendly is a normal light theme.
ps = demo.find("@media print {")
pe = demo.find("</style>", ps)
pblock = demo[ps:pe] if ps >= 0 and pe > ps else ""
check("#tb { display: none; }" in pblock, "print hides bar")
check("@page { margin: 12mm; }" in pblock, "print page margin")
check("main { max-width: none; padding: 0; }" in pblock, "print removes the wrap width")
check("section { break-inside: avoid; }" in pblock, "print break rule")
check("print-color-adjust" not in demo, "no forced print color adjust")
check("--print-bg" not in demo and "--print-ink" not in demo and "--print-muted" not in demo
      and "--print-line" not in demo and "data-print" not in demo, "no print palette or state")
check(not re.search(r"#[0-9a-fA-F]{3,6}", pblock), "print block has no literal colors")
check("color-scheme" not in pblock and "background" not in pblock and "color:" not in pblock,
      "print block leaves colors alone")

# Theme table
scripts = re.findall(r"<script>(.*?)</script>", demo, re.S)
check(len(scripts) == 2, "two inline scripts")
script = scripts[1] if len(scripts) == 2 else ""
i = script.find("var THEMES")
start = script.find("{", i)
depth = 0
end = -1
for pos in range(start, len(script)):
    if script[pos] == "{":
        depth += 1
    elif script[pos] == "}":
        depth -= 1
        if depth == 0:
            end = pos + 1
            break
raw = script[start:end] if i >= 0 and end > 0 else ""
check(bool(raw), "theme table present")
themes = {}
if raw:
    j = re.sub(r"(?<=[{,\s])([a-z][a-z0-9]*)\s*:", r'"\1":', raw).replace("'", '"')
    try:
        themes = json.loads(j)
    except Exception:
        themes = {}
check(set(themes) == {"dark", "light"}, "theme table has two modes")
DARK = ["harbor", "github", "solarized", "oledblack", "ayu"]
LIGHT = ["vercel", "tokyonight", "cursor", "orng", "print"]
check(list(themes.get("dark", {})) == DARK, "five dark themes in order")
check(list(themes.get("light", {})) == LIGHT, "five light themes in order")
for mode in ("dark", "light"):
    for name, t in themes.get(mode, {}).items():
        check(sorted(t) == ["accent", "bg", "card", "ink", "line", "muted"],
              "%s %s six tokens" % (mode, name))
        check(all(re.match(r"^#[0-9A-F]{6}$", v) for v in t.values()),
              "%s %s uppercase hex" % (mode, name))
check(themes.get("light", {}).get("print") == {"bg": "#FFFFFF", "card": "#FFFFFF", "ink": "#000000",
      "muted": "#333333", "line": "#9A9A9A", "accent": "#000000"}, "print theme fixed light values")

# Default token blocks match the first theme of each mode
root_css = re.search(r":root\s*\{(.*?)\}", demo, re.S).group(1)
dark_css = re.search(r'html\[data-theme="dark"\]\s*\{(.*?)\}', demo, re.S).group(1)
cur = themes.get("light", {}).get("vercel", {})
harb = themes.get("dark", {}).get("harbor", {})
for key, var in (("bg", "page-bg"), ("card", "card"), ("ink", "ink"),
                 ("muted", "muted"), ("line", "line"), ("accent", "accent")):
    check(one_hex(root_css, var) == cur.get(key, "").lower(), "vercel default " + var)
    check(one_hex(dark_css, var) == harb.get(key, "").lower(), "harbor default " + var)
check(one_hex(root_css, "thumb") == "#cbcbcb" and one_hex(root_css, "thumb-line") == "#888888",
      "light thumb tokens")
check(one_hex(dark_css, "thumb") == "#2e2e2e" and one_hex(dark_css, "thumb-line") == "#777777",
      "dark thumb tokens")
check(re.search(r'<meta name="color-scheme" content="light dark">\n'
                r'<meta name="darkreader-lock" content="">', demo.split("<style>")[0]) is not None,
      "forced-dark opt-out metas in static head")
check("color-scheme: only light;" in root_css and "color-scheme: only dark;" in dark_css
      and "color-scheme: light;" not in root_css and "color-scheme: dark;" not in dark_css,
      "color-scheme only pins the selected scheme")
check("--mint" not in demo and "--page-mint" not in demo, "no mint token")
check(".diagram" not in demo, "no per-section palette class")
check(not re.search(r'\.d\d\s*\{', demo), "no palette slot rules")

# Scripts and assets
demo_plain = re.sub(r"<!--.*?-->", "", demo, flags=re.S)
check(not re.search(r'<script[^>]+src=|<link\b|@import|https?://', demo_plain), "no external assets")
check("localStorage" not in demo and "sessionStorage" not in demo, "no storage")
check("setAttribute('data-theme'" in scripts[0] and "--mock-weight" in scripts[0]
      and "--mock-scale" in scripts[0], "head boot sets theme and typography")
check('meta[name="color-scheme"]' in scripts[0]
      and "meta.setAttribute('content', scheme)" in scripts[0],
      "boot syncs the color-scheme meta")
check('var colorMeta = document.querySelector(\'meta[name="color-scheme"]\');' in script
      and "colorMeta.setAttribute('content', mode)" in script,
      "theme apply syncs the color-scheme meta")
check("var ThemeEngine" in script and "var LinkState" in script and "var MenuBar" in script,
      "render, link and bar scripts present")
for fn in ("function apply", "function adjustColor", "function inkOn", "function parseWeight",
           "function parseSize", "function readParams", "function pickQuery", "function syncLinks",
           "function syncUrl", "function init", "function buildMenu", "function syncMenus",
           "function closeMenus", "function closeAdjust", "function toggleMenu", "function menuKey",
           "function setMode", "function setTheme", "function setValues", "function isManual"):
    check(fn in script, "bar script has " + fn[9:])
check("--pick-ink" in script and "inkOn(adjustColor(theme.accent, b, s))" in script, "menu pick ink derived")
check("0.179" in script, "accent ink contrast threshold")
check("Math.max(-3, Math.min(3" in script and "parseInt(el.value, 10)" in script, "slider steps clamped")
check("step * 0.08" in script and "step * 0.15" in script, "slider step factors")
check(script.count("addEventListener('input'") == 4, "four sliders wired")
check("setAttribute('data-mode', mode)" in script and "setAttribute('data-name', name)" in script,
      "menu rows carry mode and name")
check("state.bold !== 400 || state.size !== 16" in script, "typography syncs the history entry")
check("'&bold=' + state.bold + '&size=' + state.size" in script, "links carry bold and size")
check("'--thumb': THUMB[mode].bg" in script and "'#2E2E2E'" in script and "'#CBCBCB'" in script,
      "one switch thumb pair per mode")
check("function menuKey" in script and "ArrowDown" in script and "Home" in script,
      "menu arrow keys")
check("prefers-reduced-motion" in demo, "reduced motion rule")
check("outline-offset: 1px" in demo, "focus ring inside the viewport")
check("menuitemradio" in script, "menu rows are menuitemradio")
check("prefers-color-scheme" in scripts[0] and "prefers-color-scheme" in script, "os preference read")
check("if (!manual)" in script, "os follow until manual")
check("setTheme('light', 'print')" in script, "print friendly row selects the print theme")
check("a.setAttribute('href', path + pickQuery(state) + '&via=1' + hash)" in script,
      "links carry the arrival marker")
check("pickQuery(state) + via + window.location.hash" in script
      and "/[?&]via=1\\b/.test(window.location.search)" in script,
      "history entry keeps the arrival marker")
check("var nav = window.navigation" in script and "nav.canGoBack" in script,
      "back reads the navigation api")
check("window.location.protocol === 'file:'" in script
      and "window.history.length > 1" in script,
      "back keeps the marker for local files")
check("window.history.back()" in script
      and "addEventListener('pageshow'" in script,
      "back calls browser history and rechecks when shown")

# Template
check(tpl.count("<h1") == 1 and tpl.count('<p class="sub">') == 1
      and tpl.count("<footer></footer>") == 1, "template page copy slots and footer line")
tpl_plain = re.sub(r"<script>.*?</script>", "", tpl, flags=re.S)
check("<section" not in tpl and tpl_plain.count("<svg") == 8, "template no diagrams")
check("Diagram slot:" in tpl, "template diagram slot")
check(re.search(r'<div id="tb".*?\n</div>', tpl, re.S).group(0) == tb,
      "template bar matches demo")
check(re.findall(r"<script>(.*?)</script>", tpl, re.S) == scripts, "template scripts match demo")
check(re.search(r"<style>(.*?)</style>", tpl, re.S).group(1)
      == re.search(r"<style>(.*?)</style>", demo, re.S).group(1), "template styles match demo")
check(not re.search(r'<script[^>]+src=|<link\b|@import|https?://',
                     re.sub(r"<!--.*?-->", "", tpl, flags=re.S)), "template no external assets")

# Index shell: same bar, tokens and scripts, plus link cards and a documents table.
istyles = re.findall(r"<style>(.*?)</style>", idx, re.S)
check(len(istyles) == 2, "index two style blocks")
check(bool(istyles) and istyles[0] == re.search(r"<style>(.*?)</style>", demo, re.S).group(1),
      "index shared style matches demo")
check(len(istyles) == 2 and all(k in istyles[1] for k in (".grid {", ".entry {", ".glyph {", ".docs {")),
      "index grid, entry, glyph and docs styles")
check(".sub { font-size: calc(15px * var(--mock-scale)); line-height: 1.5; }" in istyles[1],
      "index subtitle larger than the page subtitle")
check(".name { font-size: calc(16px * var(--mock-scale)); font-weight: var(--mock-weight-strong); }" in istyles[1]
      and "font-size: calc(13.5px * var(--mock-scale));" in istyles[1],
      "index cards and document tables follow the typography vars")
check("table-layout: fixed" in istyles[1] and "width: 32%" in istyles[1],
      "index document columns fixed and shared")
check(re.search(r'<div id="tb".*?\n</div>', idx, re.S).group(0) == tb,
      "index bar matches demo")
check(re.findall(r"<script>(.*?)</script>", idx, re.S) == scripts, "index scripts match demo")
check(idx.count("<h1") == 1 and idx.count('<p class="sub">') == 1
      and idx.count("<footer></footer>") == 1, "index page copy slots and footer line")
check("Index copy:" in idx and "Entry:" in idx and "Documents:" in idx, "index marked slots")
check(idx.count('<nav class="grid" aria-label="group label">') == 1, "index one example group")
check(idx.count('class="entry"') == 1 and idx.count('class="glyph"') == 1, "index one example entry")
check(idx.count('class="hot"') == 1, "index one accent glyph path")
check('href="first-page.html"' in idx and 'href="notes.md"' in idx, "index example links")
idxc = re.sub(r"<!--.*?-->", "", idx, flags=re.S)
check(idxc.count("<section") == 2 and 'aria-labelledby="group-label"' in idxc
      and 'aria-labelledby="documents"' in idx, "index two sections")
check("note" not in idx.split("<body>")[1].split("</main>")[0].replace("notes.md", ""),
      "index no note labels")
check(idxc.count('class="docs"') == 1 and ">Document<" in idxc and ">Covers<" in idxc,
      "index documents table")
check("localStorage" not in idx and "sessionStorage" not in idx, "index no storage")
check(not hexes(idx.split("<body>")[1].split("</main>")[0]), "no hex colors in index body markup")
glyph = re.search(r'<svg class="glyph".*?</svg>', idx, re.S)
check(glyph is not None, "index glyph present")
if glyph:
    try:
        ET.fromstring(glyph.group(0))
        check(True, "index glyph parses")
    except Exception:
        check(False, "index glyph parses")
check(not re.search(r'<script[^>]+src=|<link\b|@import|https?://',
                     re.sub(r"<!--.*?-->", "", idx, flags=re.S)), "index no external assets")
for fn in ("function readParams", "function pickQuery", "function syncLinks"):
    check(fn in script, "bar script has " + fn[9:])
check("window.location.search" in script and "/[?&]mode=(dark|light)\\b/" in scripts[0],
      "mode read from the link before paint")
check(script.index("var params = LinkState.readParams()") < script.index("MenuBar.init("),
      "params read before the menu bar initializes")
check("'?mode=' + (state.mode === 'dark' ? 'dark' : 'light')" in script
      and "'&dark=' + state.dark" in script and "'&light=' + state.light" in script
      and "'&bold=' + state.bold" in script and "'&size=' + state.size" in script,
      "link query carries mode, both picks and typography")
check("LinkState.syncLinks(state);" in script and "LinkState.syncLinks(MenuBar.getValues());" in script,
      "theme change rewrites the links")
check("function syncUrl(state)" in script and "history.replaceState" in script
      and script.count("LinkState.syncUrl(state);") == 1, "theme change rewrites the history entry")

# Pages index: the filled index shell served from docs.
live = text("docs/index.html")
lstyle = re.findall(r"<style>(.*?)</style>", live, re.S)
check(len(lstyle) == 2 and lstyle == istyles, "pages index styles match shell")
check(re.findall(r"<script>(.*?)</script>", live, re.S) == scripts, "pages index scripts match shell")
check(live.count("<h1") == 1 and live.count('<p class="sub">') == 1,
      "pages index copy with subtitle")
check('href="demo.html"' in live and 'href="sample-one-diagram.html"' in live
      and 'href="sample-build-release.html"' in live
      and 'href="sample-topology.html"' in live,
      "pages index page links")
for doc in ("SKILL.html", "style-manual.html", "freeform-maps.html",
            "color-vision-audit-comparison.html", "context-performance-report.html",
            "back-button-fix.html"):
    check('href="%s"' % doc in live, "pages index document " + doc)
check(live.count('<nav class="grid" aria-label="sample diagrams">') == 1
      and live.count('<section aria-labelledby="sample-diagrams">') == 1
      and live.count('<nav class="grid" aria-label="freeform map mode sample">') == 1
      and live.count('<section aria-labelledby="freeform-map-sample">') == 1
      and live.count('<section aria-labelledby="skill-files">') == 1
      and live.count('<section aria-labelledby="other-docs">') == 1, "pages index four sections")
check(live.count('class="entry"') == 5 and live.count('class="glyph"') == 5, "pages index five entries")
check("card payment flow" in live and "DNS lookup flow" in live and "Beluga Deep night dive poster" in live
      and "Herdr topology map" in live, "pages index card names state subjects")
check(live.count('class="hot"') == 5, "pages index five accent glyph paths")
check(live.count('class="docs"') == 2 and ">Document<" in live and ">Covers<" in live,
      "pages index two document tables")
check('class="desc"' not in live and ".desc {" not in istyles[1], "pages index cards carry no description")
check("localStorage" not in live and "sessionStorage" not in live, "pages index no storage")
check(not hexes(live.split("<body>")[1].split("</main>")[0]), "pages index no hex colors in body")
check(not re.search(r'<script[^>]+src=|<link\b|@import|https?://',
                     re.sub(r"<!--.*?-->", "", live, flags=re.S)),
      "pages index no external assets")
for n, s in enumerate(re.findall(r'<svg class="glyph".*?</svg>', live, re.S)):
    try:
        ET.fromstring(s)
        check(True, "pages index glyph %d parses" % n)
    except Exception:
        check(False, "pages index glyph %d parses" % n)

# The two sample pages in docs carry the same shell as the templates.
samp = text("docs/sample-one-diagram.html")
sstyle = re.findall(r"<style>(.*?)</style>", samp, re.S)
check(len(sstyle) == 1
      and sstyle[0] == re.search(r"<style>(.*?)</style>", demo, re.S).group(1),
      "sample page style matches shell")
check(re.findall(r"<script>(.*?)</script>", samp, re.S) == scripts, "sample page scripts match shell")
check(re.search(r'<div id="tb".*?\n</div>', samp, re.S).group(0) == tb,
      "sample page bar matches shell")
check(samp.count("<h1") == 1 and samp.count("<footer></footer>") == 1, "sample page structure and footer line")

# SVGs, markers, geometry, budgets
demo_markup = re.sub(r"<script>.*?</script>", "", demo, flags=re.S)
svgs = re.findall(r"<svg\b.*?</svg>", demo_markup, re.S)
check(len(svgs) == 9, "demo nine inline svgs")
for n, s in enumerate(svgs):
    try:
        ET.fromstring(s)
        ok = True
    except Exception:
        ok = False
    check(ok, "svg %d parses" % n)
sections = [s for s in re.findall(r"<section>(.*?)</section>", demo, re.S)]
ids = re.findall(r'<marker id="([^"]+)"', demo)
check(len(ids) == 2 and len(set(ids)) == 2, "two unique marker ids")
check(set(re.findall(r"url\(#([^)]+)\)", demo)) <= set(ids), "marker refs resolve")
check(not hexes(re.sub(r"<script>.*?</script>", "", demo.split("<body>")[1].split("</main>")[0])),
      "no hex colors in body markup")

split_seen = False
for n, body in enumerate(sections):
    tag = "d%d" % (n + 1)
    m = re.search(r"<svg\b.*?</svg>", body, re.S)
    if not m:
        check(False, tag + " svg present")
        continue
    root = ET.fromstring(m.group(0))
    rects = root.findall("rect")
    mains = [r for r in rects if r.get("class") in ("card", "focus")
             and r.get("x") in ("300", "548")]
    focus = [r for r in mains if r.get("class") == "focus"]
    check(len(mains) >= 2, tag + " main cards")
    check(len(focus) == 1, tag + " one focus")

    rows = {}
    for r in mains:
        x, y, w = int(r.get("x")), int(r.get("y")), int(r.get("width"))
        rows.setdefault(y, []).append((x, w))
    check(all(int(r.get("height")) == 70 for r in mains), tag + " card height")
    check(all((x, w) in ((300, 470), (300, 222), (548, 222)) for y, cells in rows.items()
              for x, w in cells), tag + " card geometry")
    ys = sorted(rows)
    check(ys == [30 + 108 * i for i in range(len(ys))], tag + " card pitch")
    shapes = []
    for y in ys:
        cells = sorted(rows[y])
        shapes.append(len(cells))
        check(cells in ([(300, 470)], [(300, 222), (548, 222)]),
              tag + " row shape at %d" % y)
    if 2 in shapes:
        split_seen = True

    tags = [r for r in rects if r.get("class") == "tag"]
    tag_y = int(tags[0].get("y")) if tags else -1
    check(len(tags) == 1 and tags[0].get("x") == "300" and tags[0].get("width") == "470"
          and tags[0].get("height") == "26", tag + " tag size")
    check(tag_y == ys[-1] + 98, tag + " tag position")
    check(root.get("viewBox") == "0 0 1040 %d" % (tag_y + 32), tag + " viewBox height")

    sides = [r for r in rects if r.get("class") == "card"
             and r.get("x") not in ("300", "548")]
    check(len(sides) <= 2, tag + " at most two side cards")
    check(len({r.get("x") for r in sides}) == len(sides), tag + " one side card per side")
    for r in sides:
        x, w, h = r.get("x"), r.get("width"), r.get("height")
        check(x in ("40", "800") and ((x == "40" and w == "210") or (x == "800" and w == "220"))
              and h in ("70", "90", "100"), tag + " side card size")
        check(int(r.get("y")) in ys, tag + " side card row")

    # One arrow per boundary, two when either row is split.
    want_arrow, want_cap = [], []
    for i in range(len(ys) - 1):
        split = 2 in (shapes[i], shapes[i + 1])
        for x in ((411, 659) if split else (535,)):
            want_arrow.append((x, x, ys[i] + 70, ys[i] + 98))
        for x in ((425, 673) if split else (549,)):
            want_cap.append((x, ys[i] + 88))

    lines = [l for l in root.findall("line") if l.get("class") in ("arrow", "arrow-a")]
    got = sorted((int(l.get("x1")), int(l.get("x2")), int(l.get("y1")), int(l.get("y2")))
                 for l in lines)
    check(got == sorted(want_arrow), tag + " arrow geometry")
    accents = [l for l in lines if l.get("class") == "arrow-a"]
    check(len(accents) <= 2, tag + " accent connectors")

    fills = {}
    for mk in root.findall(".//marker"):
        p = mk.find("path")
        fills[mk.get("id")] = p.get("fill") if p is not None else None
    check(len(fills) == 2 and len(set(fills.values())) == 2, tag + " two marker fills")
    for l in lines:
        ref = re.search(r"url\(#([^)]+)\)", l.get("marker-end") or "")
        want = "var(--accent)" if l.get("class") == "arrow-a" else "var(--muted)"
        check(ref is not None and fills.get(ref.group(1)) == want, tag + " marker pair")

    dashes = [p for p in root.findall("path") if p.get("class") == "dash"]
    check(len(sides) <= len(dashes) <= 2 * len(sides), tag + " one or two dashes per side card")

    texts = root.findall("text")
    caps = [t for t in texts if t.get("class") == "cap"]
    check(sorted((int(t.get("x")), int(t.get("y"))) for t in caps) == sorted(want_cap),
          tag + " captions at the arrow rows")

    desc = {}
    for r in mains + sides:
        x, y = int(r.get("x")), int(r.get("y"))
        w, h = int(r.get("width")), int(r.get("height"))
        pad = 16 if w in (210, 220) else 18
        lim = {470: 65, 210: 26, 220: 28, 222: 28}[w]
        for dy in (44, 59) + ((74,) if h >= 90 else ()):
            desc[(x + pad, y + dy)] = lim

    for t in texts:
        s = t.text or ""
        c = t.get("class")
        if c == "t":
            check(len(s) <= 24, tag + " title budget " + repr(s))
        elif c == "d":
            x, y = t.get("x"), t.get("y")
            lim = desc.get((int(x), int(y))) if x and y else None
            check(lim is not None and len(s) <= lim, tag + " desc budget " + repr(s))
        elif c == "cap":
            lim = {"549": 42, "425": 18, "673": 18}.get(t.get("x"))
            check(lim is not None and len(s) <= lim, tag + " caption budget " + repr(s))
        elif c == "side":
            if int(t.get("y")) == tag_y + 17:
                check(len(s) <= 78, tag + " tag budget " + repr(s))
            else:
                check(len(s) <= 28, tag + " branch label budget " + repr(s))

check(split_seen, "demo split row")

# Skill
lines = skill.split("\n")
check(lines[0] == "---", "skill frontmatter open")
try:
    fm_end = lines.index("---", 1)
except ValueError:
    fm_end = -1
check(fm_end > 1, "skill frontmatter close")
fields = [l.split(":", 1)[0] for l in lines[1:fm_end] if l and not l.startswith(" ")]
check(fields == ["name", "description", "license"], "skill three fields")
check(lines[1].startswith("name: simpleflow"), "skill name")
desc_m = re.search(r'description:\s*"(.*)"', skill)
check(desc_m is not None and 1 <= len(desc_m.group(1)) <= 1024, "skill description length")
check(desc_m is not None and "repeatability" in desc_m.group(1), "skill description goal")
for link in re.findall(r"\]\(([^)]+)\)", skill):
    check(os.path.isfile(os.path.join("agent-skill", link)), "skill link " + link)
check("demo.html" in skill and "template.html" in skill and "style-manual.md" in skill
      and "index.html" in skill, "skill file map")
check("palettes.html" not in skill, "skill no palette sheet")
low = skill.lower()
check("the same result every run" in low and "small written part" in low and "one pass" in low,
      "skill goals")
check("## Goals" in skill, "skill goals section")
check("no external javascript" in low and "no javascript" not in low, "skill script rule")
check("five dark names and four light names" in low, "skill theme count")
check("`print friendly` is the light theme `print`" in low, "skill print theme")
check("one `theme` menu" in low and "five dark names and four light names" in low,
      "skill theme menu labels")
check("sections carry no class" in low, "skill no section colors")
check("light theme `print`" in low, "skill print mention")
check("head with the h2 title" in low, "skill section head")
check("ascii only" in low, "skill ascii rule")
check("diagram body in manual section 10" in low, "skill diagram body")
check("fill the copy in two edits" in low and "do not edit one section at a time" in low
      and "do not rewrite the whole page" in low, "skill two-edit rule")
check("## Writing rules" in skill and "Plain English for a competent colleague" in skill
      and "ASCII only: 0x20 to 0x7E" in skill
      and "Name files, processes, messages and recipients exactly" in skill
      and "Write only what exists, named as it exists" in skill
      and "700 characters maximum per line" in skill
      and "No broken paragraphs" in skill,
      "skill writing rules chapter")
check("## Page types" in skill, "skill page types")
check("manual section 14" in skill and "index.html" in skill and "iframe" in skill,
      "skill index chapter and embed")
check("one light screenshot" in low and "no pdf" in low, "skill render rule")
check("by reading" in low and "manual section 11 holds the check rules" in low,
      "skill step 7 names the read method")
check("count, grep, diff or hash" in man.lower()
      and "a check is a read, not a measurement" in man.lower(), "manual bans command checks")
check("arrows and captions" in man.lower() and man.lower().count("arrows and captions") >= 2
      and "one arrow at x=535" in man.lower(), "manual covers arrows and captions")
check("a merge back into" in man.lower()
      and "a merge back into one 470 card keeps the 411 and 659 pair" in man.lower(),
      "manual allows a merge")
check("written three characters under each limit" in low
      and "every line is written three characters under its budget" in man.lower(),
      "skill and manual keep a budget margin")
check("one repair edit" in low and "one repair edit" in man.lower()
      and "named in the reply to the user" in man.lower(), "skill and manual cap repairs")
check(all(k in man for k in ("LF endings", "rx 3", "one title per card", "title 24 on every card",
                             "arrow-a", "four segments and upward", "prefixed by section")),
      "manual checklist covers the validator rules")
check("both modes" not in low, "skill no per-page mode pass")

# Manual
check("## 3. Theme" in man, "manual theme section")
check("## 10. Diagram body" in man, "manual diagram body")
check("Loopback, a later card feeding an earlier one" in man, "manual loopback pattern")
check("226, 206, 186, 166" in man and "824, 844, 864, 884" in man, "manual loop lanes")
check("Split row, a decision card forking into two cards on the next row" in man,
      "manual split pattern")
check("411 and 659" in man, "manual split arrows")
check("425 and 673" in man, "manual split captions")
check("| `hi` | top + 20 |" in man and "| `lo` | top + h - 20 |" in man, "manual side marks")
check("## 11. Validation" in man, "manual validation")
check("## 13. Toolbar and modes" in man, "manual toolbar section")
check("## 14. Index pages" in man and "### Embedding a page" in man, "manual index chapter")
check("copy `index.html` instead of `template.html`" in man, "manual index shell")
check('class="glyph"' in man and "104 x 56" in man, "manual glyph rules")
check("?mode=...&dark=...&light=..." in man, "manual index link query")
check("## 15. Runtime containers and label boxes" in man, "manual container and label section")
check('stroke-dasharray="10 6"' in man, "manual runtime container border")
check("flush with the parent's side" in man, "manual label parent inset")
check("empty `footer`" in skill and "empty `<footer>`" in man,
      "skill and manual keep the footer line")
check("space below the diagrams is free" in skill.lower() and "free space" in man.lower(),
      "skill and manual leave free space below the diagrams")
check("Two to six entries" in man, "manual index group size")
check("No description" in man and "up to 44 characters" in man, "manual index card label")
check("Two to eight rows per table" in man and "Split documents by subject" in man,
      "manual document group split")
check("first column at 32 percent" in man and "line up across every section" in man,
      "manual shared document columns")
check("## Writing rules" in skill and "writing rules in SKILL.md" in man,
      "skill and manual name the writing rules")
check("one light screenshot" in man.lower() and "pdfs" in man.lower(), "manual render rule")
check("Switch light and dark" not in man, "manual no per-page theme pass")
check("both foldouts opened" not in man, "manual checklist no per-page render")
check("demo.html" in man and "template.html" in man, "manual file references")
check("Inline scripts limited" in man, "manual inline script rule")
check("one or more `<section>` blocks" in man, "manual section count")
check('<section class="diagram' not in man and "<section>\n  <div class=\"head\">" in man,
      "manual plain section body")
check("palette pair" not in man.lower(), "manual no palette pairs")
check("--mint" not in man and "P0" not in man, "manual no mint or P0")
check("lowercase in a console font" in man and "at least 360 px wide" in man, "manual title rule")
check("21 px high" in man and "at least 74 px wide" in man, "manual toolbar control sizes")
check("28 px inset" in man and "780 px" in man, "manual toolbar inset and wrap breakpoint")
check("role=\"menu\"" in man and "menuitemradio" in man, "manual menu markup")
check("Escape closes the menu" in man, "manual escape close")
check("Each mode remembers its own theme" in man, "manual mode memory")
check("The agent does not pick, mix or author colors" in man, "manual color rule")
check("| `.meta` |" not in man, "manual no meta type")
check("70-high card: title" in man and "90/100-high side card" in man, "manual card baselines")
check(man.count("```") % 2 == 0, "manual fences balanced")
for name in DARK + LIGHT:
    if name != "vercel":
        check("`" + name + "`" in man, "manual names " + name)

# Freeform map guide
check("plan the parts" in fm.lower() and "layout follows the system" in fm.lower(),
      "map layout-first rule")
check("spread the layout out in height" in fm.lower() and "6000 x 6000" in fm
      and "4k or 8k" in fm.lower(), "map canvas freedom")
check("max-width to the viewbox width plus 40 px" in fm.lower() and "1:1" in fm,
      "map wider page rule")
check("several environments on one page" in fm.lower() and "neutral grey field" in fm.lower()
      and "one theme stays whole" in fm.lower(), "map per-system theme example")
check("do not work out spacing on paper or build a number table" in fm.lower()
      and "visual checking is the heart of freeform map mode" in fm.lower()
      and "flow pages stay predetermined by the grid" in fm.lower(),
      "map visual check rule")
check('data-layout="freeform"' in fm and "leave the map canvas at its base sizes" in fm,
      "map guide marks the freeform layout")
check("take a close view at 100%" in fm.lower() and "restructure it" in fm.lower(),
      "map screenshot loop")
check("gatehouse commands" in fm and "root folders" in fm and "<verb>" in fm,
      "map plain label names")
check("a connector starts and ends on a box border" in fm.lower()
      and "auto-start-reverse" in fm, "map connector rules")
check("second edit" not in fm.lower() and "third shot" not in fm.lower(),
      "map guide drops old shot cap")
check("tpBoth" in topo and topo.count('marker-start="url(#tpBoth)"') == 2
      and 'orient="auto-start-reverse"' in topo, "sample topology two-way links")

# Page validator
check("800 px" not in man.lower() and "800 px" not in low, "no 800 px check")
check(not os.path.exists("agent-skill/validate.py"), "validator outside the payload")
check(sorted(os.listdir("agent-skill")) == ["SKILL.md", "demo.html", "freeform-maps.md", "index.html", "style-manual.md", "template.html"],
      "payload is six files")
check("validate.py" not in skill and "python" not in skill.lower(), "skill free of the validator")
check("validate.py" not in man and "python" not in man.lower(), "manual free of the validator")
r = subprocess.run([sys.executable, "testing-tools/validate.py", "agent-skill/demo.html",
                    "agent-skill/template.html"], capture_output=True, text=True)
check(r.returncode == 0, "validator passes on demo")
vm = re.search(r"checks: (\d+) failures: 0", r.stdout)
check(vm is not None and int(vm.group(1)) >= 200, "validator check count")
broken = "testing-tools/.artifacts/broken.html"
os.makedirs("testing-tools/.artifacts", exist_ok=True)
broken_src = re.sub(r'<rect class="focus" x="300" y="(\d+)"',
                    lambda m: '<rect class="focus" x="300" y="%d"' % (int(m.group(1)) + 4),
                    demo, count=1)
check(broken_src != demo, "off-grid probe built")
open(broken, "w", encoding="ascii", newline="\n").write(broken_src)
r = subprocess.run([sys.executable, "testing-tools/validate.py", broken, "agent-skill/template.html"],
                   capture_output=True, text=True)
check(r.returncode == 1 and "main row" in r.stdout, "validator catches an off-grid card")

# Changelog
versions = re.findall(r"^## (\d+\.\d+\.\d+)$", cl, re.M)
check(versions == ["1.9.0", "1.8.0", "1.7.3", "1.7.2", "1.7.1", "1.7.0", "1.6.1", "1.6.0", "1.5.2", "1.5.1", "1.5.0", "1.4.0", "1.3.7", "1.3.6", "1.3.5", "1.3.4", "1.3.3", "1.3.2", "1.3.1", "1.3.0", "1.2.0", "1.1.0", "1.0.0", "0.7.0", "0.6.0", "0.5.0", "0.4.0", "0.3.0", "0.2.0", "0.1.0"],
      "changelog versions newest first")
check(not re.search(r"\b(19|20)\d\d\b", cl), "changelog no dates")
check(not re.search(r"\bv\d+\.\d+", cl), "changelog bare versions")
check("theme" in cl.lower() and "menu" in cl.lower(), "changelog theme wording")

# README
check("## Toolbar" in rd, "readme page controls")
rimgs = [a or b for a, b in re.findall(r'!\[[^\]]*\]\(([^)]+)\)|<img[^>]+src="([^"]+)"', rd)]
check(len(rimgs) == 11 and all(os.path.isfile(x) for x in rimgs), "readme images")
check(rd.startswith('<img src="docs/readme-beluga-deep.png" alt="Beluga Deep freeform map poster built with simpleflow">'), "readme opens with the Beluga Deep poster")
check('alt="Card payment flow page split into four diagonal bands:' in rd, "readme hero names the split")
check(rd.count('width="280"') == 4, "readme sample thumbnails")
check(rd.count('width="400"') == 0, "readme closeups unscaled")
check("docs/bar-dark.png" in rd and "docs/bar-light.png" in rd
      and "docs/bar-print-friendly.png" in rd, "readme bar closeups")
check("docs/slider-dark.png" in rd and "docs/slider-light.png" in rd,
      "readme slider closeups")
check("docs/demo-dark.png" in rd and "docs/demo-github.png" in rd
      and "docs/demo-print-friendly.png" in rd, "readme demo states")
check(rd.count('href="https://chezhenkie.github.io/simpleflow-diagram-skill/"') == 5
      and "CLICK IMAGES TO GO TO GITHUB INDEX PAGE WITH SAMPLES AND DOCS" in rd,
      "readme hero and thumbnails link to the live index")
check("[GITHUB INDEX PAGE SIMPLE FLOW SKILL](https://chezhenkie.github.io/simpleflow-diagram-skill/)" in rd,
      "readme live index link")
check("CLICK HERE" not in rd and "<table>" not in rd, "readme no index box")
check("@simpleflow" in rd and "$simpleflow" in rd
      and rd.count("/skill:simpleflow") == 2, "readme skill invocations")
check("~/.agents/skills" in rd and "~/.pi/agent/skills" in rd
      and "~/.omp/agent/skills" in rd and ".opencode/skills" in rd, "readme agent install paths")
check("simpleflow-diagram-skill/agent-skill" in rd and "as `simpleflow`" in rd, "readme install copy")
check("<hr>\n<hr>\n<hr>\n\n## Install" in rd, "readme three rules above install")
check("Windows" not in rd and "PowerShell" not in rd and "%USERPROFILE%" not in rd,
      "readme no os specifics")
check("palettes.html" not in rd and "palette pair" not in rd, "readme no palette sheet")
check("`theme` foldout" in rd and "five dark names" in rd and "four remaining light names" in rd,
      "readme theme foldout")
check("colour-vision impaired" in rd and "a few hundred tokens" in rd and "seven rows" in rd
      and "no extra setup" in rd and "instead of white text" in rd
      and "run, evaluate, compare, edit, repeat" in rd
      and "multiple sub-agent runs" in rd, "readme value bullets")
check("gathers several finished diagrams and documents onto one page" in rd
      and rd.count("- Optional index page:") == 1, "readme index bullet")
check("one of ten fixed themes" in rd and "ten installed themes" in rd, "readme theme count")
check("a map takes the canvas it needs" in rd.lower() and "6000 x 6000" in rd
      and "each in one of the ten themes on a shared grey field" in rd.lower()
      and "layout, canvas, theme and screenshot check rules" in rd.lower(),
      "readme map canvas, themes and check rules")
check("## Readability and colour vision" in rd
      and "color-vision-audit-comparison.html" in rd
      and "color-vision-audit.html" not in rd,
      "readme colour vision section")
check("## Index page" in rd, "readme index section")
check("agent-skill/index.html" in rd, "readme index shell")
check("The skill is six files" in rd and "payload" not in rd, "readme six files")
check("keeps the reader's state" in rd, "readme theme carry")
check("one light screenshot" in rd.lower() and "no pdfs" in rd.lower(), "readme render rule")
check("a few hundred tokens" in rd, "readme token figure")
check("written part stays small" in man, "manual cost note")

# Script syntax and behavior
artifacts = os.path.join("testing-tools", ".artifacts")
shutil.rmtree(artifacts, ignore_errors=True)
os.makedirs(artifacts)
paths = []
for i, body in enumerate(scripts):
    p = os.path.join(artifacts, "s%d.js" % i)
    open(p, "w", encoding="ascii", newline="\n").write(body)
    paths.append(p)

node = shutil.which("node")
check(node is not None, "node available")
if node:
    for i, p in enumerate(paths):
        r = subprocess.run([node, "--check", p], capture_output=True, text=True)
        check(r.returncode == 0, "script %d syntax" % i)
        if r.returncode != 0:
            print(r.stderr.strip()[:300])
    r = subprocess.run([node, os.path.join("testing-tools", "harness.js")], capture_output=True, text=True)
    check(r.returncode == 0, "bar behavior harness")
    if r.returncode != 0:
        print(r.stdout.strip()[:800])

if not fails:
    shutil.rmtree(artifacts, ignore_errors=True)

print("checks:", count, "failures:", len(fails))
sys.exit(1 if fails else 0)
