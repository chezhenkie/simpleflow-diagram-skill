# Flow diagram style manual

Specsheet for hand-written, single-file flow diagrams with a small toolbar for mode, theme and print. One vertical main path, optional side blocks, one theme for the page, no external dependencies. The template is copied, not rebuilt; the written part stays small because the grid, the type scale, the themes and the budgets are fixed.

## 1. File contract

- One `.html` file per topic, `<topic>-flow.html`, copied from `template.html`.
- UTF-8, printable ASCII only. No typographic quotes, dashes, arrows or bullets.
- Inline scripts limited to the toolbar and its initial mode. No external CSS, fonts, images or icon sets. Must open from `file://`.
- Light and dark from the toolbar switch, initial state from `prefers-color-scheme`; two menus pick a theme per mode; print is a separate toggle.
- One `<main>` wrapper, max width 1080 px, centered; one `<h1>`, one `.sub`, one or more `<section>` blocks, then an empty `<footer>` that draws the closing rule. Footer text is optional. The SVG scales with the page, no fixed width or height attributes. A map page may widen `main` to match its viewBox; `freeform-maps.md` holds that rule.

## 2. Page order

```
div#tb          fixed 24px toolbar: back, print toggle, mode switch, dark theme, light theme
h1              page title, 22px, console font
p.sub           one sentence naming the whole path, 13px
section
  div.head      h2 title, console font, accent rule
  p.note        one or two sentences with the driving rule
  svg           the diagram, viewBox 0 0 1040 H
section         optional further diagrams, same shape
footer          empty, draws the closing rule; text is optional
```

## 3. Theme

A theme is six values: `bg` page, `card` card and tag fill, `ink` page text and card titles, `muted` descriptions, captions, connectors, footer and toolbar ink, `line` card and tag borders and toolbar lines, `accent` title rule, focus border and action arrow.

Nine themes ship in the template: five dark and four light. Dark: `harbor`, `github`, `solarized`, `oledblack`, `ayu`. Light: `vercel`, `tokyonight`, `cursor`, `orng`. Light opens on `vercel`, dark on `harbor`.

The nine names are shared with the foton md html converter for interoperability; the six values are not. Each tool tunes and applies its own table for its page, and the toolbars differ: the converter has a serif switch and sets running text, while a diagram page has no font control and carries cards and captions. The two tables stay apart; never copy one into the other or align them value by value.

Five mark pairs keep a small shortfall under colour-vision simulation and are accepted deviations: vercel accent on page 2.91:1, tokyonight accent on card 2.97:1, tokyonight checked label 4.31:1, orng checked label 4.00:1 and harbor line on card 2.89:1. The focus card still reads by 2 px width, the other line marks clear 3:1 and the labels are text. Do not retune these tokens without an explicit request.

- The agent does not pick, mix or author colors. The theme script in `template.html` writes the six values as CSS custom properties.
- A diagram carries no colors of its own: no class on a section, no per-section token block, no inline `fill` or `stroke` with a color value. A freeform map page with several systems may scope one theme's six values per system wrapper; `freeform-maps.md` holds that exception.
- The h1 and h2 titles are lowercase in a console font, in the page ink. The h2 carries a 2 px accent rule under it, left aligned and at least 360 px wide, so a short title and a long title share the same edge.
- One theme per page; two diagrams use the same tokens and contrast comes from layout and copy. A freeform map page with several systems may give each system one theme on a shared grey field; `freeform-maps.md` holds that rule.
- Print is a separate state with fixed tokens: white page, black ink, `#333333` muted, `#9a9a9a` line, black accent, and the same console titles with the accents in black.

## 4. Type scale

Class sizes: h1 22/600, `.sub` 13, h2 15/600; the h1 and h2 use `ui-monospace, "Cascadia Mono", Consolas, "Courier New", monospace`, `.note` 13, `.t` 14.5/600, `.d` 12.5, `.cap` 11.5, `.side` 11.5, footer 12. Body stack `"Segoe UI", system-ui, -apple-system, sans-serif`, 15px/1.45. The budgets leave 10 percent headroom for wider fallback fonts; a size change invalidates them.

## 5. Grid

Coordinates are integers in a `1040 x H` viewBox.

| element | x | width | notes |
|---|---|---|---|
| main column | 300 | 470 | center line at 535 |
| split card, left | 300 | 222 | text at 318 |
| split card, right | 548 | 222 | text at 566 |
| side card, left | 40 | 210 | text at x+16, 40 px left margin |
| side card, right | 800 | 220 | text at x+16, 20 px right margin |
| main text | 318 | to 752 | card padding 18 |
| caption lane | 549 | to 790 | 14 px right of the spine |
| split caption | 425, 673 | 18 characters | one per branch, 14 px right of its arrow |
| tag | 300 | 470 | same width as the main column |

Vertical rhythm:

```
card top        y = 30 + 108 * n
card height     70 main, 70 / 90 / 100 side
split row       two 222 cards at x 300 and x 548, 26 gap
gap between     38
arrow between   y+70 to y+98 (28 long)
caption         y+88 (x 549)
tag             last card top + 98, optional
viewBox height  tag y + 32, or last card top + 102 without a tag
```

A split row replaces the main card on that row; the parent above and any merged card below stay 470 wide. Six main rows put the last top at 570, the tag at 668 and the height at 700; two rows put the tag at 236 and the height at 268, or 240 without a tag.

Side marks, from a card or side box top, where `h` is the height:

| mark | y | use |
|---|---|---|
| `hi` | top + 20 | loopback exit on the lower card |
| `mid` | top + h/2 | side channel stub |
| `lo` | top + h - 20 | loopback entry on the upper card |

A 70-high card puts the marks at 20, 35 and 50; a 90-high side box at 20, 45 and 70; a 100-high box at 20, 50 and 80.

Baselines:

- 70-high card: title `y+26`, up to two description lines at `y+44` and `y+59`.
- 90/100-high side card: title `y+26`, up to three description lines at `y+44`, `y+59`, `y+74`.
- Tag text: `y+17`.

Do not change the 108 pitch. If a card needs more text, cut the text or split the step. A diagram carries up to seven main rows; the tag and side boxes do not count, and a longer path becomes two sections.

## 6. Card anatomy

A card is `<rect class="card">` or `<rect class="focus">` with `rx="3"`, plus `.t`: 1 to 4 words, sentence case, the actor or stage, no punctuation and no verbs in title case; and `.d`: the concrete mechanism, with real flags, endpoints, file names, sizes, no marketing, no restatement of the title, no trailing period. A 70-high card takes two description lines, a 90/100-high side card three. `focus` marks the component that does the work or coordinates the branch; one per diagram, with a 2 px accent border against 1.2 for a card.

Text limits, per line:

| element | usable px | practical characters | budget |
|---|---|---|---|
| main description | 434 | 72 | 65 |
| split description, 222 card | 186 | 31 | 28 |
| side description, 220 card | 186 | 31 | 28 |
| side description, 210 card | 176 | 29 | 26 |
| card title, every card | 204 | 28 | 24 |
| arrow caption | 241 | 44 | 42 |
| split caption | 113 | 20 | 18 |
| tag line | 434 | 86 | 78 |

SVG text does not wrap; an overlong line runs into the border. Every line is written three characters under its budget: main 62, split 25, side 25 or 23, title 21, caption 39 or 15, tag 75. The table keeps the hard limits, and a line that just fits is a rewrite. The title budget is 24 on every card; a 470 main card has more room but keeps the same limit.

## 7. Connectors

Solid arrows connect consecutive main cards. The caption states the condition, protocol or payload that crosses the boundary, and does not repeat either card title.

```html
<line class="arrow" x1="535" y1="100" x2="535" y2="128" marker-end="url(#flowHead)"/>
<text class="cap" x="549" y="118">first http(s) link wins</text>
```

| class | look | use |
|---|---|---|
| `arrow` | solid, 1.4, `--muted` | main path between cards |
| `arrow-a` | solid, 1.6, `--accent` | into or out of the focus card, zero to two per diagram |
| `dash` | dashed, 5 bar with a 4 gap, 1.2, `--muted` | side channel or alternate branch |
| `loop` | dotted, round 1.6, 6 apart, `--muted` | return edge |

Line and arrowhead are separate objects; the marker path carries the color. Pair `arrow` and `dash` with the muted marker, `arrow-a` with the accent marker. Marker ids are unique per page, prefixed by section (`vidHead`, `sumHead`). The examples in sections 7 and 10 use `flowHead` and `flowHeadA`; a second diagram on the page renames both with its own prefix.

Marker definition, once per color per diagram:

```html
<defs>
  <marker id="flowHead" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="7" markerHeight="7" orient="auto">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--muted)"/>
  </marker>
  <marker id="flowHeadA" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="7" markerHeight="7" orient="auto">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--accent)"/>
  </marker>
</defs>
```

## 8. Branch and loop patterns

Side input, dashed into the main column: `<path class="dash" d="M 250 173 H 290" marker-end="url(#flowHead)"/>`

Side output: `<path class="dash" d="M 770 399 H 796" marker-end="url(#flowHead)"/>`

A side input stops 10 px before the main card; a side output stops 4 px before the side box. A side stub uses `mid` at top + h/2 on 70-, 90- and 100-high boxes.

Exit branch with no return, such as a missing prerequisite: `<path class="dash" d="M 300 173 H 254" marker-end="url(#flowHead)"/>`

Fallback that rejoins a lower card: `<path class="dash" d="M 910 454 V 605 H 780" marker-end="url(#flowHead)"/>` with its `.side` label.

Loopback, a later card feeding an earlier one. Four lanes per side, 24 px inside the side box edge and 20 apart: left 226, 206, 186, 166; right 824, 844, 864, 884. The spine runs under the side box band and is written before the first card rect.

```html
<path class="loop" d="M 300 266 H 226 V 80 H 300" marker-end="url(#flowHead)"/>
```

That is card 3 (top 246) back to card 1 (top 30): out at `hi` 266, up lane 1, in at `lo` 80. The spine covers the rows between the cards and disappears under a side box that sits on them.

- Dashed is optional, alternate or side; dotted is a return; solid is the main path. A loopback runs upward only; a forward jump stays `dash`.
- Route around cards, never across them. Only a loop spine passes under a side box, by paint order. Labels stay 10 px from a card border.
- Lane 1 carries the shortest span, lane 2 the next; spans nest or stay disjoint.
- A loopback joins main cards: out of the lower card at `hi`, into the upper at `lo`; `mid` belongs to a side stub. Two connectors on one edge take different marks.
- The joined rows must be free of a side box on that side, and a spine passes at most one box.
- One loopback per lane, at most four per side; more than two per diagram reads better as two sections.
- An optional label names the returning payload in up to 12 characters, in the row gap nearest the arrowhead, 6 px from the spine, never over a card.

Split row, a decision card forking into two cards on the next row:

```html
<line class="arrow" x1="411" y1="208" x2="411" y2="236" marker-end="url(#flowHead)"/>
<text class="cap" x="425" y="226">musl target</text>
<line class="arrow" x1="659" y1="208" x2="659" y2="236" marker-end="url(#flowHead)"/>
<text class="cap" x="673" y="226">msvc target</text>

<rect class="card" x="300" y="246" width="222" height="70" rx="3"/>
<text class="t" x="318" y="272">Linux</text>
<text class="d" x="318" y="290">x86_64-unknown-linux-musl</text>

<rect class="card" x="548" y="246" width="222" height="70" rx="3"/>
<text class="t" x="566" y="272">Windows</text>
<text class="d" x="566" y="290">x86_64-pc-windows-msvc</text>
```

Two arrows leave the parent bottom at the card centres, 411 and 659, and enter the children at the same x. No horizontal fork line, no elbows. A merge back into a 470 card keeps the same pair, two arrows at 411 and 659 with captions at 425 and 673 where they add something. When one branch ends and only one continues, the gap carries one arrow at x=535 and one caption at x=549.

- The single column stays the default. A split needs a decision with two named outcomes, and the decision card is the focus.
- Both children leave the same row and are normal cards with a title and up to two description lines.
- Both take 28 characters, the 186 px width of a 222 split card, with text at 318 and 566.
- Captions sit at 425 and 673 and take 18 characters, so each stays inside x=790.
- The inner edges at 522 and 548 carry no connector. A loop attaches at the outer edge, x=300 or x=770, at a free mark.
- A side box may sit on a split row, one per side: the left box feeds the left card, the right box the right card.
- Split arrows stay muted, and take the accent only when the focus card is the decision and one branch is the main action.

## 9. Section copy

- h2 pattern: `subject: outcome`, lowercase, as in `video download: url to file`.
- The page title and the section titles are lowercase; only the user can ask for another case.
- Note: the rule that drives the diagram, not a walkthrough.
- Tag: the invariant or verdict shape in one line, as in `one run ends in one verdict: finished, failed rc, or stopped by escape`.
- Footer: what the paths share, or the one guarantee that holds across them.
- A planned step is marked planned; a proposed or rejected shape is a separate section marked not adopted, never a step in the current path.
- The copy follows the writing rules in SKILL.md; keys and literal input render in straight single quotes: 's', '0', 'ready'.

## 10. Diagram body

Start from `template.html`: theme tokens, toolbar, theme script, toolbar script and print rules. The block below is one section body for the diagram area; repeat it per diagram. No class on the section.

```html
<section>
  <div class="head">
    <h2>main path: start to finish</h2>
  </div>
  <p class="note">The rule that drives the diagram, in one or two sentences.</p>
  <svg viewBox="0 0 1040 268" role="img" aria-label="Start and work cards with one side channel">
    <defs>
      <marker id="flowHead" viewBox="0 0 10 10" refX="9" refY="5"
              markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--muted)"/>
      </marker>
      <marker id="flowHeadA" viewBox="0 0 10 10" refX="9" refY="5"
              markerWidth="7" markerHeight="7" orient="auto">
        <path d="M 0 0 L 10 5 L 0 10 z" fill="var(--accent)"/>
      </marker>
    </defs>

    <rect class="card" x="300" y="30" width="470" height="70" rx="3"/>
    <text class="t" x="318" y="56">Start</text>
    <text class="d" x="318" y="74">what arrives, and from where</text>

    <rect class="focus" x="300" y="138" width="470" height="70" rx="3"/>
    <text class="t" x="318" y="164">Work</text>
    <text class="d" x="318" y="182">the mechanism: flags, files, endpoints</text>

    <line class="arrow-a" x1="535" y1="100" x2="535" y2="128" marker-end="url(#flowHeadA)"/>
    <text class="cap" x="549" y="118">condition or payload</text>

    <rect class="card" x="40" y="138" width="210" height="70" rx="3"/>
    <text class="t" x="56" y="164">Side note</text>
    <text class="d" x="56" y="182">an optional channel,</text>
    <text class="d" x="56" y="197">kept to two lines</text>
    <path class="dash" d="M 250 173 H 290" marker-end="url(#flowHead)"/>

    <rect class="tag" x="300" y="236" width="470" height="26" rx="3"/>
    <text class="side" x="318" y="253">the invariant stated in one line</text>
  </svg>
</section>
```

For a decision, replace one row with a split row: two 222 cards at x=300 and x=548, two arrows at 411 and 659, captions at 425 and 673 of 18 characters. Section 8 holds the rules.

Below the last diagram the page has free space. Fill it only when the content needs it: a table, two tables side by side, a paragraph with its own header, an inline chart, or any mix. The only constraint is the content width; there is no class set and no further rule. `docs/sample-build-release.html` is one use.

## 11. Validation

The page is right when it follows the numbers in sections 5 to 8 and keeps `template.html` unchanged: head script, token block, toolbar, toolbar script and print rules. Check the written part by reading it once, by eye: geometry, arrows and captions, text baselines and budgets, the tag and viewBox height, the focus and accents, the loop lanes and the marker ids. Do not count, grep, diff or hash the page with commands, and do not compare it against the template; a check is a read, not a measurement. A diagram added to a page that already holds one needs only its own section checked. Take one light screenshot with `?mode=light` after the read.
Every defect the read or the shot shows gets one repair edit, and a defect that survives that edit is named in the reply to the user rather than chased in another pass; take one confirmation shot and stop. A map page follows the Check in freeform-maps.md, which checks the rendered map from whole-map screenshots and fixes layout defects by moving or resizing boxes or the canvas.

The template, the toolbar, the themes and the print view are fixed and checked once in the repository. Do not re-check them per page and make no PDFs or theme-by-theme renders; the page check is the read and the one light screenshot described above. Open the finished page once for the user; the user's eye is the last check.

## 12. Checklist

- [ ] ASCII only, LF endings, straight quotes, hyphen for dashes.
- [ ] One main, one h1, one sub, one empty footer that draws the closing rule; the h2 reads `subject: outcome` in lowercase.
- [ ] One or more sections, each with a head, a note and one SVG; `role="img"` and an aria-label on the SVG; no fixed width or height.
- [ ] Main column x=300 width 470, or two 222 cards at 300 and 548; pitch 108, height 70; viewBox `0 0 1040 H`; card and tag corners rx 3.
- [ ] Arrows and captions: one arrow at x=535 in a row gap, caption at x=549 at y+18; split arrows at 411 and 659, captions at 425 and 673; a merge back into one 470 card keeps the 411 and 659 pair, captions optional; if one branch ends, the gap holds one arrow at 535.
- [ ] Title at +26, descriptions at +44 and +59, a third line at +74 only on a 90/100 side card; text at x+18, or x+16 on a side box; one title per card.
- [ ] Budgets: written three under, main 62, split 25, side 25 or 23, title 21, caption 39 or 15, tag 75; the hard limits stay main 65, split 28, side 28 or 26, title 24 on every card, caption 42 or 18, tag 78.
- [ ] Up to seven main rows; side boxes 210 at x=40 and 220 at x=800, 70/90/100 high on a row or 20 lower; a side stub uses mid at top + h/2 and stops 10 px before the main card or 4 px before the side box.
- [ ] One focus card, zero to two accent connectors (`arrow-a`); `arrow` and `dash` use the muted marker, `arrow-a` the accent marker; `dash` for sides, `loop` for returns.
- [ ] Loop lanes at 226/206/186/166 and 824/844/864/884, four segments and upward, free marks, path before the cards; loop label 12 characters.
- [ ] Tag optional at 300, 470 wide, 26 high, last top + 98 with viewBox at tag y + 32, or last top + 102; tag text at y+17.
- [ ] Marker ids unique on the page, prefixed by section, and defined for every arrowhead.
- [ ] One theme for the page, no section class, no per-diagram colors; two inline scripts, template copied byte for byte; no external assets, network URLs or storage.
- [ ] Written part checked by reading; one light shot after the read, one repair edit and one confirmation shot; the page opened once for the user; no per-page theme, menu or print pass.

## 13. Toolbar and modes

`demo.html` is the reference implementation. Copy its toolbar, token blocks and scripts; do not invent a second control style.

- Fixed, 24 px high, 28 px inset, fill `var(--page-bg)`, no bottom divider; the back button sits at the left end and the other controls stay right aligned. Below 680 px the bar wraps to two rows, the controls first and the two sliders second; the print and back labels and the dividers drop away and main top padding rises to 66 px.
- Back button: at the left end of the bar, thin left arrow 1 px below centre plus lowercase `go back` at weight 300, 18 px high. The Navigation API decides whether an earlier entry exists and the button is disabled at opacity 0.4 when it does not. On a `file:` page that the API reports as the first entry, a `?via=1` marker on the arrival link and a `history.length` above 1 prove the Back entry, which covers Firefox local files where each file is its own origin. Browsers without the API fall back to `history.length`. It rechecks when the page is shown.
- Print toggle: auto width, 18 px high, printer icon plus `print friendly`, `aria-pressed`; active fill is the toolbar ink.
- Mode switch: 44 x 20 px, moon left, sun right, 16 px thumb, `aria-checked` true in light.
- Theme buttons: text plus a solid caret, 18 px high, 68 px minimum width, a menu below each.
- Brightness and saturation sliders follow the two theme buttons: an icon, a 48 px track with a 10 px thumb, and the step readout. Seven steps from -3 to +3; 0 is the shipped palette. Each step scales brightness by 8 percent and saturation by 15 percent, applied to the six theme values after the theme pick.
- The sliders change the applied palette only. The saved pick, the print palette and the link state are untouched, and a reload starts both at 0.
- A menu lists its mode's names in `role="menu"` rows with `menuitemradio` and the current name marked `aria-checked`. Picking one applies it and switches mode.
- Native `<button>` controls, so Enter and Space work. Opening a menu focuses its checked row; arrows move, Home and End jump, Escape closes the menu and returns focus to its button, a click outside closes it.
- `html[data-theme="light"|"dark"]` selects the mode and its list. Each mode remembers its own theme; the switch flips between the two picks.
- `html[data-print="on"]` forces the print tokens on a white page and leaves `data-theme` alone; off restores the previous mode.
- Initial mode comes from `prefers-color-scheme`, followed until the mode switch or a theme pick. No storage.
- Tokens live on `:root`; the theme script writes the six adjusted values and `--pick-ink` on every change, and print aliases its fixed values there too, so it wins without a cascade trick.
- One inline head script sets the initial `data-theme` before paint; one script before `</body>` holds the theme table, builds the menus, applies the theme and follows OS changes.
- A link to a local `.html` page carries the reader's state. The toolbar script writes `?mode=...&dark=...&light=...&via=1` into every local page link on load and after each pick, and reads those values on load. The query carries the mode and two names, never the six values; each page resolves them through its own theme table, so pages from different projects can keep the same names with different palettes. A page opened from an index therefore keeps the mode and both theme choices. The `via=1` marker records that the page arrived through a generated link and is what the back button reads on a local file in Firefox.
A user change rewrites the current history entry with the same query and keeps the marker through `history.replaceState`, so browser Back and a reload keep the pick. No storage; a link with no query opens on the OS mode and the default choices.

## 14. Index pages

A set of finished diagram pages and documents may open on one index page. It is a separate page type: copy `index.html` instead of `template.html`. Sections 1 to 13 keep their rules for the diagram pages the index links; this chapter covers the index itself.

Order: toolbar, h1, `.sub`, one or more page sections, zero or more document sections, then an empty footer that draws the closing rule. The subtitle is one sentence at 15 px on the muted ink, larger than the diagram page subtitle; it names the set and its reach and is the only intro. No second note sits under it.

A section opens with a `.head`, a lowercase h2 title with the accent rule naming its group, as in `sample pages` or `setup`, then its cards or its table. The title is the only label. Two to six entries per page section.

An entry is one link card:

```html
<a class="entry" href="page-one.html">
  <svg class="glyph" viewBox="0 0 104 56" aria-hidden="true" focusable="false">
    <rect x="2" y="20" width="24" height="16" rx="2"/>
    <rect x="40" y="20" width="24" height="16" rx="2"/>
    <rect x="78" y="20" width="24" height="16" rx="2"/>
    <path class="hot" d="M 6 20 V 10 H 98 V 20 M 52 10 V 20"/>
  </svg>
  <span class="name">Page one</span>
</a>
```

- `href` is the page file name. The toolbar script appends the theme query to every local `.html` link; do not write a query by hand.
- Name: 1 to 7 words, sentence case, up to 44 characters. No description: the glyph and the name carry the page.
- Glyph: 104 x 56, shapes between x 2 and 102 and y 4 and 52. Rects and paths only, no text. Muted stroke 1.4; zero or one `.hot` path in accent at 1.6. A few objects that suggest the page, not a legend.
- Documents: one section per group, the h2 title and a `.docs` table with `Document` and `Covers` columns, one row per file. The file name links the file. The table is laid out fixed with the first column at 32 percent, so the Document and Covers columns line up across every section on the page whatever the text is; a long name wraps inside its column instead of widening it.
- Split documents by subject once the list passes about six rows or covers more than one subject, as in `user manuals`, `setup`, `operation` and `reference`. Two to eight rows per table; a group below two rows joins its neighbour.
- The copy follows the writing rules in SKILL.md. A group name and a document name state their subject.
- The entries, glyphs and names are checked by reading against the bounds above. The template is fixed and checked in the repository; do not re-test the toolbar, both modes or print on the index. Open the index once for the user.
- Limits: an index lists pages; it does not explain them. No counts, badges, status rows or diagrams inside a glyph.

### Embedding a page

A finished diagram page can sit inside another HTML page, toolbar and theme included, as one iframe with no second copy. Place the line at the end of the host content, just before `</main>`:

```html
<iframe src="sample-one-diagram.html" title="DNS lookup flow" style="width:100%;height:1020px;border:1px solid #9a9a9a;margin-top:18px"></iframe>
```

- The embedded page sits in the host's folder or below it, because a page opened from `file://` frames only its own tree. `title` names it for a screen reader.
- Height comes from the viewBox, not from the eye: `330 + (iframe width - 42) * H / 1040`, rounded up to the next 20, where `H` is the viewBox height. The 330 is the page chrome outside the svg: main padding, title, subtitle, section head and note, with room for an optional footer. An 808-high diagram in a 926 px column lands on 1020.
- The box keeps the page's own toolbar and theme. The host's mode is not pushed into it, and the toolbar scrolls with the box, not the window.
- A host rebuilt from Markdown loses the line, so it is added again after conversion. No print variant and no second copy.

## 15. Runtime containers and label boxes

These rules apply to a flow page or a map page when the element appears. A flow page keeps its grid; a map page places the elements freely and the map guide covers the placement.

A stack is a large solid card that groups parts; it is not a runtime container. A runtime container is the Docker or Podman container that runs the workload.

- A stack and a nested panel use a solid 1.2 px `var(--line)` border, `rx="6"` for a stack and `rx="3"` for a panel; a focus stack keeps the shape and takes the 2 px accent border. A stack never gets a dashed border.
- A runtime container uses a `card` rect at `rx="3"` with `var(--line)`, `stroke-width="3"` and `stroke-dasharray="10 6"`. One dashed border per runtime container. The border is never the accent or focus colour.
- The runtime container's title sits inside the card; do not put a top-edge label on it. An inline label may name the runtime.
- A focus card is never a runtime container; mark the part inside that owns the state. The accent border marks one focus only.
- A connector stops before a runtime container border. To reach a box inside a stack, cross the stack border only at a gap between boxes.

The small label box is a `tag` rect with `.side` text: a top-edge label on a stack or focus card, an inline label inside a card, or a technology badge. It is not the flow tag, which carries the verdict line. It is the only text that is forced lower case.

| box | height | left/right | top/bottom | baseline |
|---|---|---|---|---|
| top-edge label | 26 | 12 | 6 | +16 |
| inline label | 22 | 8 | 4 | +15 |
| technology badge | 16 | 6 | 2 | +12 |

- Every small label box is lower case, including acronyms and product names. Card titles and descriptions keep their normal spelling.
- Size the box from the text: a top-edge label is text width plus 24, an inline label text width plus 16, and a technology badge is the fixed 26 x 16 shape with a short label such as `js`. At the 11.5 px label size, take the text width from the browser rendering and add the insets; check the fit on the screenshot and widen the box or parent when the text outgrows it.
- The box also keeps its left and right inset from the parent card: 12 px for a 26 px top-edge label and 8 px for a 22 px inline label. A label box flush with the parent's side is a defect. If the text does not fit inside the parent width minus twice the inset, widen the parent or shorten the label; never push the box to the edge.
- Keep one line. If it does not fit, widen the box or cut a word; never shrink the text, add an ellipsis or let the label leave its parent.
- A top-edge label carries the product and stack, or the stack name: `product   stack` with three spaces. A focus card label follows the same rule. An inline label carries one fact: a version, runtime, state or count. A badge names one technology.
- A label is not a sentence: no trailing period and no marketing line. Name a product stack with its current product name, not a repository folder or a superseded name.
