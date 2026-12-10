---
name: site-10-handoff-check
description: Handoff Kit step 10. Check a Figma mockups page against a developer handoff checklist (the kit's default or your own) and report every item as pass, partial, issue or missing, with Figma evidence, plus the pages still missing copy. Use for "is the handoff ready", "run the handoff check" or "audit my Figma for handoff".
---

# Step 10: Handoff check

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

This step does not build anything new. It proves the mockups are ready: copy, mobile parity, required pages, structure and naming, item by item, with evidence.

## Inputs

1. **The Figma page or node** to check (a link with a `node-id`). In the pipeline, use the mockups page from `project`.
2. **The checklist.** Default: `checklist.md` in this skill folder. A team can use its own: a markdown file, or a doc in their tracker if the agent has that connection. Only audit items that are actually in the checklist; never invent items.

If the Figma link has no node ID, ask for one before starting.

## A. Re-run the core audits

These come first because most checklist items depend on them.
1. **Copy audit:** every Desktop frame's visible text (skip nav and footer) diffed against `copy.txt` (rerun `site-02-copy-extract` if missing; recheck the doc for copy added since Step 04 and swap it in verbatim first; the full method is in `copy-audit`). Missing, extra and changed lines are fixed until clean. Bracket labels equal button labels.
2. **Mobile parity:** each Mobile frame's ordered text equals its Desktop twin, homepage included.
3. **Required pages:** every required page exists on Desktop and Mobile; `missing_copy.json` matches; every placeholder layer carries ` [Placeholder]`.
4. **Structure:** no overlapping Sections, no spacer frames, every text layer on a style, fills bound to variables or images, the contact pattern used consistently.

## B. Inspect for the checklist

Start shallow: list the page's top-level children (id, name, type, size, child count). Then drill into the Sections a checklist item needs (Components, each page Section, the contact pattern, any assets Section). Prefer short, targeted scripts; large pages time out when read whole.

## C. Mark every item

- **Pass:** clearly satisfied. Cite the node, for example "`About • Mobile` present, 390 wide, copy matches Desktop."
- **Partial:** some evidence, not fully confirmed.
- **Issue:** present but wrong (typo, duplicate, wrong name, wrong size, missing link).
- **Missing:** no evidence found.

Always flag layer-name typos, duplicated Sections and generic layer names (`Rectangle 1234`, `Group 12`, `Frame 170`, `image 14`) as issues. If the checklist sets a naming format, audit names against it. If something is too large to inspect, say so and recommend a manual check rather than guessing.

## D. Report

Save as `Handoff-Check_<Project>_<YYYY-MM-DD>.md` (template: `report-template.md` in this skill folder):

```
# Handoff check: <Project>
Date, Figma link, checklist used

## Summary
Pass: X · Partial: X · Issue: X · Missing: X

## <Checklist section>
- <Status> <Item>: <evidence>

## Fix first
1. <highest-impact fix>
```

In the pipeline, also mark `steps.handoff` done in `project`, and end with the missing copy message when any required page uses placeholder copy:

```
Hi team! The mockups for <Project> are ready in Figma (page: Mockups <YYYY-MM-DD>).

The copy doc did not include copy for these pages, so they use placeholder text for now:
- <Page> (<full page / which parts>)

Could we get the copy for these so we can swap it in before the build moves forward? Thank you!
```

If every required page had copy, say so in one line instead.
