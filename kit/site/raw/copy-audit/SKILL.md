---
name: copy-audit
description: Check Figma designs against the copy doc, line by line, and report every missing, extra and changed line, plus any Mobile frame whose text differs from its Desktop twin. Use for "check my Figma against the copy doc", "did we change any copy" or "do Desktop and Mobile match".
---

# Copy audit

A standalone check from the Handoff Kit. It works on any Figma page, built with the kit or not. Steps 04, 05 and 10 of the site pipeline use this same method.

Designs drift from the copy doc quietly: a heading gets shortened to fit, a period disappears, a placeholder label survives into handoff. This finds every one.

## House rules (edit for your team)

- **The doc wins.** The audit reports differences; it never rewrites the doc to match the design.
- Report first. Fix only when the designer asks, and then fix the design, never the copy.
- Normalize whitespace only. Case, punctuation, ampersands, quotes and trailing periods all count.

## Inputs

- The Figma page or frames to check (links with node IDs).
- The copy doc. Reuse `copy.txt` and the page specs from `site-02-copy-extract` if they exist; otherwise run it first.
- Which frames map to which doc pages, if the names do not make it obvious.

## A. Desktop against the doc

For each Desktop frame:
1. Collect visible text in reading order (top to bottom, left to right within a row). Set `figma.skipInvisibleInstanceChildren = false` first, then skip hidden layers. Skip the global nav and footer unless asked.
2. Normalize whitespace only.
3. Diff against that page's lines in the spec.
4. Sort each difference into:
   - **Missing:** in the doc, not in the design.
   - **Extra:** in the design, not in the doc (invented headings, labels, stats, eyebrows, captions or leftover placeholder text).
   - **Changed:** present but different. Show doc and design side by side and mark the exact change (casing, punctuation, a word).
   - **Order:** present but out of doc order.
5. Buttons: every button label equals a bracketed doc line, and every bracketed line has a button.

## B. Mobile against Desktop

For each Mobile frame with a Desktop twin, the ordered list of visible texts must match the Desktop list exactly. Any difference is reported as a parity issue.

## C. Placeholders

Layers named with ` [Placeholder]` are expected on pages listed in `missing_copy.json`. Placeholder text anywhere else, or a placeholder page that now has copy in the doc, is reported.

## Report

```
# Copy audit: <Project>, <YYYY-MM-DD>

Pages checked: X · Clean: X · With issues: X

## <Page>
- Missing: "<doc line>"
- Extra: "<design text>" (layer <name / ID>)
- Changed: doc "<...>" vs design "<...>" (layer <name / ID>)
- Parity: Mobile differs from Desktop at "<...>"
```

End with the total issue count, and offer to fix the design side if the designer wants it.
