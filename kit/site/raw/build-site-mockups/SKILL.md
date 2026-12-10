---
name: build-site-mockups
description: Build a website's full design mockups in Figma from an approved homepage and a copy doc by running the Handoff Kit site steps 01 to 10 in order (type, copy, components, desktop, mobile, navigation, assets, images, web assets, handoff check). Supports batch mode.
---

# Build site mockups: run every step

Use this when a designer gives you an approved homepage in Figma and a copy doc, and wants the whole site designed and ready for handoff. This skill holds no build instructions itself: it collects every answer up front, then runs the step skills in order. To run one step, load that step skill directly.

| Step | Skill | Produces |
|---|---|---|
| 01 | `site-01-type-setup` | Desktop / Mobile / Body text styles, applied and documented (skipped if the homepage already has them) |
| 02 | `site-02-copy-extract` | Per-page specs from the copy doc, tracked changes rejected, plus the missing copy list |
| 03 | `site-03-components` | The `Mockups <YYYY-MM-DD>` page and Desktop component sets |
| 04 | `site-04-desktop-pages` | Every inner page at 1440, copy audited against the doc |
| 05 | `site-05-mobile-pages` | Mobile variants and 390 frames that match Desktop text exactly |
| 06 | `site-06-navigation-states` | Every desktop dropdown and mobile menu state |
| 07 | `site-07-asset-sections` | One Assets Section per page and the image slot list |
| 08 | `site-08-images` | Photos from the source the designer picks, placed in every slot |
| 09 | `site-09-web-assets` | Cover, screenshot, social share images and favicons |
| 10 | `site-10-handoff-check` | A checklist report and the missing copy message |

The steps share state through the mockups page (shared plugin data under the key `handoff_kit`), so a run can stop and continue later, in another session, or with another designer.

## 1. Intake (one message, then run without stopping)

Designers often step away once this starts. Before Step 01, gather everything the steps need, asking only what the inputs leave unclear:
- The approved homepage frame (default: the frame whose name contains `final` or `revision`; ask if that does not pick exactly one).
- The copy doc (Google Doc, .docx or markdown). Tracked changes rejected by default.
- The page list and grouping. Confirm any page with no copy.
- Typography: existing text styles? Heading and body fonts? Any font installed only on the designer's machine?
- Navigation: which items have dropdowns and what sits under each.
- **Image source** for Step 08 (brand library, free stock, a paid account with a price cap, AI images, or placeholders), the creative brief, and the permissions that source needs. See `site-08-images/sources.md`.
- Logo files for Step 09 (full and icon-only).
- House rules that differ from the defaults in each step (contact pattern and its template link, required pages, canvas conventions).
- Batch mode, if asked: the proposed batch plan.

Pass these answers into each step; the steps must not ask again. If a permission is declined, run everything else and leave those slots as documented placeholders.

## 2. Run the steps

Load each step skill in order and follow it. Skip Step 01 when the homepage already has the full style set (still make sure the Typography frame exists). If a step skill is missing from this session, stop and say which one.

After each step, check that `steps` in the project state shows it done before starting the next.

## 3. Batch mode (only when asked)

When the designer says "batch it" or "do it in N batches":
- Steps 01, 02 and 03 run once for the whole site (components are tallied from every page, so later batches need no rework).
- Each batch runs Steps 04, 05, 07 and 08 for its pages only (Step 05 also does the homepage in batch 1). Then verify, report and STOP until the designer says "next batch".
- The final batch holds the required pages and adds Steps 06, 09 and 10.
- Feedback on a batch goes to the components first, then page overrides, before the next batch.

## 4. Report

The final report is Step 10's report: checklist results, what the designer must do by hand, money or credits spent on images, and the missing copy message (or one line saying every page had copy).
