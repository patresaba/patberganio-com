---
name: spec-01-frame
description: "Handoff Kit spec step 01. Frame a product ticket before any design work: who it is for, the problem, the outcome, constraints, what already exists, assumptions and the questions that must be answered. Use on its own for \"help me understand this ticket\" or \"frame this problem\"."
---

# Spec step 01: Frame

Part of the Handoff Kit spec pipeline: 01 Frame, 02 Concepts, 03 States, 04 Write spec. Each step runs on its own; `ticket-to-spec` runs them in order.

Most bad designs start from a misread ticket. This step makes the reading explicit, so everyone agrees on the problem before anything is drawn.

## House rules (edit for your team)

- **No design in this step.** No screens, layouts or components yet.
- **No invented facts.** No made-up users, quotes, metrics or research. What the ticket and the person say is the evidence; everything else is a numbered assumption.
- Ask only questions the person must answer, and only the ones that would change the direction.

## Inputs

- The ticket: a link (if the agent is connected to the tracker) or the pasted text, with acceptance criteria, attachments and comments.
- Access to the current product screens and the design system, to see what already exists.

## Output: the framing block

- **Who and when:** the person this is for and the situation they are in, in the ticket's own terms.
- **Problem:** what is hard for them now.
- **Outcome:** what "solved" looks like, ideally something observable.
- **Constraints:** technical, regulatory, platform, timeline, and anything raised in comments.
- **Current state:** the screens, flows and components that exist today, and what can be reused.
- **Out of scope:** what this ticket does not cover, so the concepts stay focused.
- **Assumptions:** numbered (A1, A2...), each stated once. Later steps cite them only where a decision depends on one.
- **Open questions:** only the ones the person must answer. Mark any that would change the direction as **Blocking**.

## Hand off

Show the framing block. If there are Blocking questions, wait for answers. Otherwise, the person confirms or corrects the frame, and the run moves to `spec-02-concepts`. When this step runs alone, stop after the framing block.
