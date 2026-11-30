# Maps and topologies

A map page keeps the simpleflow shell and drops the flow grid. The toolbar, the themes, print and the class names stay; the 108 px pitch, the 470 px column, the split rows and the lane numbers do not apply.

Use it when the subject is a system rather than a sequence: components side by side, containers inside containers, one core with clients around it. The map is judged by its topology, so the drawing may take the room the system needs; the writing rules in SKILL.md hold for every label, note and caption.

## What stays

- `template.html` copied as it is: head mode script, token block, toolbar, theme table, toolbar script and print rules.
- One `h1`, one `.sub`, one `<section>` per diagram or content block, and an empty `footer`.
- The classes `card`, `focus`, `tag`, `t`, `d`, `cap`, `side`, `dash`, `arrow`, `arrow-a` and `loop`; colours only through `var(--...)`.
- `role="img"` and an aria-label on every map SVG.
- Marker ids unique per page and prefixed by section.
- External links get `target="_blank" rel="noopener"`.
- The page opens from `file://`; no external assets.

## What is dropped

- The grid in style-manual section 5, the 28 px arrow gaps, the tag position and the 62/25/23 character budgets.
- The rule that one card per row is the main path.
- The split-row pattern; containers are placed where the system needs them.

Every section keeps a head and a note, including a section that holds a table or a block of links instead of a diagram. The h2 names what the section shows, as in `herdr: clients, core and machines` and `parts: who does what`; the note is one or two sentences and states the rule that drives the section.

## Laying out

Pick `viewBox="0 0 1040 H"` and build the height from the content. A workable order:

1. Title band: 60 px, the page title centred horizontally in `t` at 26 px with letter spacing.
2. Containers as large `card` rects, or `focus` for the one that owns state, `rx="6"`, 40 px apart horizontally and 50 px vertically.
3. A label pill: a `tag` rect 26 px high overlapping the container's top edge, with `side` text carrying the product name and its implementation, as in `herdr-app   rust . gpui`.
4. Inside a container, nested `card` rects with `rx="3"` for panels, a `t` title at +32 and `d` lines at +56 and +71; a tall panel groups or spaces its lines as the content needs.
5. Chips are 32 or 56 px high `card` rects for hosts, terminals or items: a 32 px chip carries one `d` line, a 56 px chip a `t` title and a `d` line.
6. A 10 x 10 `tag` square marks an entry in a folder container; its `d` label starts 20 px right of the square.
7. A technology badge such as `JS`: a 26 x 16 `tag` rect with `side` text.

The map title carries the one inline text style, 26 px with letter spacing. A table in the free space carries its own inline styles, because the template has no table class.

Connectors go between containers, never through them. Keep each arrow 4 px inside its gap; a two-way pair sits 16 px apart, each `dash` with `marker-end`. Name the protocol in the container pill where it fits (`remote machines   ssh`); when the pill carries a product and its stack, put the protocol in one `cap` on the gap (`socket, json`).

Mark the component that owns state with `focus`. On a system map that is normally the core; the client does not own the state.

## Copy

The writing rules in SKILL.md hold for every line here.

- A label names the part. A line beside it adds something the label does not say: a count, a path, a host, a flag, an observed behaviour. If there is nothing of that kind, the line stays empty.
- Never define a word the reader already knows.
- Use the product's own name: `Herdr desktop app`, `herdr-core`, `hc`. A generic word such as "the window" or "the core" loses the distinction the map exists to show.
- A fact about the product stays true of the product; do not describe the layout as if it were behaviour.
- A link names what the target page covers.

## Example

`sample-topology.html` beside this file is the reference: a 1040 x 680 map with the desktop app as a container holding spaces, agents, tabs, pane and status panels, each with a JS badge; the config folder to its right with a dashed arrow into the app; herdr-core below with three terminal chips; remote machines to its right with two host chips; two-way dashed links between app and core and between core and machines; `socket, json` on the first link.

Below the map the same page carries a table of parts, because the roles do not fit on the drawing without crowding it.

## Check

Read the page once: container edges do not cross, every connector ends inside a gap, every label sits inside its rect and every caption inside its gap, the viewBox ends below the lowest element. Open it once for the reader. No screenshots, no theme-by-theme pass.
