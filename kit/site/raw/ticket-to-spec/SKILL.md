---
name: ticket-to-spec
description: Turn a product ticket into a buildable design spec by running the Handoff Kit spec steps in order (frame, concepts, states, write spec), with a person choosing the direction and approving before anything goes back to the ticket. Works with any tracker (Jira, Linear, ClickUp) and any design system.
---

# Ticket to spec: run every step

The problem-solving half of the Handoff Kit. Where the site pipeline is production at scale, this is depth: an ambiguous ticket in, a precise and buildable spec out. This skill holds no step instructions itself: it gathers inputs once, then runs the step skills in order. To run one step, load that step skill directly.

| Step | Skill | Produces | Gate |
|---|---|---|---|
| 01 | `spec-01-frame` | Who, problem, outcome, constraints, current state, assumptions, questions | Person confirms the frame |
| 02 | `spec-02-concepts` | 2 to 4 different concepts in Figma, with tradeoffs and a recommendation | **Person picks the direction** |
| 03 | `spec-03-states` | The full flow with every state, checked against usability and accessibility basics | |
| 04 | `spec-04-write-spec` | A developer-ready spec with acceptance criteria | **Person approves before write-back** |

## Intake (one message)

Ask only for what is missing:
- The ticket: a link (if connected to the tracker) or the pasted text.
- The design system: the Figma file or library, plus any written rules (a DESIGN.md or similar).
- The Figma file and page to work in.
- Who makes the decisions at the two gates, if not the person asking.

## Run

Load each step skill in order and follow it. Pass the frame, the chosen concept and the finished flow forward; later steps must not ask again for what an earlier step settled.

Never skip a gate. In an unattended run, stop at the first gate and report what is ready.

## If a later step changes an earlier decision

If states or spec writing reveal that the frame or the chosen concept was wrong, say so, name the step it belongs to, and reopen only that step and the ones after it. Accepted work that is not affected stays as it is.

## Report

One short block: the chosen direction, the Figma links, where the spec went, the counts of Open and Assumed items, and the System gaps list.
