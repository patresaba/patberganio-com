---
name: spacing-pass
description: Audit and fix spacing in Figma so it shows how things relate - tighter inside a group, looser between groups - using auto-layout gap and padding bound to the file's spacing variables. Use for "fix the spacing", "this feels cramped or loose", "make the spacing consistent" or as a cleanup pass before handoff.
---

# Spacing pass

A review skill from the Handoff Kit. Spacing is how a layout says which things belong together. When every gap is the same, nothing groups; when gaps are random, the page feels unfinished even if every piece is right.

Two modes: **audit** (report only, the default) and **apply** (fix, when the person asks).

## House rules (edit for your team)

- Spacing comes from auto-layout gap and padding, never from spacer frames or nudged positions.
- Every gap, padding and radius binds to a spacing variable. If the file has none, propose a scale and stop for approval before creating it.
- Never change text, colors or components in this pass. Spacing only.
- Your scale and levels (defaults below).

## The idea: proximity shows relationships

Things that belong together sit closer than things that do not. Each level out gets a clearly larger step, so the eye reads the structure without borders or boxes.

Default levels on a 4px base (adjust to the file's scale):

| Level | What it separates | Typical step |
|---|---|---|
| 1. Inside an element | Icon and its label, a label and its input | 4 to 8 |
| 2. Inside a group | Title and body in a card, items in a list | 8 to 16 |
| 3. Between groups | Card to card, field group to field group | 16 to 32 |
| 4. Between sections | Section to section on a page | 64 to 128 |

Rules of thumb:
- The space around a group is larger than the space inside it.
- Adjacent levels differ by at least one clear step (for example 16 inside, 32 between), not by 2 or 4 pixels.
- Padding inside a container is at least as large as the gaps between its children.
- Mobile steps down one level at the section level, not everywhere.

## Inputs

- The frame or page (a Figma link with a node ID).
- The file's spacing variables. Find them first: number variables named like `spacing/8` or `space/16`, in 4 or 8px steps. Run `context-scan` if unsure.

## Audit

For each auto-layout container in scope:
1. Record its gap and paddings, and whether each is bound to a variable.
2. Place it on a level (element, group, between groups, section).
3. Flag: values off the scale; unbound values; inside gaps that are equal to or larger than outside gaps; spacer frames; children placed absolutely inside a layout; inconsistent gaps between siblings of the same kind.

## Apply (only when asked)

- Back up the frame with a dated name first.
- Replace spacer frames with the parent's gap or padding.
- Snap each value to the scale step for its level, and bind it to the variable.
- Keep sizes that are set on purpose (fixed card widths, image heights).
- Screenshot once after, and check for text that now wraps or clips.

## Report

```
# Spacing pass: <frame>, <YYYY-MM-DD> (<audit or apply>)

Scale used: <variables, e.g. spacing/4 ... spacing/128>

| Where | Level | Now | Should be | Note |
|---|---|---|---|---|
| Card / Pricing (31:20) | Group | gap 13 (raw) | spacing/12 | Off scale, unbound |
| Features (31:4) | Between groups | gap 16 | spacing/32 | Same as the gap inside the cards |

Summary: <counts: off scale, unbound, inverted hierarchy, spacer frames>
Changed (apply mode): <list with node IDs>
```
