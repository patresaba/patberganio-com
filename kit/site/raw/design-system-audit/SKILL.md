---
name: design-system-audit
description: Read-only audit of a Figma frame or page for drift from its design system - hand-styled fills and text, spacing off the scale, detached instances, local overrides and duplicate components or tokens - with counts, node IDs and a fix-first list. Use for "check this against the design system", "how much drift is there" or before handing a file to developers.
---

# Design system audit

A review skill from the Handoff Kit. Designs drift from their system one shortcut at a time: a hex color pasted in, a heading resized by hand, an instance detached to move one icon. Each one is small; together they make a file that developers cannot trust. This finds them.

## House rules (edit for your team)

- **Read only.** Report, do not fix, unless the person asks. When asked, fix the design toward the system, never the system toward the design.
- The system is the source of truth: the file's own variables, styles and components first, then the connected libraries.
- Broad reads return counts and IDs; inspect details only for the nodes you report.
- Your system's names: the library to check against, and any intentional exceptions (for example illustration colors that are allowed to be raw).

## Inputs

- The frame or page to audit (a Figma link with a node ID).
- The design system: which local collections and libraries count. If unsure, run `context-scan` first.

## Check

Walk every node in scope and count each kind of drift. Keep up to five example node IDs per kind.

**Color**
- Fills and strokes with a raw color where a matching variable or style exists.
- Raw colors with no close match at all (a possible system gap, not only drift).

**Type**
- Text layers with no text style.
- Text on a style but with a local override (size, weight, line height, letter spacing).
- Fonts outside the system's families.

**Spacing and shape**
- Gaps, paddings and radii not bound to variables, and values that are off the spacing scale.
- Empty frames used as spacers (see `figma-craft`).

**Effects**
- Shadows and blurs not from an effect style.

**Components**
- Detached instances (frames that match a component's name or structure but are no longer instances).
- Instances with heavy local overrides that should be a variant or a property.
- Local components that duplicate a library component.

**Tokens and styles**
- Duplicate or near-duplicate variables and styles (same value, different name).
- Variables with all scopes on, where they show up in every picker.

## Score (optional)

Coverage gives a quick read: the share of fills bound to variables, the share of text on styles, and the share of repeated UI that is instances. Report each as a percentage.

## Report

```
# Design system audit: <frame or page>, <YYYY-MM-DD>

System checked against: <collections and libraries>

Coverage
- Fills bound to variables: <x>%
- Text on styles: <x>%
- Repeated UI as instances: <x>%

| Kind | Count | Examples | Fix |
|---|---|---|---|
| Raw fill, variable exists | 14 | 22:310, 22:318 | Bind to color/text/muted |
| Text without style | 6 | 22:401 | Apply Body/Regular |

System gaps (no matching token or component):
- <value or pattern>: <where>, <suggested token or component>

Fix first:
1. <the items with the widest reach, e.g. a detached nav used on every page>
```

Order Fix first by reach: one detached global component outranks ten raw colors on one card.
