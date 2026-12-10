---
name: spec-03-states
description: Handoff Kit spec step 03. Take a chosen design direction (or any existing screen) and design every state in Figma (default, empty, loading, error, success, edge cases and interaction states), checked against core usability and accessibility basics. Use on its own for "add all the states to this screen".
---

# Spec step 03: States

Part of the Handoff Kit spec pipeline: 01 Frame, 02 Concepts, 03 States, 04 Write spec. Each step runs on its own; `ticket-to-spec` runs them in order.

The happy path is usually a third of the real work. This step designs the rest, so engineering never has to invent an error message or an empty screen.

## House rules (edit for your team)

- **Build from the design system.** Use the system's own state variants (error inputs, skeletons, empty-state patterns) before drawing anything new. Gaps go on the **System gaps** list.
- **Copy:** errors say what failed and how to fix it, without blame; empty states say what belongs there and how to add it; success is one line stating the outcome; buttons are a specific verb.
- Auto-layout, no spacer frames; text on styles; fills bound to variables.
- Return node IDs from every write.

## Inputs

The chosen concept from `spec-02-concepts`, or any screen or flow the person points to.

## Build the full flow

Complete every screen of the chosen direction, then give each region its states:

| State | What to design |
|---|---|
| **Default** | The normal, populated view |
| **Empty** | First use, and "no results" after a search or filter |
| **Loading** | Skeletons that hold the content's space for waits over about a second; a progress bar for uploads |
| **Error** | Field errors next to the field with the input kept; page-level errors with a way to retry or leave |
| **Success** | Confirmation and the obvious next step |
| **Edge cases** | Long names and text, very large numbers, no permission, offline, partial input, one item vs many |

Each interactive component also shows hover, focus, active and disabled, where the system defines them.

## Check against the basics

- One clear primary action per view; every unwanted state has a visible way out.
- Destructive actions confirm and name what will be lost.
- Text contrast at least 4.5:1 (3:1 for large text and UI boundaries); color is never the only signal.
- Tap targets at least 44 x 44px; visible focus; logical focus and reading order.
- At 320px wide, content reflows to one column without horizontal scrolling (data tables excepted, with a stated scroll behavior).

## Verify and report

1. Screenshot the flow: no clipped text, overlaps or off-system styling.
2. Report: screens completed, states added per screen, checks that failed and how they were fixed, and the System gaps list. When run alone, stop here.
