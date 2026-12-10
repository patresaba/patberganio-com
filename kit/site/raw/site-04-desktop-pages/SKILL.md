---
name: site-04-desktop-pages
description: Handoff Kit step 04. Build every inner page's Desktop frame (1440) in Figma from the Step 03 components, copy word for word from the doc, including the required legal, blog and 404 pages. Supports batch mode.
---

# Step 04: Desktop pages

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

Prerequisite: the `Mockups <YYYY-MM-DD>` page and its components from Step 03, and the page specs from Step 02.

## House rules (edit for your team)

- **Copy is sacred.** Every page matches the copy doc to the letter. No additions (headings, intros, labels, eyebrows, captions, stats or filler not in the doc), no removals (every doc line for the page appears, in order), no edits (spelling, casing, punctuation, ampersands, quotes, line breaks kept). Tracked changes: current copy, suggestions rejected.
- Button labels come only from bracketed doc lines; no bracket line, hide the button.
- Empty doc sections: leave them out or hide the element, never fill them.
- Build only from component instances; auto-layout, no spacer frames.
- No long stretched images, no plain bullet lists, no wide sections full of text.
- The contact pattern from Step 03 is used as is; contact is never rebuilt per page.
- Return node IDs from every write.

## Project state

Read `page.getSharedPluginData('handoff_kit', 'project')` and `'components'` on the mockups page. Use its reserved positions and page list; update it at the end (frame IDs, status, `steps.desktop`).

If `copy.txt` and the page specs are not in the working folder, rerun `site-02-copy-extract` from the copy doc link in `project`.

## Required pages (always built)

Default list (edit for your team): Terms & Conditions, Privacy Policy, 404, Blog Hub (featured post, all posts, categories, a grid of cards, pagination) and Blog Post (hero image matches its card).
- Doc has copy for it under any name: use it verbatim.
- No copy: build it with clearly fake placeholder copy. The title is the page's standard name only; the 404 gets `Page Not Found` and one button back home. Everything else is obviously lorem ipsum. Every placeholder text layer is named with a ` [Placeholder]` suffix. Nav, footer and CTA keep their real copy.
- Record each placeholder page in `missing_copy.json` (page, and full page or which parts).

## Build

- One Section per page, named after the page, at its reserved position. Inside: `<Page> • Desktop` (1440) on the left, room on the right for `<Page> • Mobile`.
- Stack instances in doc order: `Global / Nav`, the modules (`Breakpoint=Desktop`), `Global / CTA` with the page's CTA copy, `Global / Footer`.
- Apply copy through text overrides using the spec strings verbatim; button labels through the Button's text property. Hide unused children.
- Follow the homepage's section rhythm; alternate backgrounds only if the homepage does.
- Leave image slots on their placeholder fill.
- A page that needs a module the set lacks: add a new `Inner / <Module>` set rather than reshaping an existing one, and record it in `components`. If an existing component must change, MOVE nodes rather than recreate them, then rerun the copy audit on every page that uses it.

## Batch mode (only when asked)

When the designer says "batch it" or "do it in N batches":
- Split pages by group, keeping groups together; default 4 batches; required pages always last. Show the plan before starting and save it in `project`.
- Build one batch, verify it, report, and STOP. Continue only when the designer says "next batch".
- Feedback goes to the components first, then page overrides, before the next batch.
- Later batches continue on the same mockups page, even on a later date.

## Gotchas

- Set `figma.skipInvisibleInstanceChildren = false` before searching instances, or hidden children are missed.
- Switch pages at most once per script; build in groups of about 20 frames.

## Verify and report

1. **Copy audit (mandatory, same method as `copy-audit`):** collect every visible text in each Desktop frame (skip nav and footer), normalize whitespace only, and diff against that page's lines in `copy.txt`. Report missing, extra and changed lines, and fix until clean. Bracket labels equal button labels. Placeholder pages are checked against their placeholder spec, and every placeholder layer carries ` [Placeholder]`.
2. All required pages exist; `missing_copy.json` matches what was built.
3. Screenshot each page (or one per group for large sites): clipped text, overlaps, wrong section order.
4. Save `project`. Report: pages built, components added or changed, empty doc sections left out, required pages on placeholder copy. Next: Step 05 Mobile pages.
