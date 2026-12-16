# Fontsheet template guide

Use `fontsheet-template.html` as the starting shell for a single-family font sheet. Copy it, rename the copy to `fontsheet-<fontname>.html` with the font name lowercase after `fontsheet`, and replace the sample copy in every section.

## Structure

Keep the section order: specimen, variable weights (upright and italic pairs), text, prose and table, code sample, weight slider, character samples, then fixed variants last. Each weight row shows one weight with its italic row paired after its upright row. Fixed variants list every static face one line each under their own family name.

## Filling it

- Load only the faces of the font being documented; point every font url at that font's files with a relative path.
- Declare the variable family once for upright and once for italic, each with the font's weight range (for example `font-weight: 100 900`).
- Declare static faces under a second family name, such as the family name plus `Fixed`, so they never collide with the variable faces.
- Update the slider script when adding or renaming sample elements so weight changes reach both upright and italic samples.
- Keep labels in the fixed-width label column so italic labels stay on one line.
- Replace the page title, sample text and footer license line; show only the license name, never the full license text; keep the closing rule.

## Rules

- ASCII only; lines under 700 characters; blank lines between paragraphs; plain factual wording.
- No notes about tooling, files, machines or process in page copy.
- Keep every url relative; no absolute paths, drive letters or leading slashes.
- Remove or replace sample rows that do not apply; leave no placeholder text in a finished sheet.
- Check the finished page in a browser at desktop width before shipping; confirm every face loads and fixed rows stay on one line.
