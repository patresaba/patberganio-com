---
name: spec-02-concepts
description: Handoff Kit spec step 02. Explore 2 to 4 genuinely different design concepts in Figma for a framed problem, built only from the existing design system, each with its tradeoffs and riskiest assumption, then recommend one and let a person choose.
---

# Spec step 02: Concepts

Part of the Handoff Kit spec pipeline: 01 Frame, 02 Concepts, 03 States, 04 Write spec. Each step runs on its own; `ticket-to-spec` runs them in order.

Prerequisite: an agreed framing block from `spec-01-frame`. If there is none, frame first.

## House rules (edit for your team)

- **Build from the design system.** Concepts use existing components, styles and variables only. Never invent a component; put real gaps on a **System gaps** list.
- **Different ideas, not different styles.** Each concept is a different way to solve the problem (for example inline editing vs a guided flow vs a bulk action), never the same layout in new colors.
- **A person chooses.** No concept gets polished before the person picks.
- Auto-layout, no spacer frames; text on styles; fills bound to variables.
- Return node IDs from every write.

## Build

- Make 2 to 4 concepts, each in its own frame named `Concept <letter>: <short name>`, side by side in a `Concepts` Section.
- Show only the key screens or moments for each concept. Enough to compare, not a full flow.
- Use real copy from the ticket where it exists; label anything else as draft copy.

## Present

For each concept, one short block:
- **Idea:** one line.
- **Best at:** what it does better than the others.
- **Gives up:** the honest cost.
- **Riskiest assumption:** the thing that, if wrong, sinks it (cite the A# from the frame).

Then recommend one in one or two sentences, tied to the frame's outcome and constraints.

## Gate

Ask the person to pick a concept, combine them, or redirect. Stop until they answer. In an unattended run, stop here and report the concepts with the recommendation. When this step runs alone, stop after the choice.
