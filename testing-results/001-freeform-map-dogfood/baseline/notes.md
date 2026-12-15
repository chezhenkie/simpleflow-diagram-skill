# Baseline notes

The baseline pages and screenshots were deleted after the owner reviewed them in Firefox. These notes preserve the observed facts and verdicts.

## Skill state

- Installed simpleflow carried the seven-file payload including `sample-topology.html`.
- The Writing rules chapter followed the merged Interaction and writing rules; checks 483.
- The freeform guide contained the per-system theme example on a grey field and the `sample-topology.html` reference in its Example section.

## Prompts

The exact prompts, with machine paths genericized, are in `../prompts/round1-agent-a.txt` and `../prompts/round1-agent-b.txt`.

## Agent A result

- Page: `environments.html`, 36,162 bytes, one section, viewBox 1240 x 1880, `main` max-width 1280 px.
- Content: 20 parts and 17 relations across development, staging and production in one SVG.
- Themes: development in `ayu`, staging in `solarized`, production in `harbor`, each scoped to its system; 19 distinct hex values appeared in the body markup.
- Screenshot check: one defect fixed (dark-shell fields did not show a grey field, so an explicit field rect was added using `#E1E2E7` from the template table, and a note was reworded); second round read clean.
- Owner verdict: terrible; it took the per-system theme example and themed the page out completely.

## Agent B result

- Page: `platform.html`, 32,320 bytes, viewBox 1280 x 570, `main` max-width 1320 px.
- Content: 12 parts and 12 labelled links, one light theme.
- Screenshot check: one light-mode whole-map shot and 100 percent crops read clean; no repair edit needed.
- Owner verdict: boring but functional; it demonstrated going wider at 1:1, while still staying narrow in height within the skill.

## Baseline lessons

- The per-system theme example on a grey field produced a visually chaotic themed page and pushed literal theme values into the body markup.
- The wider-page rule worked: 1280 x 570 drew at 1:1 with `main` at 1320 px.
- Height-first did not happen by itself; Agent B chose width over height and stayed in a shallow band. No rules were broken.
- Safe and boring is a valid plain-map result; minimum prompts set the floor, not the ceiling.
- The owner noted the run as a baseline that was modified before the second run, not as a failure of the shell.
