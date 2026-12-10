---
name: site-07-asset-sections
description: "Handoff Kit step 07. Document every image slot of every page in Figma, on Desktop and Mobile, as named and sized frames in one Assets Section per page, and save a slot list for image sourcing. Safe to rerun: it syncs instead of duplicating."
---

# Step 07: Asset sections

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

One place per page where every image is listed by breakpoint and section, so the team and developers can find, swap and export images without digging through instances. Run after Step 05 so both breakpoints exist.

## House rules (edit for your team)

- Never delete, move or overwrite images a designer placed by hand in an asset section; only touch frames this step created, and ask before removing anything.
- Canvas: every `Assets • <Page>` Section uses the file's canvas convention (default `#444444`, light labels).
- Return node IDs from every write.

## What goes in

- One `Assets • <Page>` Section per page, directly right of that page's Section. The homepage gets `Assets • Homepage`.
- Every image slot the page shows on Desktop and Mobile: heroes, feature images, bands, portraits, blog featured and card images, author photos, CTA backgrounds, and images baked into components used on that page.
- Placeholder slots count: add the frame with its placeholder fill so the slot is documented.
- Pages with no images (often legal pages) get no asset section; say which were skipped.

## Naming

- `Desktop_<Section>` and `Mobile_<Section>`. `<Section>` is the section's heading exactly as on the page, the person's name for portraits, or the module name when there is no heading or it is placeholder text (`Desktop_Hero`, `Desktop_Blog Card 1`).
- One frame per image per breakpoint; numbered suffixes for repeats in one module.

## Frames

- Each frame matches the slot's real size on that breakpoint and holds the same fill as the page slot (scaleMode FILL).
- Layout: a Desktop column and a Mobile column, each Mobile frame level with its Desktop twin, rows evenly spaced in page order. Section height fits the content plus bottom padding.

## Slot list (for Step 08)

Save `slots` on the mockups page and mirror it as `slots.json`: one entry per photo (Desktop and Mobile of a slot share a photo) with page, section, module, orientation, size per breakpoint, page slot node IDs, asset frame IDs, any `image_notes` from the copy spec, and the current fill (placeholder or image hash).

## Keep in sync

When a component's image changes, update the matching asset frames on every page (fill and size), and add or remove frames when a module is added to or removed from a page.

## Gotchas

- Set `figma.skipInvisibleInstanceChildren = false` before searching instances.
- A frame can hold several stacked IMAGE fills; the last visible one is what shows. Copy the top one (or all in order), not the first.
- Switch pages at most once per script.

## Verify and report

1. Asset audit: every image fill used on a page (component-baked ones included) has a matching `Desktop_` / `Mobile_` frame with the same fill; flag orphans.
2. Screenshot one asset section; check no Sections overlap.
3. Save `slots` and `project` (`steps.assets`). Report: sections built, photos needed, pages skipped. Next: Step 08 Images.
