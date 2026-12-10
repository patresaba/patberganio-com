---
name: design-principles
description: The Handoff Kit's principles, which every other skill in the kit follows. Read it before any design or build work, or run it on its own to review a design, plan or decision against them ("does this follow our principles", "review this against the kit's rules").
---

# Design principles

The foundation of the Handoff Kit. Every skill in the kit follows these. When a skill's own steps and these principles disagree, these win, and the conflict gets reported.

Two ways to use it:
- **As a foundation:** other skills read it first. It changes nothing on its own.
- **As a review:** point it at a Figma page, a plan or a decision and it reports where each principle holds, is at risk or is broken.

## The principles

1. **Context first.** Understand who it is for, what problem it solves and what already exists before drawing anything. Run `context-scan` on a file you have not worked in. A good answer to the wrong problem is still wrong.
2. **Simplify, don't inflate.** Solve the real problem at its real size. Never dress up a small problem to look bigger or more complex. If something reads as busy, remove before you add.
3. **Copy is sacred.** Text comes from the copy doc or the ticket, word for word. No rewriting, trimming, paraphrasing or invented labels, counters and placeholders. Missing copy is reported, never filled in. Copy observations go to the content owner as notes, not as edits.
4. **Build from the system.** Components, text styles, variables and effect styles first. Nothing is styled by hand when a token exists. Real gaps go on a System gaps list instead of being improvised.
5. **Structure, not spacers.** Layout comes from auto-layout gap, padding and alignment. No empty frames or groups as spacers or dividers. `figma-craft` has the full build standard.
6. **People make the calls.** The agent drafts, builds and checks. A person picks the direction, approves anything that costs money, and signs off before work ships or goes back to a ticket.
7. **Say what you don't know.** Assumptions are labeled as assumptions. Unknowns are listed as questions, not guessed.
8. **Accessible by default.** Text contrast at least 4.5:1 (3:1 for large text and UI parts), touch targets at least 44px, meaning never carried by color alone, every state designed (default, empty, loading, error, success).
9. **Verify, then report.** Every step ends with a real check (a copy diff, a parity check, a checklist), not only a screenshot. Report what was checked and what was not.
10. **Leave it ready to hand off.** Clear names, every state, no stray or hidden layers, and a short report of what changed and what is still open.

## When principles pull against each other

In this order:
1. Copy is sacred beats layout convenience. Change the layout to fit the copy, never the copy to fit the layout.
2. People make the calls beats speed. Stop at a gate even when the answer looks obvious.
3. Build from the system beats a closer visual match. A near match built from tokens is better than an exact match built by hand; list the gap.
4. Simplify beats completeness for its own sake. Fewer, clearer parts win over more parts.

## As a review

### Inputs

- What to review: a Figma page or frame link, a plan, a spec or a decision in plain words.
- Optional: the copy doc, the design system file, the ticket.

### Check

For each principle, look for evidence in the work itself:
- Copy: compare visible text to the source (use `copy-audit` for a full diff).
- System: unbound fills, text without styles, detached instances (use `design-system-audit` for a full pass).
- Structure: spacer frames, absolute positioning inside layouts, inconsistent gaps (use `spacing-pass`).
- Accessibility: contrast, target sizes, missing states.
- Gates: decisions made without a named person, work written back without approval.

### Report

```
# Principles review: <what was reviewed>, <YYYY-MM-DD>

| # | Principle | Status | Evidence | Fix |
|---|---|---|---|---|
| 3 | Copy is sacred | Broken | Hero H1 reads "Get Started Today", doc says "Book a free call" (node 12:40) | Restore the doc line |

Holds: <list>
At risk: <list>
Broken: <list>
Not checked: <what you could not see, and why>
```

Status is one of: Holds, At risk, Broken, Not checked. Every Broken line needs evidence (a node ID, a quote or a file reference). Do not fix anything in review mode unless the person asks.
