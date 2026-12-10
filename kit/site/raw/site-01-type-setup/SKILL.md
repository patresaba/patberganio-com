---
name: site-01-type-setup
description: Handoff Kit step 01. Set up Desktop, Mobile and Body text styles in Figma from an approved homepage that has no styles yet (or audit incomplete ones), apply them and document them.
---

# Step 01: Type setup

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

Use this when the approved homepage has no text styles (built by hand, imported, or from another tool) or only some. If it already has the full set, run only the audit (A), fill gaps, and make the Typography frame (D).

## House rules (edit for your team)

- Copy is sacred: this step changes text STYLE only, never characters.
- Every text layer ends up on a text style; no one-off text settings.
- Canvas additions use the file's canvas convention (default: dark Section fill `#444444`, white or light grey labels).
- Return node and style IDs from every write.

## Fonts

Check that every family and style loads before building (`figma.listAvailableFontsAsync()`, then `figma.loadFontAsync`). If one is missing, give the designer the exact family and style and wait. A font installed only on the designer's machine cannot be loaded by the plugin, so its nodes and styles cannot be edited: do everything else, then give exact manual steps (which style or layer, which value).

## A. Inspect (read-only)

1. Find the approved homepage frame.
2. List local text styles, color variables and font variables.
3. Collect every text node with font family, style, size, line height, letter spacing, text case and where it is used (hero heading, section heading, card title, eyebrow, body, button, nav, footer, caption). Group identical settings into clusters and save them as `type_audit.json`.
4. Decide: no styles, create the full set (B). Some styles, add only the missing ones (B). Full set, go to C to check every node uses them.
5. Screenshot the homepage (the before image).

## B. Create the styles

Create exactly these names; later steps look them up by name.
- Desktop: `Desktop/H1`, `Desktop/H2`, `Desktop/H3`, `Desktop/H4`, `Desktop/Eyebrow`.
- Mobile: `Mobile/H1`, `Mobile/H2`, `Mobile/H3`, `Mobile/H4`, `Mobile/Eyebrow`.
- Body, shared by both: `Body/Large`, `Body/Regular`, `Body/Small`, `Body/Label`, `Body/Button`, `Body/Caption`.

Values:
- Desktop and Body come from the homepage clusters: largest hero heading to H1, section headings to H2, card and feature titles to H3, small titles to H4, small uppercase labels to Eyebrow, then the body sizes. Keep the homepage's own sizes, weights, line heights and letter spacing; do not invent a new scale.
- When the homepage uses more sizes than the slots hold, merge only clusters within 2px of each other. Anything further apart takes a free slot or stays unstyled and is flagged.
- Mobile headers scale down from Desktop (whole pixels, adjusted to the brand): H1 about 55 to 60%, H2 about 65%, H3 about 75%, H4 about 85%, Eyebrow same or 1px smaller. Keep the line height proportion. Body styles are not scaled.
- Bind font family to a font variable when the file has one (or create `Font/Heading` and `Font/Body` string variables).
- Each style's description says what it is for (for example `Section headings`) and its live values.

## C. Apply

- Before changing anything, clone the homepage as a backup named `<homepage name> (backup before type YYYY-MM-DD)`.
- Apply styles to every homepage text node with `setTextStyleIdAsync`. For mixed nodes (for example a heading with an accent-colored word), apply per range with `setRangeTextStyleIdAsync` and keep range fills.
- Load fonts before each edit. Never touch characters.

## D. Typography frame

Add a `Typography` Section beside the homepage with a doc frame listing every style: name, sample line, font, weight, size / line height, letter spacing and use. Step 03 moves it onto the mockups page.

## E. Verify and report

1. Homepage text nodes without a style: zero, apart from flagged ones.
2. Screenshot again and compare with the before image: no layout shift apart from the listed merges.
3. Style descriptions match live values.
4. Report: styles created (name, size / line height, weight), nodes whose size changed (old to new), flagged nodes, manual font steps. Next: Step 02 Copy extract.
