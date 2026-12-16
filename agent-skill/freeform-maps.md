# Freeform map mode

A map page keeps the simpleflow shell and drops the flow grid. The toolbar, the themes, print and the class names stay; the 108 px pitch, the 470 px column, the split rows and the lane numbers do not apply. Set `data-layout="freeform"` on the `html` element so the size and bold controls leave the map canvas at its base sizes and weights; page copy outside the SVG still follows them.

Use it when the subject is a system rather than a sequence: components side by side, stacks or zones inside a host, a runtime container inside its stack, parent and child relations, ownership, or a process set where several paths exist at once. The map is judged by its topology, so the canvas takes the room the system needs and may grow tall, wide or very large. Visual checking is the engine of this mode: screenshot rounds find cramped gaps, collisions and weak composition far faster and with better results than planning spacing on paper. Flow pages stay predetermined by the grid and do not need this loop. The writing rules in SKILL.md hold for every label, note and caption.

## What stays

- `template.html` copied as it is: head mode script, token block, toolbar, theme table, toolbar script and print rules.
- One `h1`, one `.sub`, one `<section>` per diagram or content block, and an empty `footer`.
- The classes `card`, `focus`, `tag`, `t`, `d`, `cap`, `side`, `dash`, `arrow`, `arrow-a` and `loop`; colours only through `var(--...)`.
- `role="img"` and an aria-label on every map SVG.
- Marker ids unique per page and prefixed by section.
- External links get `target="_blank" rel="noopener"`.
- The page opens from `file://`; no external assets.

The classes carry the colour roles: `card`, `tag` and stack rects fill `var(--card)` with `var(--line)` borders; `.t` uses `var(--ink)`, `.d` and `.side` use `var(--muted)`; connectors and captions use the muted marker; `focus` and at most two `arrow-a` connectors use `var(--accent)`. Never hardcode a fill or stroke.

A combined map with several systems may scope one theme from the template theme table to each system wrapper as custom properties; the classes still read `var(--...)` and no fill or stroke carries a literal colour.

## What is dropped

- The grid in style-manual section 5, the 28 px arrow gaps, the tag position and the 62/25/23 character budgets.
- The rule that one card per row is the main path.
- The split-row pattern; stacks are placed where the system needs them.
- The 1040 width cap and the flow page column.

Every section keeps a head and a note, including a section that holds a table or a block of links instead of a diagram. The h2 names what the section shows, as in `herdr: clients, core and machines` and `parts: who does what`; the note is one or two sentences and states the rule that drives the section.

## Freedom within the shell

The shell is fixed and the canvas is free within it. A map page can be a small 1040 x H diagram or a combined systems map of 6000 x 6000, or a 4K or 8K board made for a video or a presentation. Spread the layout out in height and restack the groups before making the canvas wider; a wider canvas is allowed when the content needs columns side by side.

When the viewBox is wider than the flow column, set that map page's `main` max-width to the viewBox width plus 40 px so the SVG draws at 1:1 at its native size. Never widen the viewBox without widening the page, because the SVG scales down and the text shrinks with it. The default 1040 x H fits a small map; any other W x H follows the same rule.

Use grey layers from the theme's own values to make the drawing stand out: tint `var(--line)`, `var(--muted)` or `var(--page-bg)` with opacity in backdrops, bands, water or poster frames behind cards and tags. Theme tints carry through dark and light modes and add no new colour.

A combined map can put several environments on one page. Each system takes one theme from the ten and draws it as a themed panel on a shared neutral grey field: the system's background, card fill, borders, text and accent come from the six values of that theme, so one theme stays whole inside one system. The six values come unchanged from the template's theme table. The shell toolbar, page title and section heads keep the page theme.

When roles, owners or states crowd a drawing, split the map into two sections or move the detail to a table below the map. The table frees room on the drawing and keeps the map readable.

## Layout first

Plan the parts, the groups and the relations before writing coordinates. The layout follows the system, and the page follows the layout.

- List the parts, the owners, the start order and the relations first. Read the current source before drawing, not memory or an older map.
- Group related parts into stacks and zones, and choose the reading order, usually top to bottom then left to right.
- Find the busiest gap, the gap with the most relations and labels, and give it the most room. A quiet gap can stay narrow. Decide the connector corridors before any line is drawn.
- Choose the canvas from the layout: height grows with the content; width grows only when the content needs columns side by side. Spread out in height and restack groups before the canvas gets wider.
- Size every box and stack from its content and entries. A stack grows with its children plus its inner spacing; a box that holds several lines or receives several connectors is taller. Keep the label boxes as section 15 defines them.
- Place the boxes first, then the connectors, then the labels. Reserve room in each gap for every connector and its label. Place a label along a straight run, beside its own line, with clear air on all sides and away from elbows, arrowheads, box borders and other lines. Keep text inside its box with padding on every side; a glyph that touches a box wall is a defect.
- Fix cramped space by layout: move or resize boxes, grow a gap, widen the page together with its viewBox, split the map into two sections, or move detail to the table below. Never shrink text, squeeze a label into a narrow gap or bend a connector around cramped boxes. If one layout change leaves a region cramped, restructure it.

## Stacks and runtime containers

Section 15 of the style manual holds the border, inset and lower-case rules for stacks, runtime containers and small label boxes. This guide adds the map placement.

- A stack is a large solid `card` at `rx="6"`; it groups parts and is not a runtime container. A nested panel is a `card` at `rx="3"`, with a `t` title at +32 and `d` lines at +56 and +71.
- Leave a clear gutter between stacks for the connectors and labels that cross it. A quiet gutter can stay narrow and the busiest gutter gets the most room.
- Every stack carries a top-edge label, and sibling stacks all carry one.
- A runtime container is the Docker or Podman box; it uses `rx="3"` and the one 3 px dashed `var(--line)` border. Its title sits inside; it gets no top-edge label. An inline label may name the runtime.
- Mark one `focus` card: the part that owns the state or coordinates the map. The focus border is the only accent border, and a runtime container never takes it.
- A connector stops before a runtime container border. To reach a box inside a stack, cross the stack border only at a gap between boxes.
- Pick the viewBox from the layout: `viewBox="0 0 W H"`, and build both W and H from the content. The viewBox ends below the lowest box and its label.
- A 10 x 10 `tag` square marks an entry in a folder container; its `d` label starts 20 px right of the square. A technology badge such as `js` is a 26 x 16 `tag` with `side` text.
- Chips are 32 or 56 px high `card` rects: a 32 px chip carries one `d` line, a 56 px chip a `t` title and a `d` line.

## Connectors

- Solid `arrow` for the main relation; dashed `dash` for a side or alternate relation; dotted `loop` for a return. Use at most two accent `arrow-a` connectors, and only around the focus card.
- A connector starts and ends on a box border and touches both boxes. A line that ends in empty space is not a connection, and a short stub that stops before the opposite box is a defect.
- Route connectors between boxes. Do not run a connector through a stack's interior; cross a stack border only to reach a box inside it, at a gap between boxes. Never cross a runtime container border.
- One lane carries one relationship. When both directions use the same protocol, draw one path with two outward arrowheads: a start marker with `orient="auto-start-reverse"` and an end marker. When the directions use different protocols, draw two lines 16 px apart, each with its own marker and label.
- Name the protocol, the payload or the condition in one `.cap`. Do not repeat either box title. Keep the wire line and the `api:` line stacked where the map shows both.
- Route around boxes and labels. A connector that crosses a box or a label is a defect.
- Marker ids are unique per page and prefixed by section. A second diagram gets a second prefix.
- A loopback runs upward only. A forward jump stays dashed.
- When a shared group appears in two maps on one page, a change to it moves both maps and both are checked in their screenshots.

## Copy

The writing rules in SKILL.md hold for every line here.

- Read the current source first: list the parts, the owners, the start order and the current state before drawing. Do not draw from memory or from an older map.
- A label names the part. A line beside it adds something the label does not say: a count, a path, a host, a flag, an observed behaviour. If there is nothing of that kind, the line stays empty.
- Card titles are sentence case and keep the product's spelling; only the small label box is forced lower case.
- Use the product's own name: `Herdr desktop app`, `herdr-core`, `hc`. A generic word such as "the window" or "the core" loses the distinction the map exists to show.
- A fact about the product stays true of the product; do not describe the layout as if it were behaviour.
- The main map shows the current shape. A planned part is marked `planned` in its own card or label. A proposed or rejected shape is a separate section marked `not adopted` or `alternative`; it never sits in the main map as if it were the decision. Do not add a dated decision trail.
- Diagram labels use plain names: `gatehouse commands`, `root folders`, `starts first and supervises the stack`. Do not use placeholders such as `gatehouse <verb>`, compressed pairs such as `first started / demand, release / optional`, or wording that needs the table to decode.
- Put a parts table below the map when the roles, owners or states do not fit on the drawing without crowding it. Name the columns for what they hold and keep the rows in map order. A table is not a dashboard.
- A link names what the target page covers.

## Check

Visual checking is the heart of freeform map mode. A few rounds of whole-map screenshots and close crops are faster and give better results than spacing arithmetic. The rendered page at 100% zoom is the measurement; do not work out spacing on paper or build a number table. Flow pages stay predetermined by the grid and do not need this loop.

1. Render the page in light mode with `?mode=light` and capture the whole map in one screenshot. Use a window wide enough for the page column so the map draws at 1:1 when the screen allows it. On a page with several maps, capture each map.
2. Look at the complete image before editing: the densest region, box gaps, tag and inner padding, connector corridors, empty canvas and overall balance. If a region looks cramped, treat it as a layout defect.
3. Take a close view at 100% of the densest region: connector endpoints, arrowheads, label clearance from lines and borders, text inside boxes clear of every wall, and the wording of every label.
4. Fix every defect the screenshots show in the next round by layout: move or resize boxes, widen gaps, widen page and viewBox together, split the map, or move detail to the table below. A nudged label or a bent line inside a cramped gap is not a fix.
5. Take a new whole-map screenshot and look at it again. If the same region is still cramped after one layout change, restructure it. Repeat until the screenshot reads clean, then open the page once for the user and name anything that remains.

Read the screenshots against these structural rules: stack borders are solid; the runtime container has one 3 px dashed `var(--line)` border; focus is the only accent and is not a runtime container; every small label box is lower case, uses its row in section 15 and keeps its left and right inset from the parent, so no box sits flush with a side; connectors sit in the gaps and cross no box or label; the viewBox ends below the lowest element; and no stale name or proposed shape reads as current.

The check uses light mode only, takes no PDF and makes no theme-by-theme pass. Open the page once for the reader when the shot is clean.
