---
name: brief-to-screen
description: Turn a design request, copy doc or brand info into a structured JSON design brief, then build the screen or homepage from it in Figma. Locks canvas, tokens, exact copy, per-section style and an avoid list before anything is drawn. Use for app screens, landing pages and homepages.
---

# Brief to screen

A direction skill from the Handoff Kit. A structured brief is what makes a first pass look finished: it settles the canvas, tokens, copy, per-section style and what to avoid before anything is drawn, so nothing is guessed.

## House rules (edit for your team)

- Follow `design-principles` and `figma-craft`.
- Copy is sacred: exact copy only, no added labels, counters, stats, chart labels or placeholders. Missing facts become `[PLACEHOLDER]` in the brief.
- Inspiration changes layout only; keep the brand's colors and type.
- Your contact pattern (default: a slide-out panel over a dimmed page, never a full page) and a link to its template if you have one.

## Step 1: Gather inputs

In this order:
1. Copy (copy doc, ticket, pasted text).
2. Brand: colors, heading and body fonts, logo, any design system or Figma file.
3. Inspiration sites or a moodboard (layout only).
4. Target: an app screen (fixed device size) or a website homepage (Desktop 1440 plus Mobile 390).

If the person already gave a JSON brief, skip to Step 3.

## Step 2: Write the brief

Fill this shape. Every section gets exact copy plus a one-line description of how it looks.

```json
{
  "prompt": "One line: what this is and the feel (e.g. clean, minimal, premium).",
  "canvas": { "desktop": 1440, "mobile": 390 },
  "style": {
    "background": "",
    "primary_color": "",
    "text": "",
    "heading_font": "",
    "body_font": "",
    "aesthetic": "",
    "details": "surfaces, corner radius, shadows, whitespace, icon style"
  },
  "nav": { "items": [], "cta": "" },
  "sections": [
    { "type": "hero", "copy": { "eyebrow": "", "headline": "", "body": "", "cta": "" }, "visual": "", "style": "" }
  ],
  "footer": {},
  "inspiration": "layout only, keep brand colors and typography",
  "direction": "hierarchy and scanning goals",
  "avoid": ["gradients", "heavy borders", "excessive cards", "clutter"]
}
```

For app screens, swap `canvas` for `{ "size": "393x852", "device": "iPhone 16 Pro" }` and `nav` for `header` and `bottom_nav`.

Show the brief in one block and say which values you assumed. If the person is there, let them adjust it. If not, build from your best reading and list the assumptions at the end.

## Step 3: Build

- Homepage: set up text styles first (Desktop, Mobile, and Body shared by both).
- Sections in the brief's order. Each section's `style` line is the spec for how it looks.
- The accent color is a variable, so one change recolors every use.
- Real buttons, links and inputs. Touch targets at least 44px. Icons are clean outline SVGs, never emoji (emoji in the copy stays as copy).
- No fake status bars on app screens unless the brief asks for device chrome.
- Page layout: no long or stretched images, no plain copy-pasted bullet lists (use designed bullet blocks), no wide sections full of text.
- Auto-layout everywhere; no spacer frames; clip content off on parents of shadows.

Fonts: if a font is not available, put it first in the stack with the closest available fallback, and say so.

## Step 4: Fit and quality pass (before replying)

1. Height: add up padding, gaps and wrapped lines per section. On fixed app screens, content clears fixed elements (bottom nav, a raised center button) by at least 16px; tighten gaps or step the type down if not.
2. Contrast: small text at least 4.5:1, large text (24px or more) at least 3:1. White text on a light or warm accent often fails; use a darker shade for small text, or a dark button.
3. Copy: every string matches the brief exactly, and nothing extra was added.
4. One screenshot of the finished screen to confirm.

## Step 5: Hand over

Give the link, then a short list of decisions you made that were not in the brief (font fallback, contrast swaps, placeholder visuals). Offer one next step, such as variants or `homepage-directions`.
