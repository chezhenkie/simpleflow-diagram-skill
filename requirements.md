# Requirements

A diagram page is one HTML file and runs in a browser with no server, network or build step. The behaviour contract is `agent-skill/style-manual.md` for flow pages; `agent-skill/freeform-maps.md` adds the map layout, canvas, theme and screenshot check rules. This page covers what a host and the repository checks need.

## Host

- A current browser with CSS custom properties, `color-scheme`, `prefers-color-scheme`, `matchMedia`, inline SVG and the History API. The Navigation API improves the back button state and is optional; without it the button falls back to `history.length`.
- The page opens from `file://` or a static HTTP host. It fetches nothing: the styles, the SVG, the scripts and the ten themes are inline.
- An HTTP host must pass the query string to the page, because every local link carries the mode, both theme names, boldness and size. A host that drops or rewrites the query opens each page on the OS mode and the default picks.
- Geist and Geist Mono normal variable fonts are embedded in the page as base64 WOFF2 `@font-face` rules; UI and SVG text use Geist, titles use Geist Mono, and no font file is fetched.
- A viewport of any width. The diagram scales with the column, and below 780 px the toolbar wraps to two rows. No minimum resolution.
- No storage. The page writes no cookies or localStorage; the mode, both theme names, boldness and size live in the URL, and the brightness and saturation slider positions live in page memory.
- An embedded page needs an HTML host that can frame it, with the diagram in the host's folder or below, because a `file://` page frames only its own tree. The iframe height is set from the viewBox.

## Print

- `print friendly` is the light theme `print`, selected from the theme menu like any other theme.
- The browser print dialog. Printing hides the toolbar, removes the main padding inside a 12 mm page margin and prints the selected theme colors and typography as they stand.
- Card, tag and arrow colours are SVG fills and strokes, so they print with the selected theme.

## Skill

- Six files: `SKILL.md`, `style-manual.md`, `freeform-maps.md`, `template.html`, `index.html` and `demo.html`, copied as one folder named `simpleflow`. The folder name must match `name` in `SKILL.md`.
- An agent that loads skills from a folder, reads those files and writes `.html` in the workspace. Building a page needs no install script, package, compiler or network access.
- One clone or release zip to obtain the files; after that the skill runs offline.
- A map page copies `template.html` and follows `freeform-maps.md`; the shell, themes, toolbar and writing rules stay. The canvas may grow in height or width to fit the system, and several systems on one page may each carry one theme on a grey field.
- Index pages and embedded pages add no dependency beyond the same six files and a browser.

## Fonts

- Diagram, index and sample pages embed Geist and Geist Mono normal variable WOFF2 as base64 `@font-face` rules with a concise SIL OFL 1.1 notice; the toolbar and all page text use the embedded faces.
- Font sheets in `fonts/` are single standalone HTML files: every font face is embedded as a base64 data URI inside `@font-face`, and the page loads no external font files, stylesheets, scripts or images.
- Each family folder carries its WOFF2 files as a zip (`geist.zip`, `geist-mono.zip`), the SIL Open Font License 1.1 text and its font sheet; `fonts/fontsheet-template.html` and `fonts/template-info.md` hold the reusable shell and guide.

## Verification

- Python 3 for `testing-tools/check.py` and `testing-tools/validate.py`, standard library only.
- Node on `PATH` for `testing-tools/harness.js`, which `check.py` runs as part of its pass. No npm package or browser driver.
- Optional helpers under `testing-tools/helpers/` are not run by `check.py`. `measure.js` needs Node with Playwright; the Python helpers need only the standard library.
- A writable checkout: the checker writes probe files to `testing-tools/.artifacts` and removes the folder when the run is clean; a failed run keeps them for inspection.
- A browser on the machine where the page is read; the workflow opens the page once. A flow page check takes one light screenshot after the read and one confirmation shot after a repair. A map page check inspects whole-map screenshots and 100% crops, fixes layout and re-shoots until clean. No PDFs and no theme-by-theme renders.
- Run from the repository root with `python testing-tools/check.py`. Failures print as FAIL lines, and the exit status is non-zero.
