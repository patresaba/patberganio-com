---
name: homepage-directions
description: Run a homepage design project in Figma from brief to three polished options - three distinct moodboard directions, branded mid-fidelity wireframes from the real copy, then section-by-section polish, a brand pass and a copy sync. Use for "start the homepage", "make three homepage directions" or "moodboards for this client".
---

# Homepage directions

A direction skill from the Handoff Kit: the step before the site pipeline. It ends with an approved homepage, which is exactly what `build-site-mockups` starts from.

There are always three distinct directions, one per option (V1, V2, V3), and all three get built. The moodboard stage is about making them clearly different, not about picking one early. Each option is built from the real copy doc and brand guide, then refined section by section while the designer polishes by hand.

## House rules (edit for your team)

- Follow `design-principles` and `figma-craft`.
- Copy is sacred: every section uses the copy doc exactly as written.
- Inspiration changes layout only. The client's colors and type always stay.
- No glows, seal badges, stretched images, plain copy-pasted bullet lists or wide sections full of text.
- Reference screenshots are internal. They never appear on client-facing pages.

## Stage 0: Intake

Ask for everything in one message:
1. Creative brief.
2. Brand guide (PDF or a Figma branding file).
3. Copy doc. Read the live version every time the copy owner says it changed; never rely on a pasted copy. If copy is not ready, work from the brief.
4. Figma file link, target page, and where backups go.
5. Optional: sites the client likes or dislikes, and a sentence on the feel the designer wants.

### If the brief or brand guide is missing

Do not build moodboards until these are answered: what the client does, the audience, the homepage's main goal, brand colors, brand fonts, and any sub-brands.

If the designer has an assistant connected to the company's calls, mail and docs, give them this to paste there:

> I'm starting homepage design (three distinct options) for [Client]. Using everything you have on this client, answer each question below with the answer, the source, and UNKNOWN for anything you don't know. Don't guess.
> 1. Business and goals: what they do; every service, division or sub-brand and how they relate; main audiences and which matters most; the homepage's primary and secondary goal; what makes them different, in their words; main competitors with links; the current site and what they dislike about it.
> 2. Brand: where the brand guide and logo files are; brand colors as hex codes and any reserved for sub-brands; brand fonts and their web license; signature shapes, patterns or motifs and their rules; photography vs illustration vs icons, and anything banned; tone of voice; brand order when shown together.
> 3. Content and structure: where the copy doc is and how final it is; sitemap, navigation and footer; required legal or compliance lines; open placeholders and their owners; approved assets (photos, badges, awards, testimonials, team photos).
> 4. People and taste: who decides and who gives design feedback; sites they like or dislike and why; directions already shown and rejected, with the feedback; sensitivities (naming people, pricing claims, comparisons).
> 5. Setup: the Figma file and any existing style guide or wireframes; deadlines; how the work will be presented; whether any option has a different scope; development constraints (platform, component kit).
> End with a short list of the UNKNOWNs to chase.

Otherwise, ask the designer directly (multiple choice where possible):
- Brief: what the client does and which services or sub-brands are on the homepage; the main audience; the homepage's primary action; three words for the feel; liked or hated sites; must-have sections or claims; any option with a different scope.
- Brand: logo files; brand colors and any reserved for sub-brands; brand fonts; signature shapes or motifs; imagery preference and anything banned; tone of voice; brand order.

### Fonts

Check every family and style loads before building. If one does not, name the exact family and style and wait for the designer to add it.

### Project rules

Write these down before building, and ask about any the brief does not settle:
- Corner radius per option (for example one option 4 to 8px, the others sharp).
- Signature shape use: how sparingly, and its exact geometry.
- Color roles: which hues are reserved, what anchors the page (for example the footer and CTA band color), how minimal the palette is.
- Brand order wherever several brands appear together.

## Stage 1: Three moodboard directions

- Research real sites in the client's industry and adjacent ones. Pick 3 or 4 references per direction.
- Capture full-page and section screenshots and place them in Figma.
- Build three boards, V1, V2 and V3. Each board has:
  - a one-line summary (for example "Editorial and calm", "Bold and product-led");
  - the references, each with a note on what to take from it (layout, hero style, type treatment, shape use);
  - the client's own colors, type and shapes next to them, so the direction is shown on their brand.
- Make the three clearly different in layout style, shape language (corners, icon containers), photography versus graphics, and how the brand motif shows up. If two boards converge, swap references before showing them.
- Flag references that clash with brand rules.
- The designer edits each board (cuts, swaps or moves references between directions). All three approved boards become the briefs for V1, V2 and V3.

## Stage 2: Brand foundations in Figma

- Color variables (the main palette plus each sub-brand family, lightest to darkest), a font family variable and font style variables.
- Text styles, created before any layout, with the font family bound to its variable:
  - Desktop: H1, H2, H3, H4, Eyebrow.
  - Mobile: H1, H2, H3, H4, Eyebrow (scaled down from Desktop).
  - Body, shared by both: Large, Regular, Small, Label, Button, Caption.
  - Set size, line height, letter spacing and weight for each, and use them on every text layer.
- Logo components (primary, reversed, marks).
- Source frames for brand patterns and motifs, kept on the canvas so they can be cloned.

## Stage 3: Mid-fidelity branded wireframes (one per direction)

- Build every section from the copy doc, exactly as written, with the text styles and brand colors, following that option's moodboard for layout.
- Placeholder visuals and simple UI mockups only; no final imagery yet.
- If an option drops a sub-brand, remove it everywhere: nav, cards, footer, legal lines, logo taglines and pattern colors.

## Stage 4: Section-by-section polish

- The designer sends a screenshot and a note. Edit in place, screenshot to verify, then reply.
- Before any large or multi-section pass, back up the affected frames with a dated name.
- If something reads as busy, simplify rather than add.
- Keep the three options distinct. A fix in one does not spread to the others unless asked.
- Re-read node IDs after the designer duplicates or rebuilds frames.

## Stage 5: Brand pass

- Patterns: use the official pattern built from the real brand marks, never improvised shapes. Keep them subtle (around 20% opacity), clipped and faded, and off body text. Drop the colors of any brand an option excludes. Use the motif differently in each option.
- Make the CTA the page's closer (for example a dark band with a brand illustration).
- Use the signature shape sparingly and with the right geometry.

## Stage 6: Copy sync and QA

- Read the live copy doc again. Diff every section, the header and the footer against all three options (see `copy-audit`), apply the changes, and list anything the doc leaves open.
- Header and footer: casing, order, dropdown indicators, link vs button treatment, legal lines and placeholders exactly as written.
- QA: copy word for word, every text layer on a style, auto-layout, shadows not clipped, backups present, hidden layers named.
- Report what changed, what was flagged and the decisions the designer needs to make. Once one option is approved, `build-site-mockups` takes it from there.
