---
name: site-03-components
description: Handoff Kit step 03. Extract the copy doc, set up the mockups page in Figma, and build Desktop component sets for the nav, footer, CTA, contact pattern and every repeating inner-page module.
---

# Step 03: Components

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

This step sets up the mockups page and builds one component set per repeating module with its **Desktop** variant. Step 05 adds Mobile variants to the same sets.

Prerequisites: `Desktop/`, `Mobile/` and `Body/` text styles (Step 01) and the page specs from Step 02. Run those first if they are missing.

## House rules (edit for your team)

- **Copy is sacred.** Every text matches the copy doc exactly: no additions, removals or edits; spelling, casing, punctuation and line breaks kept. Button labels come only from bracketed doc lines like `[Book a call]`; no bracket line, hide the button. Empty doc sections are left out, never filled.
- Auto-layout everything (gap, padding, alignment); never empty frames or groups as spacers.
- Turn off clip content on parents of anything with a drop shadow.
- Colors bound to variables; every text layer on a text style.
- No long stretched images, no plain pasted bullet lists (design the list as a block), no wide sections full of text.
- **Contact pattern** (default: slide-out panel over a dimmed page, never a full page). If the team has a contact template, its Figma link goes here and is always used: `<your contact template link>`.
- **Canvas** (default): page background `#323232`, Sections `#444444`, labels white or light grey. Canvas only, never the site designs.
- Return node IDs from every write and keep working files, so work survives a context reset.

## Project state (shared by all steps)

All steps share one Figma page, `Mockups <YYYY-MM-DD>` (created here, or by Step 02 if it ran in Figma first), and one state record stored on it with `page.setSharedPluginData('handoff_kit', key, JSON)`:
- `project`: project name and short name (no spaces), copy doc link, homepage node IDs, page list (name, group, section ID, Desktop and Mobile frame IDs, copy status), reserved canvas positions, batch plan, and `steps` (each step's status and date).
- `components`: module name to component set ID, with the pages that use it.

Read the record at the start, update it at the end. Never create a second mockups page for the same build. Working files (`copy.txt`, page specs, `missing_copy.json`) live in a working folder named `handoff_kit/<ProjectShort>/`.

## A. Inputs

Read `project` and the page specs from Step 02 (`handoff_kit/<ProjectShort>/specs/`). If they are missing, run `site-02-copy-extract` first. Nothing is re-asked here.

## B. Set up the mockups page

Read-only first: variables, text styles, existing components (nav, footer, buttons), the homepage's signature details (section spacing, heading accents, card radius and shadow, button variants, light and dark rhythm, hero, CTA, footer), and one screenshot.

Then:
- Create `Mockups <YYYY-MM-DD>` using today's date from a clock tool (never guessed). On a rerun, keep working on the existing page.
- Duplicate the homepage into a `Homepage` Section with room on its right for `Homepage • Mobile`. Never edit the original.
- Move the `Typography` Section from Step 01 onto this page.
- Reserve the canvas: top row `Components` then `Homepage`; inner pages in a grid below, one row per group, each page Section wide enough for Desktop and Mobile; required pages in the last rows. At least 200px between Sections, never overlapping. Save every position in `project`.

## C. Tally modules

Walk every page spec, required pages included, and list repeating section types (hero, feature row, card grid, process steps, statement band, comparison, team, FAQ, CTA band, text block, data table, blog card / feed / post, legal body, 404, and so on) with the most children any page needs.

## D. Build the components (Desktop)

- Globals from the homepage: `Global / Nav`, `Global / Footer`, `Global / CTA` (the homepage's CTA design, filled with each page's own CTA copy later).
- `Global / Contact` in the team's contact pattern, from the template when one is set, with the project's variables, text styles and contact details. Plus a `Contact` Section showing it in context.
- One component set per module named `Inner / <Module>`, created as a set from the start with the variant `Breakpoint=Desktop` (1440 wide), so Step 05 can add `Breakpoint=Mobile`. Add another axis only when layouts truly differ (for example `Layout=Image Left / Image Right`).
- Desktop padding 120 / 80 unless the homepage says otherwise. Carry the homepage's signature details into every module.
- Include the maximum number of repeating children; extras are hidden per instance, not made into variants.
- Buttons are instances of the file's Button set; labels go through its text property with `setProperties`.
- Name layers predictably (`Heading [H2]`, `Intro`, `Card 1`, `Card Title`, `Row 1`, `Image`). Later steps find nodes by these names.
- Image slots are frames named `Image` or `Portrait` with a neutral placeholder fill.
- Build so mobile can reflow: rows as horizontal auto-layout that Step 05 can switch to vertical; no absolute positioning except overlays.

## Restyling (when the homepage direction changes later)

Restyle the component sets, not the pages. Then reset page-level overrides that fight the new style (fills, text colors) by copying the main component's values onto instances, skipping image frames. Never touch page copy.

## Gotchas

- Variable-bound paints: pass the variable's resolved color to `setBoundVariableForPaint` and set opacity on the returned paint.
- Swapping a nested button variant in a main component can wipe every page's label override: record labels first, reapply after.
- Restructuring a component: MOVE existing nodes into new frames (keeps IDs and overrides); recreating them loses every page's copy.
- Switch pages at most once per script; work in groups of about 20 frames.

## Verify and report

1. Screenshot the Components Section and the contact pattern.
2. Every component text node is on a style; every fill is bound or an image; no spacer frames.
3. Save `project` and `components`.
4. Report: page name, module list (name and pages that use it), required pages without copy, anything the designer must do by hand. Next: Step 04 Desktop pages.
