---
name: usability-audit
description: Scored usability audit of a site, page, flow or Figma design using Nielsen's 10 heuristics, Krug's principles, a 0 to 4 severity scale and a dark-pattern check, with findings tied to node IDs or URLs. Use for "usability audit", "UX review", "QA this flow" or "why is this confusing".
---

# Usability audit

A review skill from the Handoff Kit. Adapted from wondelai/skills (ux-heuristics, MIT license), condensed and rewritten for design handoff work.

People scan, settle for the first reasonable option and muddle through. Every page should be obvious at a glance; anything that makes someone stop and think is a usability problem.

## House rules (edit for your team)

- **Copy is sacred.** Never rewrite copy in the design or present rewritten copy as a fix. Copy observations (jargon, long paragraphs, vague buttons, missing error text) go in a separate Notes for content section. Layout fixes for text-heavy areas (designed bullet blocks, splitting wide text, hierarchy) are fair findings.
- Report first. Change the design only when the person asks.
- Every finding names where it is: a node ID, or a URL plus section.

## Inputs

- A Figma link: map the page structure, screenshot each frame, and read structure where it matters. Anchor findings to node IDs.
- A live or staging URL: review the rendered page at desktop and mobile widths.
- Screenshots: review as given, and say that structure and states were not inspected.

Say which kind of surface it is, because it changes what applies:
- **Marketing site:** orientation, navigation, CTA clarity, scannability, forms, the contact pattern. Search and expert efficiency (heuristics 7 and 10) are often not applicable.
- **Product UI:** all 10 heuristics apply, plus states, error recovery and efficiency for people who use it every day.

## Krug's principles

1. Don't make me think: clear labels beat clever ones; vague links and buttons cause hesitation.
2. Confidence matters more than clicks: three obvious clicks beat one that needs thought.
3. Cut needless words: flag filler and instructions nobody reads (as content notes).
4. The trunk test: dropped on any page, a person can tell what site this is, what page, the main sections, their options, and where they are. Page titles match the link that was clicked; the current nav item is marked.

## Nielsen's 10 heuristics

1. Visibility of system status: every action is acknowledged (loading, sent, saved). Silent failures destroy trust.
2. Match with the real world: the users' words and natural order.
3. User control and freedom: clear exits and cancel; back never breaks; undo beats "are you sure?".
4. Consistency and standards: one term per concept; logo and nav in the same place on every page.
5. Error prevention: constrained inputs, sensible defaults, unsaved-changes warnings.
6. Recognition over recall: show options, breadcrumbs, pre-filled fields.
7. Flexibility and efficiency: shortcuts and bulk actions for experts, progressive disclosure for newcomers.
8. Aesthetic and minimalist design: every element earns its place; one primary action per view.
9. Error recovery: say what happened, why, and how to fix it; keep what the person typed.
10. Help and documentation: task-focused and in context.

## Severity

| Severity | Meaning | Priority |
|---|---|---|
| 0 | Not a usability problem | Ignore |
| 1 | Cosmetic | Fix if time |
| 2 | Minor: delay or frustration | Schedule |
| 3 | Major: significant task failure | Fix soon |
| 4 | Catastrophic: blocks the task | Fix now |

Weigh how often it happens, how much it hurts, and whether people can get past it.

## Quick diagnostic

| Question | If no |
|---|---|
| Can I tell what site and page this is right away? | Clear logo, page title, active nav state |
| Is the main action obvious? | Hierarchy, one primary action |
| Does the navigation pass the trunk test? | Labels, a you-are-here indicator |
| Can I find search (if the site has it)? | Visible search in the header |
| Does the system show what is happening? | Loading, confirmation and progress states |
| Are error messages helpful? | Cause plus fix (flag the wording for content) |
| Can people undo or go back? | Cancel, back and close on overlays |
| Does it work without hover? | Visible alternatives for touch and keyboard |
| Are interactive elements labeled? | Text labels on icons |
| Does anything make me think "huh?" | Simplify the structure |

## Common problems to check

Icon-only navigation; too many choices; no you-are-here indicator; no inline validation; unclear required fields; walls of text; hover-only information; tap targets under 44 by 44px; text contrast under 4.5:1 (3:1 for large text and UI parts); nav that moves between pages; no loading or success feedback; dead-end errors.

## Dark patterns

Flag any: hard-to-cancel flows, easy in and hard out, confirmshaming, hidden costs, misleading labels that funnel people. Always severity 3 or higher.

## Score

Start at 10. Subtract about 2 for each failed diagnostic row tied to a severity 3 or 4 issue, and about 1 for each row tied to severity 1 or 2. Bands: 9 to 10, no severity 3+ issues and at most one failed row; 6 to 8, some major issues; 3 to 5, a catastrophic issue or many failed rows; 2 or below, core tasks blocked.

## Report

1. The surface, the pages or frames reviewed, and how (Figma structure, live render, or screenshots only).
2. Score out of 10 and the two weakest heuristics.
3. Findings table: severity, heuristic, finding, location (node ID or URL plus section), fix.
4. Notes for content: copy observations, no rewrites.
5. What it takes to reach 10 out of 10, in priority order.

When heuristics pull against each other: progressive disclosure for simplicity over flexibility; consistent patterns with prominence where it matters; undo over confirmation dialogs; primary actions visible, secondary ones tucked away.
