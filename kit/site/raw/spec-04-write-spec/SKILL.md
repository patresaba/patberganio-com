---
name: spec-04-write-spec
description: Handoff Kit spec step 04. Write a developer-ready spec from finished design work (story, scope, flow, every screen's components, copy and states, acceptance criteria, accessibility, assumptions, open questions and system gaps), then attach it to the ticket only after a person approves.
---

# Spec step 04: Write spec

Part of the Handoff Kit spec pipeline: 01 Frame, 02 Concepts, 03 States, 04 Write spec. Each step runs on its own; `ticket-to-spec` runs them in order.

Engineers should be able to build from this without a meeting. Prerequisite: finished design work (normally from `spec-03-states`) and its framing block.

## House rules (edit for your team)

- **Only what was decided.** Every line comes from the chosen and finished work. Anything undecided is marked **Open**; anything assumed is marked **Assumed (A#)**. Nothing is invented to make the spec look complete.
- Name components and tokens exactly as the design system names them.
- No code, no estimates, no implementation choices that belong to engineering.
- **A person approves before anything is written back to the ticket.**

## Write

Fill `spec-template.md` (in this skill folder):
- Story, problem and outcome (from the frame).
- Scope: In, Out, Later.
- Flow: entry, steps, success exit, cancel, error recovery.
- Per screen: purpose, components, every string labeled by job (Button, Heading, Hint, Error, Empty, Success), every state, and interactions.
- Acceptance criteria in Given / When / Then form, one per behavior that matters, including the error and empty paths.
- Accessibility notes, assumptions, open questions and system gaps.

## Check the spec

- Every screen in Figma appears in the spec, and every spec screen exists in Figma.
- Every string in the spec matches the design exactly.
- Every acceptance criterion can be tested by someone who never saw the design discussion.

## Gate: approve before writing back

Show the spec and the Figma links. Only after the person approves:
- If the agent is connected to the tracker, attach the spec and links to the ticket.
- Otherwise, hand over the spec for the person to paste.

Report what was written and where, with the counts of Open and Assumed items.
