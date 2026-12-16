<img src="docs/readme-beluga-deep.png" alt="Beluga Deep freeform map poster built with simpleflow">

<a href="https://chezhenkie.github.io/simpleflow-diagram-skill/"><img src="docs/readme-hero.png" alt="Card payment flow page split into four diagonal bands: harbor dark, vercel light, ayu dark and print friendly"></a>

# simpleflow diagram

An agent skill that turns a process into a flow diagram, or a system into a map, on one HTML page. The template already provides everything around the diagram, with ten themes and a print-friendly light theme, so a run writes only the diagram content. Seven themes start from a well-known programmer scheme and two are custom; in every case all the colours are retuned and placed for this page, then checked under colour-vision simulation and edited again. The written copy follows one set of writing rules, carried as its own chapter in the skill: plain professional English, facts behind every line, lines capped at 700 characters and wrapped at sentence ends, ASCII only.

- Speed and token cost: on the same model, a page built freehand takes 4 to 8 times longer, mostly in checks and revisions. The template is read once and copied, so a page adds a few hundred tokens of text and a second diagram needs no extra setup.
- Optional index page: gathers several finished diagrams and documents onto one page in sections by subject, with each card a glyph and a name. Demo: [GITHUB INDEX PAGE SIMPLE FLOW SKILL](https://chezhenkie.github.io/simpleflow-diagram-skill/).
- Readability: the type scale and spacing are tuned for reading, flow pages share one grid and map pages share the shell and label rules, and the palettes are tuned for colour-vision impaired readers; dark themes use light grey instead of white text against contrast glare.
- Consistency: one of ten fixed themes and the same shell on every page, with a fixed grid for flows and a freeform canvas for maps, so pages from different models match.
- Testing: multiple sub-agent runs followed a fixed cycle of run, evaluate, compare, edit, repeat, and the defects became rules, budgets and checklist lines.
- Diagram size: a flow has one main path of up to seven rows, with a fork or side boxes only where needed; a longer flow becomes a second diagram on the same page without reading the template again. A map takes the canvas it needs, from a small 1040-wide diagram to a 6000 x 6000 combined systems map or a 4K or 8K board for video and presentations.
- Switching themes: light, dark and print friendly are one click away, and the choice carries into linked pages.
- Checks: on a flow page one light screenshot after the read, plus one confirmation shot after a repair; a map page is checked from whole-map screenshots and 100% crops, fixing the layout and re-shooting until the spacing reads clean; no PDFs and no renders per theme.

## Readability and colour vision

- [color-vision impaired theme corrections](https://chezhenkie.github.io/simpleflow-diagram-skill/color-vision-audit-comparison.html)

The direct link to the palette corrections under colour vision simulation.

## Themes - OS mode following

Ten themes ship with the template.

- Dark: harbor, github, solarized, oledblack, ayu.
- Light: vercel, tokyonight, cursor, orng, print (the `print friendly` white sheet).

### Shared theme names with the foton converter

The [foton md html converter](https://github.com/chezhenkie/foton-md-html-converter) is a separate program with the same nine theme names plus `print` as its tenth light theme. The names are shared for interoperability: a link carries the mode, both names, boldness and size, and each page resolves them through its own table, so a theme picked in one tool opens in the other. The six values behind a name are tuned and applied for the page itself, and the toolbars differ: the converter has a serif switch and sets running text, while a diagram page has no serif switch and carries cards and captions. The two tables stay apart; they are never copied into each other or aligned value by value. One index can list diagram pages and converted markdown pages together.

A freeform map page can put several systems on one page, each in one of the ten themes on a shared grey field. The page shell keeps its own theme, and one system never mixes palettes.

## Sample page

Light, dark and print-friendly theming:

[CLICK IMAGES TO GO TO GITHUB INDEX PAGE WITH SAMPLES AND DOCS](https://chezhenkie.github.io/simpleflow-diagram-skill/)

<a href="https://chezhenkie.github.io/simpleflow-diagram-skill/"><img src="docs/demo-light.png" width="280" alt="Card payment flow in vercel light"></a> <a href="https://chezhenkie.github.io/simpleflow-diagram-skill/"><img src="docs/demo-dark.png" width="280" alt="Card payment flow in ayu dark"></a><br>
<a href="https://chezhenkie.github.io/simpleflow-diagram-skill/"><img src="docs/demo-github.png" width="280" alt="Card payment flow in github dark"></a> <a href="https://chezhenkie.github.io/simpleflow-diagram-skill/"><img src="docs/demo-print-friendly.png" width="280" alt="Card payment flow in print friendly mode"></a>

## Toolbar

The toolbar holds the page controls. `go back` sits at the left end, follows browser history and greys out when there is no earlier page. The mode switch picks light or dark, and the page follows the OS until the reader picks. The `theme` foldout lists `print friendly` at the top, then the five dark names with a moon icon on harbor and a divider, then the four remaining light names with a sun icon on vercel; each mode keeps its own pick. The brightness slider stands on its own, and the `adjust` foldout carries saturation, boldness (200 to 700, step 10) and size (12.25 to 20, step 0.25). On a phone the bar wraps to two rows at 780 px and below, labels drop, and the foldouts open below the bar. Every local `.html` link carries the mode, both theme names, boldness and size, so a page opened from an index keeps the reader's state; nothing is stored.

<img src="docs/bar-dark.png" alt="Toolbar in dark mode"><br>
<img src="docs/bar-light.png" alt="Toolbar in light mode">

`print friendly` is the light theme `print` with white paper, black ink and grey rules, selected like any other name. Printing any theme hides the toolbar, resets the main padding inside a 12 mm page margin and keeps the selected colors and typography.

<img src="docs/bar-print-friendly.png" alt="Toolbar with the theme menu open on print friendly">

Brightness and saturation shift the current theme in seven steps each, from -3 to +3, and leave the saved pick alone. Boldness and size set the page copy weight and scale and, on flow pages, the diagram text too; a freeform map page sets `data-layout="freeform"` on the html element so the map canvas stays at its base sizes. Both rewrite the current history entry and travel in links; invalid values are ignored.

<img src="docs/slider-dark.png" alt="Brightness at -1 and the adjust panel in dark mode"><br>
<img src="docs/slider-light.png" alt="Brightness at 2 and the adjust panel with bold 500 and size 18 in light mode">

## Save a theme in a bookmark

When the mode, theme, boldness or size changes, the toolbar rewrites the address bar with the current state as a query string, so bookmarking the page remembers those settings. Pick the mode, theme and typography first, then bookmark the address shown. The saved URL looks like `page.html?mode=dark&dark=harbor&light=vercel&bold=400&size=16`. Opening that bookmark restores the mode, both selected theme names, boldness and size. A saved link that carries a mode or theme name sets manual mode, so the page keeps that pick instead of following the operating system.

The query carries the mode (`mode`), the dark theme name (`dark`), the light theme name (`light`), boldness (`bold`, 200 to 700 step 10) and size (`size`, 12.25 to 20 step 0.25). Invalid names and values are ignored.

To return to the default state, remove the part of the URL from `?` to the end and press Enter. The page then opens on the operating system mode (`harbor` in dark, `vercel` in light) with boldness 400, size 16, and brightness and saturation at 0.

In a saved link:

- Mode: light or dark (`mode`).
- Theme names for both modes: dark (`dark`) and light (`light`), including `print friendly` as `light=print`; both are kept when switching modes.
- Boldness (`bold`) and size (`size`), applied to page text and flow diagram text; on a freeform map page the map canvas stays fixed while page text follows them.
- The arrival marker `via=1` stays in the URL when the page was opened from a generated local `.html` link; it serves only the back button, not the theme.

Not in a saved link:

- Brightness and saturation slider positions; both start at 0 on load.
- Theme colour values; the URL carries names only, and each page resolves them through its own theme table.
- Open or closed foldouts, focus, hover and scroll position.
- A separate print state; `print friendly` is selected as the light theme `print`.
- Storage in the browser; nothing is saved in cookies or local storage.

Local `.html` links on an index page carry the same query, so opening a linked page keeps the same settings without a bookmark.

## Index page

A folder of finished diagram pages and documents can open on one index page. `agent-skill/index.html` is the template: copy it and fill the page sections and the document tables. Each page becomes a link card with a small inline SVG glyph and its name, so the index loads no external assets. Pages sit in sections by subject, each with a heading over an accent rule, and a document list splits into groups such as skill files and other docs. Every document table uses the same fixed column rule, so the Document and Covers columns line up down the page.

## Fonts

`fonts/` holds the Geist and Geist Mono typefaces used by the documentation. Each family folder carries its WOFF2 files as a zip (`fonts/geist/geist.zip` and `fonts/geist-mono/geist-mono.zip`), the SIL Open Font License 1.1 text, research notes and a self-contained font sheet (`fonts/geist/fontsheet-geist.html` and `fonts/geist-mono/fontsheet-geist-mono.html`) with its PNG preview (`fontsheet-geist.png` and `fontsheet-geist-mono.png`).

Every font sheet embeds its faces as base64 data URIs into `@font-face` rules and opens as one standalone HTML file with no external font files. Font sheet HTML files are large because the static faces are embedded next to the variable faces. `fonts/fontsheet-template.html` is the single-family starting shell with `fonts/template-info.md` as its agent guide and `fonts/fontsheet-template.png` as its preview. `fonts/woff-fonts-readme.md` explains WOFF and WOFF2 for readers: versions, compression, `@font-face`, variable and static files, hinting, licensing and serving notes.

Diagram, index and sample pages embed Geist and Geist Mono normal variable WOFF2 as base64 `@font-face` rules with a concise OFL notice. UI text and SVG text use Geist, titles use Geist Mono, and no font file is fetched.

<hr>
<hr>
<hr>

## Install

The skill is six files in `agent-skill/`. Download the zip from the [latest release](https://github.com/chezhenkie/simpleflow-diagram-skill/releases/latest) and unpack it, or clone the repository:

```sh
git clone https://github.com/chezhenkie/simpleflow-diagram-skill.git
```

The release zip and the clone hold the same files; the zip unpacks to `simpleflow-diagram-skill-<version>/`.

| Agent | All projects | One project |
|---|---|---|
| OpenCode | `~/.config/opencode/skills` | `.opencode/skills` |
| Codex | `~/.agents/skills` | `.agents/skills` |
| Pi | `~/.pi/agent/skills` | `.pi/skills` |
| OMP | `~/.omp/agent/skills` | `.omp/skills` |

Copy `agent-skill` into the path from the table as `simpleflow`; in the clone the source is `simpleflow-diagram-skill/agent-skill`. The folder name must match the `name` in `SKILL.md`. `~` is your home directory. If your shell does not expand it, use the full path.

Codex scans `.agents/skills` from the current folder up to the repository root. Pi and OMP scan one level under `skills/`. Restart the agent if the skill does not appear.

## Use

Ask for a flow diagram in this style. The agent reads `agent-skill/SKILL.md`, copies `agent-skill/template.html`, fills the copy and inserts one section per diagram. The diagram body in `agent-skill/style-manual.md` section 10 is the starting block. For a system map or topology, `agent-skill/freeform-maps.md` holds the layout, canvas, theme and screenshot check rules, and manual section 15 holds the runtime container and small label box rules. A map spreads out in height before widening, may grow into a large combined systems board, and may give each system on one page its own theme on a grey field. `docs/sample-topology.html` shows one finished map on the docs site as a public sample.

For an index of several pages and documents, the agent copies `agent-skill/index.html` and fills the page sections and the document tables; manual section 14 covers the glyph rules, the group split and the budgets.

### Call the skill

| Agent | Invocation |
|---|---|
| OpenCode | `@simpleflow` |
| Codex | `$simpleflow` |
| Pi | `/skill:simpleflow` |
| OMP | `/skill:simpleflow` |

Codex also lists installed skills with `/skills`.

Example request: `Draw the request path as a flow diagram in the house style.`

## Files

| File | Purpose |
|---|---|
| `agent-skill/SKILL.md` | Agent entry point, writing rules, workflow and hard rules |
| `agent-skill/template.html` | Starting page to copy; marked space for the diagram |
| `agent-skill/index.html` | Starting page for an index; sectioned groups of link cards and document tables |
| `agent-skill/demo.html` | Filled reference page: card payment flow with a side channel, a split and a return |
| `agent-skill/freeform-maps.md` | Freeform map mode layout, canvas, theme, copy and screenshot check rules |
| `agent-skill/style-manual.md` | Theme rules, grid, type scale, card anatomy, connectors, runtime containers, label boxes, validation |
| `testing-tools/` | Static checks, page validator, toolbar test and optional map helpers |
| `testing-results/` | Dogfood test entries, recovered pages, screenshots, prompts and reports |
| `docs/` | GitHub Pages index, demo copy, public map sample, converted documents and screenshots |
| `fonts/` | Geist and Geist Mono WOFF2 zips, self-contained font sheets, template guide and WOFF readme |
| `CHANGELOG.md` | Version history |

## Check

Run from the repo root:

```sh
python testing-tools/check.py
```

The script runs 525 static checks and covers ASCII and LF endings, the theme table, embedded fonts and typography vars, SVG geometry, that the template and demo agree, the page validator on the demo, and the toolbar script. Python 3 and Node are required.

## Limits

- Flow pages: one main path per diagram, up to seven rows. A decision may fork into two cards on one row. Split longer flows into sections; text budgets are fixed, so cut text or split the step when it does not fit.
- Map pages: the canvas is free within the shell. Spread out in height before widening, use a larger board for combined systems or presentation frames, and keep text inside its boxes.
- Themes: one theme per page and no colors of the agent's own. The reader picks from ten installed themes. The choice travels in the links, so an index and its pages open on the same one. A freeform map page with several systems may give each system one theme on a grey field.
- ASCII only, inline SVG, no external assets.
- An index lists pages; it is not a dashboard and carries no counts or status.

## License

MIT

Fonts in `fonts/` are under the SIL Open Font License 1.1; the license text sits in each family folder.
