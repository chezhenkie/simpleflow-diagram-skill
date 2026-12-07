# Freeform map mode

A map page keeps the simpleflow shell and drops the flow grid. The toolbar, the themes, print and the class names stay; the 108 px pitch, the 470 px column, the split rows and the lane numbers do not apply.

Use it when the subject is a system rather than a sequence: components side by side, stacks or zones inside a host, a runtime container inside its stack, parent and child relations, ownership, or a process set where several paths exist at once. The map is judged by its topology, so the drawing may take the room the system needs; the writing rules in SKILL.md hold for every label, note and caption.

## What stays

- `template.html` copied as it is: head mode script, token block, toolbar, theme table, toolbar script and print rules.
- One `h1`, one `.sub`, one `<section>` per diagram or content block, and an empty `footer`.
- The classes `card`, `focus`, `tag`, `t`, `d`, `cap`, `side`, `dash`, `arrow`, `arrow-a` and `loop`; colours only through `var(--...)`.
- `role="img"` and an aria-label on every map SVG.
- Marker ids unique per page and prefixed by section.
- External links get `target="_blank" rel="noopener"`.
- The page opens from `file://`; no external assets.

The classes carry the colour roles: `card`, `tag` and stack rects fill `var(--card)` with `var(--line)` borders; `.t` uses `var(--ink)`, `.d` and `.side` use `var(--muted)`; connectors and captions use the muted marker; `focus` and at most two `arrow-a` connectors use `var(--accent)`. Never hardcode a fill or stroke.

## What is dropped

- The grid in style-manual section 5, the 28 px arrow gaps, the tag position and the 62/25/23 character budgets.
- The rule that one card per row is the main path.
- The split-row pattern; stacks are placed where the system needs them.

Every section keeps a head and a note, including a section that holds a table or a block of links instead of a diagram. The h2 names what the section shows, as in `herdr: clients, core and machines` and `parts: who does what`; the note is one or two sentences and states the rule that drives the section.

## Stacks and runtime containers

Section 15 of the style manual holds the border, inset and lower-case rules for stacks, runtime containers and small label boxes. This guide adds the map placement.

- A stack is a large solid `card` at `rx="6"`; it groups parts and is not a runtime container. A nested panel is a `card` at `rx="3"`, with a `t` title at +32 and `d` lines at +56 and +71.
- Place stacks 40 px apart horizontally and 50 px vertically. Every stack carries a top-edge label, and sibling stacks all carry one.
- A runtime container is the Docker or Podman box; it uses `rx="3"` and the one 3 px dashed `var(--line)` border. Its title sits inside; it gets no top-edge label. An inline label may name the runtime.
- Mark one `focus` card: the part that owns the state or coordinates the map. The focus border is the only accent border, and a runtime container never takes it.
- A connector stops before a runtime container border. To reach a box inside a stack, cross the stack border only at a gap between boxes.
- Pick `viewBox="0 0 1040 H"` and build the height from the content. The viewBox ends below the lowest box and its label.
- A 10 x 10 `tag` square marks an entry in a folder container; its `d` label starts 20 px right of the square. A technology badge such as `js` is a 26 x 16 `tag` with `side` text.
- Chips are 32 or 56 px high `card` rects: a 32 px chip carries one `d` line, a 56 px chip a `t` title and a `d` line.

## Connectors

- Solid `arrow` for the main relation; dashed `dash` for a side or alternate relation; dotted `loop` for a return. Use at most two accent `arrow-a` connectors, and only around the focus card.
- Route connectors between boxes. Do not run a connector through a stack's interior; cross a stack border only to reach a box inside it, at a gap between boxes. Never cross a runtime container border.
- A two-way pair uses two lines 16 px apart, each with its own marker.
- Name the protocol, the payload or the condition in one `.cap`. Do not repeat either box title.
- Route around boxes and labels. A connector that crosses a box or a label is a defect.
- Marker ids are unique per page and prefixed by section. A second diagram gets a second prefix.
- A loopback runs upward only. A forward jump stays dashed.

## Copy

The writing rules in SKILL.md hold for every line here.

- Read the current source first: list the parts, the owners, the start order and the current state before drawing. Do not draw from memory or from an older map.
- A label names the part. A line beside it adds something the label does not say: a count, a path, a host, a flag, an observed behaviour. If there is nothing of that kind, the line stays empty.
- Card titles are sentence case and keep the product's spelling; only the small label box is forced lower case.
- Use the product's own name: `Herdr desktop app`, `herdr-core`, `hc`. A generic word such as "the window" or "the core" loses the distinction the map exists to show.
- A fact about the product stays true of the product; do not describe the layout as if it were behaviour.
- The main map shows the current shape. A planned part is marked `planned` in its own card or label. A proposed or rejected shape is a separate section marked `not adopted` or `alternative`; it never sits in the main map as if it were the decision. Do not add a dated decision trail.
- Put a parts table below the map when the roles, owners or states do not fit on the drawing without crowding it. Name the columns for what they hold and keep the rows in map order. A table is not a dashboard.
- A link names what the target page covers.

## Example

`sample-topology.html` beside this file is the reference: a 1040 x 680 map with the desktop app as a stack holding spaces, agents, tabs, pane and status panels, each with a js badge; the config folder to its right with a dashed arrow into the app; herdr-core below with three terminal chips; remote machines to its right with two host chips; two-way dashed links between app and core and between core and machines; `socket, json` on the first link.

Below the map the same page carries a table of parts, because the roles do not fit on the drawing without crowding it.

## Check

Read the page once, by eye: stack borders are solid; the runtime container has one 3 px dashed `var(--line)` border; focus is the only accent and is not a runtime container; every small label box is lower case, uses its row in section 15 and keeps its left and right inset from the parent, so no box sits flush with a side; connectors sit in the gaps and cross no box or label; the viewBox ends below the lowest element; and no stale name or proposed shape reads as current.

Then take one light screenshot with `?mode=light` and inspect the same list. Fix every defect the read or the shot shows in one edit and take a second shot. If defects remain, one second edit and a third shot; then stop and report what is left. Never edit from a shot you have not looked at, never fix one defect per shot, and make no aesthetic change, no new element and no colour tweak. No theme-by-theme pass, no PDF. Open the page once for the reader.
