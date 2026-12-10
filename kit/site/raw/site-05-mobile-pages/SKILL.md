---
name: site-05-mobile-pages
description: Handoff Kit step 05. Add Mobile (390) variants to every component set, then build the Mobile frame of the homepage and every inner page in Figma, with text matching Desktop word for word.
---

# Step 05: Mobile pages (homepage included)

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

Prerequisite: the mockups page, the Desktop components (Step 03) and the Desktop pages (Step 04). Desktop frames are the source of truth for copy, order and images; Mobile matches them exactly.

## House rules (edit for your team)

- **Copy is sacred.** Mobile shows exactly the same text as Desktop, in the same order. No shortening for small screens.
- Auto-layout everything; never spacer frames. Clip content off on parents of shadowed nodes.
- Every text layer on a `Mobile/` or `Body/` style; colors bound to variables.
- No long stretched images, no plain bullet lists, no wide blocks of text. Never a horizontally scrolling table.
- Return node IDs from every write.

## Project state

Read `page.getSharedPluginData('handoff_kit', 'project')` and `'components'`. If Step 04 used batches, do the batches already built on Desktop. Update frame IDs and `steps.mobile` at the end.

## A. Mobile variants (once per component set)

For each `Global / ...` and `Inner / ...` set with no `Breakpoint=Mobile` variant:
- Clone the Desktop variant into the same set, rename it `Breakpoint=Mobile`, width 390, height hug.
- Keep every layer name identical to Desktop (step C maps overrides by layer path).
- Swap `Desktop/H1..H4/Eyebrow` text styles for the matching `Mobile/` style; `Body/` stays.
- Padding 64 / 20 unless the homepage says otherwise. Rows of cards, columns and image + text pairs switch to vertical auto-layout; image first unless the copy reads better text first.
- Images go full width at a sensible ratio (about 4:3 or 1:1); never tall stretched strips.
- Tables become stacked panels or cards in the Desktop's visual language.
- Buttons full width when the homepage pattern suits it; tap targets at least 44px high.
- `Global / Nav` Mobile: logo plus menu icon (and a call icon if the homepage has a phone CTA). `Global / Footer` Mobile: stacked columns. `Global / CTA` and `Global / Contact` Mobile as well.

## B. Homepage Mobile

The homepage duplicate is usually not built from components. Build `Homepage • Mobile` (390) to the right of the Desktop duplicate:
- Section by section in Desktop order. Where a section matches a component, use its Mobile variant; otherwise rebuild that section for mobile with auto-layout.
- Copy: take characters from the Desktop homepage text nodes, verbatim, including hidden-text decisions and button labels.
- Images: reuse the Desktop image hashes, cropped for mobile (scaleMode FILL), never stretched.
- Nav, CTA and footer use the Mobile globals.

## C. Inner pages Mobile

For each page with a Desktop frame and no Mobile frame:
- Create `<Page> • Mobile` (390) to the right of `<Page> • Desktop`.
- For each instance in the Desktop frame, in order, add an instance of the same set's `Breakpoint=Mobile` variant.
- Copy overrides by layer path from Desktop to Mobile: text characters, child visibility, button labels, image fills (same hash), and range fills. Load fonts first.
- Placeholder layers keep their ` [Placeholder]` suffix.

## Gotchas

- Set `figma.skipInvisibleInstanceChildren = false` before walking instances.
- Variable-bound paints: pass the resolved color to `setBoundVariableForPaint`, then set opacity on the returned paint.
- Switch pages at most once per script; work in groups of about 20 frames.
- A font installed only on the designer's machine cannot be edited by the plugin: do everything else and give exact manual steps.

## Verify and report

1. **Copy parity:** for each page and the homepage, the ordered list of visible texts in Mobile equals Desktop. Fix any difference.
2. **Overflow:** no child wider than 390 or sticking out of the frame; no horizontal scroll.
3. Screenshot every Mobile frame (or one per group for large sites): word breaks inside heading words, clipped text, crushed images, tap targets under 44px.
4. Save `project`. Report: component sets given Mobile variants, Mobile frames built, homepage sections rebuilt by hand, manual font steps. Next: Step 06 Navigation states.
