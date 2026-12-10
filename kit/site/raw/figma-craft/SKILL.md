---
name: figma-craft
description: "The Handoff Kit's build standard for Figma: auto-layout structure, tokens, components, naming, text, images, shadows, backups and verification. Every build skill follows it. Run it on its own to lint a frame or page against the standard (\"check this frame's build quality\", \"is this built properly\")."
---

# Figma craft

A foundation skill from the Handoff Kit. It is the build standard behind every skill that writes to Figma. A file built this way stays editable by the next designer and readable by the developer.

Two ways to use it:
- **As a standard:** build skills follow it while they work.
- **As a lint:** point it at a frame or page and it lists every place the build breaks the standard.

## Structure

- Containers whose children relate (stacked, side by side, aligned, gapped) use auto-layout. Absolute positions are for the canvas, not inside layouts.
- No empty frames or groups as spacers or dividers. Spacing is gap and padding; a divider is a stroke on one side of a frame.
- Children use Fill or Hug on purpose. Set Fill and Hug after the node is inside its auto-layout parent.
- Wrapping text has a fixed width and auto height, so it reflows instead of overflowing.
- Spacing follows the file's scale (see `spacing-pass`): tighter inside a group than between groups.

## Tokens

- Fills, strokes, gaps, paddings and radii are bound to the file's variables wherever a matching variable exists.
- Every text layer is on a text style. No one-off size, weight or line height.
- Shadows and blurs come from effect styles.
- When nothing matches, use the closest token and list the gap. Do not create a near-duplicate token.

## Components

- Anything that repeats, or maps to a reusable piece in code, is built once as a component and placed as instances.
- Icons swap through one instance-swap property, never one variant per icon.
- Keep variant sets small. Past about 30 combinations, split into a smaller component.
- Do not detach instances to make a change. Use properties and overrides, or fix the main component.

## Naming

- Frames and sections say what they are and where they belong: `Services • Desktop`, `Card / Pricing`, `Concept B: Receipt inbox`.
- Layers inside components are named for their role (`Title`, `Body`, `Icon`, `Button`), not `Frame 482`.
- Hidden layers are named so the next person knows why they are hidden, or removed.

## Text

- Check that every font family and style loads before building. If one is missing, say exactly which and wait.
- Copy goes in exactly as written in the source (see `design-principles`).

## Images

- Images fill their frame; never stretch them out of proportion.
- No very tall or very wide stretched image bands.
- Photos of real public figures are not saved into the file.

## Shadows

- Turn off clip content on the parent frames of anything with a drop shadow, so the shadow is not cut off.

## Canvas

- New top-level frames go in clear space, never stacked at 0,0.
- Before a large or multi-section edit, duplicate the affected frames to the file's backup area with a dated name.
- Return the IDs of every node created or changed, so later steps can find them.

## Verify

- After building, read back the structure: counts, names and sizes of what was made.
- Take one screenshot of the finished composition. Look for clipped text, overlaps, placeholder text, wrong fonts and empty image slots.
- Fix only what is broken, then take one more screenshot. The last passing screenshot is the final check.

## As a lint

### Inputs

- A Figma frame or page link.

### Check and report

Walk the frame and list every break of the rules above:

```
# Craft lint: <frame>, <YYYY-MM-DD>

| Rule | Where | Problem | Fix |
|---|---|---|---|
| Structure | Hero > Spacer (12:88) | Empty frame used as a spacer | Remove it, set the parent gap to 32 |
| Tokens | Card / Title (12:91) | Text has no style | Apply Desktop/H3 |

Summary: <count per rule>
Fix first: <the 3 to 5 items that matter most>
```

Do not change anything in lint mode unless the person asks.
