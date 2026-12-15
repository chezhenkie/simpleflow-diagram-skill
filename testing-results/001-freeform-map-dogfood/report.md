# Freeform map dogfood test

[![Beluga Deep v2 poster](sample-free/agent-a/beluga-deep-v2-light.png)](sample-free/agent-a/beluga-deep-v2.html)

## Summary

Two runs of two parallel fresh agents each built freeform map pages from the installed simpleflow skill. The baseline run used minimum prompts and the skill still carried `sample-topology.html`. The sample-free run removed that file from the installed payload and gave both agents one creative prompt asking for a showpiece with unusual elements.

Baseline verdict: Agent A was terrible because it took the per-system theme example literally and themed the page out; Agent B was boring but functional and showed that the wider canvas works while staying shallow in height.

Sample-free verdict: both agents produced poster-grade illustrated cutaway maps of the fictional research vessel Beluga Deep. The owner reviewed both in Firefox, confirmed the toolbar and themes worked across the whole page, and judged Agent A the clear winner for its smart use of theme-tinted greys and poster composition. Agent B's result was deleted after review at the owner's request, so only Agent A's page and screenshot are retained here.

## Skill states

- Baseline run: commit `d3ec205`. Payload had seven files including `sample-topology.html`; freeform guide had the per-system theme example and the sample reference; checks 483.
- Sample-free run: commit `1de105e`. Payload has six files; `sample-topology.html` is gone from the skill and stays only as `docs/sample-topology.html`; the per-system theme example remains in the guide; checks 479.
- The two variables changed together between runs: the prompt changed and the sample file was removed. This is a contrast between two conditions, not a controlled single-variable experiment.
- No skill file was edited while either run was live.

## Prompts

All prompts are repeated verbatim below with machine paths genericized as `<installed-skill-dir>` and `<workspace>`. The same texts are in `prompts/`.

### Baseline Agent A

```text
You are building a test page with the simpleflow skill installed at <installed-skill-dir>. Read SKILL.md there first, follow its workflow for a freeform map page, and read freeform-maps.md and style-manual.md section 15 as the skill directs.

Subject: three deployment environments shown on one page, each environment as its own system in its own theme from the nine on the shared neutral grey field; the page shell keeps its own theme. Facts:
development: browser -> web app (http); web app -> api (json); api -> sqlite (sql); api -> local disk (uploads).
staging: browser -> edge proxy (https); edge proxy -> api (http); api -> postgres (sql); api -> redis cache (cache reads); api -> mail catcher (smtp).
production: dns -> load balancer (A record); load balancer -> api (http); api -> postgres primary (sql); postgres primary -> postgres replica (streaming); api -> redis cache (cache reads); api -> job queue (enqueue); job queue -> worker (dequeue); worker -> object store (uploads).

Use only these parts and relations; write labels in plain words. Save the finished page at <workspace>/scratch/dogfood/agent-a/environments.html. Follow the skill's check including the screenshots it requires in a real browser, open the page once when done, and do not edit any other files. Reply with the file path and a short note of what the screenshot check showed and changed.
```

### Baseline Agent B

```text
You are building a test page with the simpleflow skill installed at <installed-skill-dir>. Read SKILL.md there first, follow its workflow for a freeform map page, and read freeform-maps.md and style-manual.md section 15 as the skill directs.

Subject: one container platform map with these parts and relations:
users -> ingress (https); ingress -> api (http); ingress -> admin ui (https); api -> postgres primary (sql); postgres primary -> postgres replica (streaming); api -> redis cache (cache reads); api -> job queue (enqueue); job queue -> worker (dequeue); worker -> object store (uploads); api -> object store (signed urls); api -> metrics (counters); scheduler -> job queue (scheduled jobs).

Use only these parts and relations; write labels in plain words. Save the finished page at <workspace>/scratch/dogfood/agent-b/platform.html. Follow the skill's check including the screenshots it requires in a real browser, open the page once when done, and do not edit any other files. Reply with the file path and a short note of what the screenshot check showed and changed.
```

### Sample-free Agent A and Agent B

Both agents received this prompt; only the output path differed (`<agent>` is `agent-a` or `agent-b`).

```text
Use the simpleflow skill installed at <installed-skill-dir>. Read SKILL.md first and follow its freeform map mode rules (freeform-maps.md and style-manual.md section 15).

Create a freeform map page that is a showpiece: a cutaway map of an eccentric ocean research vessel, the Beluga Deep, during a night dive. Go all out. Be creative. Add unusual elements and a surprising layout: the hull, bridge, dive bay, wet lab, galley, engine room, sonar dome, sample freezer, moon pool, and the expedition crew's routines, with the routes people, samples, power and data take through the ship. Make it feel like a poster someone would frame, while staying inside the skill's shell, themes, classes and writing rules. Use only the facts you invent for the page; keep labels plain and concrete.

Save the page at <workspace>/scratch/dogfood2/<agent>/beluga-deep.html. Follow the skill's full workflow and visual check with real browser screenshots; open the page once when done; do not edit any other files. Reply with the file path and what the screenshot check showed and changed.
```

## Baseline run

Agent A's baseline artifacts were deleted after review at the owner's request. Agent B's first-run `platform.html` was restored from the original agent session and kept in `baseline/agent-b/` with a light screenshot; details are recorded in `baseline/notes.md`.

- Agent A: one 1240 x 1880 SVG with 20 parts and 17 relations, three themes (`ayu`, `solarized`, `harbor`) scoped per system, 19 hex values in the body, `main` at 1280 px. Its screenshot check found one defect and fixed the grey field and a note. Owner verdict: terrible, themed out completely.
- Agent B: 1280 x 570 map with 12 parts and 12 labelled links, one light theme, `main` at 1320 px; the screenshot check needed no repair. Owner verdict: boring but functional; it showed width works at 1:1 but stayed narrow in height.
- Baseline outcome: the per-system theme example encouraged palette overload and literal theme values in the body; the freeform guide's simple card layout produced a neat, compact map with no visual ambition.

## Sample-free run

Agent A's retained page kept the template scripts byte for byte. Its style block differs from the template only in `main` max-width (1760 px). It is ASCII with LF endings, has one h1 and an empty footer, contains no hex values in the body, and has three sections: a map, a routes section and a routines section. A whole-page light screenshot captured at 1800 px wide is stored beside the page. Agent B produced a second 1620 x 1280 cutaway; the owner judged Agent A the clear winner and asked to delete Agent B's result, so its page and screenshot are not retained.

### Agent A

- Page: `sample-free/agent-a/beluga-deep.html`, 88,430 bytes, viewBox 1720 x 1220 for the hull cutaway and 1720 x 570 for the routes section, `main` max-width 1760 px.
- Composition: a framed night cutaway with a title cartouche and legend, sky, moon, hull rooms as ten labelled stacks, moon pool, dive bay as focus, divers, whales, fish, sonar dome, engine room and a separate routes section with people, samples, power and data columns, plus a crew watch table with next-due times.
- Screenshot check: found and fixed tight caption-to-arrowhead spacing, bubbles crossing the diver caption, a tether crossing fins, an ambiguous vent and pew, and a lemon tree that read as a face; also resized top-edge labels to measured text widths. Final whole-page and 100 percent crops read clean.
- Owner verdict: loved it; opened in Firefox and reacted as a banger; toolbar themes the whole page.

### Agent A v2 detail pass

- Copy: `sample-free/agent-a/beluga-deep-v2.html` with whole-page light screenshot `beluga-deep-v2-light.png`; the original `beluga-deep.html` and `beluga-deep-light.png` retain their original bytes.
- Only the two divers and the beluga whale illustration gained detail at the same scale, positions and outer silhouettes: blowhole arcs, melon crease, brow and cheek lines, catchlight eye, smiling mouth, neck crease, pectoral flipper with fold, throat grooves, back ridge, flank shade, fluke edge lines and small scars on the whale; tank band and valve, regulator hose and mouthpiece, mask strap and lens glints, hood seam, chest seam, weight belt and buckle, knee-pad ticks, fin ribs and heel straps, glove cuffs, wrist instrument on one diver, writing slate and catch bag on the other.
- Diff against the original is confined to the whale interior and the two diver groups; no layout, copy, colors, classes, styles or scripts changed. The v2 screenshot supplies the root README top poster `docs/readme-beluga-deep.png`.

### Round 2 metrics

- Agent A: 88,430 bytes, 1720 px canvas, 3 sections, no literal body colors; screenshot repairs in one main round and confirmation.
- Agent A's page and light whole-page screenshot are in `sample-free/agent-a/`.
- Agent B's second-run page and screenshot were removed after the owner judged Agent A the winner.

## Findings

- The prompt did most of the heavy lifting. Minimum prompts produced compliant conventional maps; the creative "go all out" prompt with a showpiece request produced illustrated posters from the same shell. The skill supports visual ambition but does not supply it by default.
- Removing the sample and changing the prompt happened together, so the shift cannot be attributed to sample removal alone. The baseline showed an agent opening the sample immediately; the sample-free run showed agents inventing their own composition without a reference map. A controlled pair with the same creative prompt, with and without the sample, would isolate that variable.
- The per-system theme example remains the main visual hazard from the baseline: it led to three competing themes, scoped color blocks and hex values in the body. One theme per page stayed cleaner in every other page.
- The wider-canvas rule works at poster scale: the 1720 px canvas matched `main` width 1760 px for 1:1 rendering, with no text shrinkage. The retained map also used height: the 1220 px cutaway plus the routes section; height-first appeared once the prompt asked for a composition instead of a compact platform band.
- The screenshot-driven check did real work on the retained poster: it caught label collisions, drawing overlaps, tag sizes and wording or timing inconsistencies that coordinate arithmetic would not have found. The agent used measured text widths only after visual inspection, not as a substitute for it.
- The owner singled out Agent A's theme-tinted grey layers behind the drawing as the winning move: the layers make the cards, tags and poster elements stand out and follow the toolbar theme cleanly. Text boxes kept clear padding on every side, so no text touched a wall and no extra edit round was needed for that.
- The freeform shell absorbed unusual elements: custom SVG illustration, cutaway rooms, sea life, legends, route columns and tables kept the copied scripts, theme tokens, toolbar and print rules intact, and the page themed cleanly through the toolbar.
- Visual judgment still belongs to the owner. Both round 2 pages passed the skill's check; the owner judged Agent A the clear winner and removed Agent B's result.

## Open follow-up

- Decide whether to remove or soften the per-system theme example in `freeform-maps.md`; evidence from the baseline says it invites themed-out pages.
- If the sample's effect matters beyond this entry, rerun the same creative prompt against a skill copy that still contains `sample-topology.html` and compare the results.

## First run: dull but functional

The first-run Agent B container platform map, kept as the plain baseline page.

[![Platform map from the first run](baseline/agent-b/platform-light.png)](baseline/agent-b/platform.html)
