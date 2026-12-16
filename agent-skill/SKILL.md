---
name: simpleflow
description: "Build a flow diagram as one standalone HTML page: one vertical main path, optional side channels, and a fixed toolbar with ten themes, light/dark switching and a print-friendly light theme already wired up. Built for repeatability: the template carries every repeated decision, so the agent writes only the cards and captions in one pass, and output stays consistent and short. Use when asked for a process flow, request path, pipeline, decision flow, state or lifecycle flow, a system map or topology, or to restyle an existing flow diagram to this style. It also builds an index page that lists several diagrams and documents, with small inline SVG glyphs and the same toolbar."
license: MIT
---

# simpleflow diagram

One self-contained `.html` page per topic, or one page with several diagrams. Start from [template.html](template.html): the layout, the themes, the mode switch and the print view are already in it. A folder of finished pages and documents can open on [index.html](index.html), a second template with link cards and a document table.

## Page types

- Diagram page: copy `template.html`; the workflow below applies.
- Index page: copy `index.html`; manual section 14 applies. It lists the diagram pages and documents of one folder in sections by subject: one link card each with a small inline glyph and its name, no description, and a document table per group. The mode and both theme names travel in every local page link.
- Embedded page: one finished page can sit inside another HTML page as one iframe placed before the host's closing `</main>`. It keeps its own toolbar and theme, sits in the same folder or below, and takes a height from manual section 14. No second copy.

## freeform map mode

A map page starts from `template.html` and drops the flow grid. Use it when the subject is a system rather than a sequence: stacks or zones inside a host, a runtime container inside its stack, components side by side, a core with its clients. The map is judged by its topology, so the canvas takes the room the subject needs: spread out in height first, widen when columns need it, and use a larger board for a combined systems map or a video or presentation frame. Several systems on one page may each carry one theme from the nine on a grey field.
Visual checking is central to map pages. The rendered screenshot at 100% is the measurement, and whole-map screenshot rounds find cramped gaps, collisions and weak composition far faster than spacing arithmetic. Flow pages stay predetermined by the grid and do not need this loop.
The writing rules below hold for every label, note and caption. [freeform-maps.md](freeform-maps.md) carries the layout, theme and check rules, and manual section 15 holds the runtime container and label box rules.

## Goals

- The same result every run. Copy the template, the theme table and the scripts; the grid, the toolbar and one of ten fixed themes do not change.
- A small written part. Write only the page copy and the diagram cards; the template is copied, not rebuilt.
- One pass. No colour or layout decisions, no second draft.

Do not choose colors or restyle controls; the page follows whichever theme the reader picks.

The full contract lives in [style-manual.md](style-manual.md). [demo.html](demo.html) is the same template with one filled diagram.

## Writing rules

The page copy follows these writing rules: the subtitle, the group names, the entry names, the document rows, the labels and a footer where one is used. They hold for this skill, its manual, the README, the changelog and every page it writes.

- Plain English for a competent colleague: short sentences, concrete verbs, real names. Cut jargon and abstract placeholders such as "the reader", "the parts", "the value" or "the surface".
- Write only what exists, named as it exists: every noun resolves to a file, field, flag, process, command or person in the source, and every sentence says what that object does. A word with no object behind it is not written.
- Keep specifications in the specsheet. A changelog says what changed, with no dates, decision history or version narrative. READMEs and manuals say what the thing does.
- Keep only what is needed: names, paths, flags, counts, behaviour. Length follows the content, not an earlier draft.
- Every line needs a fact behind it. An empty field is a valid result.
- Name files, processes, messages and recipients exactly. No taglines, slogans, "X, not Y" contrasts, fragments or sales comparisons.
- Write full sentences with a subject and a verb. Do not chain verbs without a subject.
- Files: 700 characters maximum per line, wrapped at a sentence end, else at a comma, semicolon or colon, else at a space. Blank lines separate paragraphs. ASCII only: 0x20 to 0x7E, newline and tab. Straight quotes, hyphen for dash, no arrows, bullet symbols, box characters or emojis.
- No broken paragraphs.

## Workflow

1. Read `style-manual.md` before writing; it carries every number and rule the page needs. Copy `template.html` to `<topic>-flow.html` in the workspace root unless the user or project rules name another folder. Copy the template as it is. Replace the title and subtitle, then insert diagram sections at the marked space. `demo.html` is an optional filled example.
2. Keep the page template as it is: head script, token block, toolbar, toolbar script and print rules. Change only the page copy and the diagram bodies.
3. Fill the copy in two edits. The first replaces the title, h1 and p.sub; the second inserts every diagram section at the marked space in order, head with the h2 title, p.note and svg. Use the diagram body in manual section 10. The space below the diagrams is free for material that does not fit in cards; the width is the page column. Do not edit one section at a time and do not rewrite the whole page, because edits keep the template byte for byte; a further edit is only for a defect found in the read.
4. Keep the grid in manual section 5: main column, pitch, card heights, tag, side boxes, split row and merge.
5. Fill text within the manual section 6 budgets, written three characters under each limit.
6. Mark one focus card and zero to two accent connectors per diagram. Solid for the main path, dashed for side channels, dotted for returns.
7. Check the written part by reading it once, by eye, against the manual section 12 checklist; manual section 11 holds the check rules. On a page that already holds a diagram, read only the new section. Take one light screenshot with `?mode=light` after the read. Every defect the read or the shot shows gets one repair edit, and a defect that survives it is named in the reply to the user; take one confirmation shot and stop.
A map page follows the Check in freeform-maps.md: take whole-map screenshots in light mode, inspect the complete image and 100% crops, fix layout defects by moving or resizing boxes or the canvas, and re-shoot until the rendering reads clean. Open the page once when it is done; if it is already open, let the user refresh.
8. After the user has viewed the page, ask whether the diagram file can be deleted. Do not delete it unasked.

## Themes and modes

- One theme covers the page and every diagram on it. Sections carry no class, no token block and no color of their own.
- The reader picks the theme from one `theme` menu: `print friendly` on top, then five dark names and four light names in two groups, each mode remembering its own choice.
- The mode switch chooses light or dark and starts from the OS preference. `print friendly` is the light theme `print` with a white page, black ink and grey rules; printing any theme hides the toolbar, resets the main padding inside a 12 mm margin and keeps the selected colors and typography.
- A link between pages carries the mode, both theme names, boldness and size, never the six values. Each page resolves the names through its own table, so pages from different projects can share the choice while each keeps its own palette. A user change rewrites the current history entry, so Back and a reload keep the pick.
- Brightness and saturation sliders adjust the applied palette in seven steps; boldness and size set the text weight and scale. The sliders never change the saved pick, and boldness and size travel in links without stopping OS mode following.
- Never hardcode a fill or stroke outside the template's classes and `var(--...)` tokens.

## Hard rules

- ASCII only. Straight quotes, hyphen for dash, no arrows, bullets or other Unicode.
- One `h1`, one `.sub` and one empty `footer` that draws the closing rule. Footer text is optional.
- Inline scripts are limited to the head mode script and the toolbar script. No external JavaScript, CSS, fonts, images or icon sets. Must open from `file://`.
- Toolbar: fixed, 24 px high, page background fill, no divider. Back button with a thin left arrow and lowercase `go back` at the left end, disabled until the tab has an earlier page; the other controls right aligned: mode switch, one `theme` foldout with `print friendly`, five dark names and four light names, a standalone brightness slider, and an `adjust` foldout with saturation, boldness and size. Native controls, keyboard operable, labeled.
- Colors only through `var(--...)`. Tokens live on `:root`; the print override comes last.
- Marker ids unique per page, prefixed by section. Pair each line class with the matching arrowhead.
- Open a finished page once for the user. On a flow page take one light screenshot after the read with `?mode=light`, fix what it shows in one edit and take one confirmation shot. On a map page follow the Check in freeform-maps.md: the rendered page is the measurement, the whole map and 100% crops are inspected, layout defects are fixed by moving or resizing boxes or the canvas, and the map is re-shot until clean. No theme-by-theme renders, no PDFs; the template is checked in the repository, not on every page.

## Files

- `style-manual.md`: file contract, theme rules, type scale, grid, card anatomy, connectors, branch and loop patterns, diagram body, validation, checklist, toolbar rules, index pages and embeds.
- `freeform-maps.md`: freeform map layout, canvas, theme, copy and screenshot check rules.
- `template.html`: page template to copy; theme table, toolbar, print rules and one marked space for the diagram, no diagram content.
- `index.html`: index template to copy; grid of link cards with inline glyphs, documents table, same toolbar. Fill the marked copy spaces.
- `demo.html`: filled reference page with the toolbar, one card payment diagram and the print theme.

## Limits

More than seven main rows: split into two sections. Text that does not fit the budgets: cut it or split the step. Do not invent fills, sizes or spacing outside the manual. An index lists pages; it is not a dashboard and carries no counts or status.
