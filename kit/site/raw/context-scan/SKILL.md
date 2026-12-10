---
name: context-scan
description: Read-only scan of a Figma file (and its copy doc, ticket or design system) before any work starts, producing a short context brief of what exists, the conventions in use, and the gaps and risks. Use for "scan this file first", "what's in this Figma file" or before running any build skill on an unfamiliar file.
---

# Context scan

A foundation skill from the Handoff Kit. It changes nothing. It reads what is already there so every later step builds on the file's real conventions instead of guessing them.

Run it once per file, or again when the file has changed a lot. The build skills reuse its brief.

## House rules (edit for your team)

- **Read only.** No writes, no renames, no cleanup, even of obvious problems. Problems go in the brief.
- Broad reads return names, IDs and counts only. Fetch details only for what the task needs.
- One file-wide inventory per call (pages, variables, text styles, components), so no single read gets too large.
- Say what you could not see (no access to a library, a private copy doc, a font not installed).

## Inputs

- The Figma file link (and the page the work is on, if known).
- Optional: the copy doc, the ticket, the design system or library file, the codebase.
- Optional: what the work is going to be, so the scan can focus.

## A. Map the file

- Pages: name, ID and top-level frame count for each.
- On the working page: the top-level frames and sections, their sizes and positions. Note the breakpoints in use (for example 1440 and 390).
- Anything that looks like a source of truth: an approved homepage, a style guide page, a component page, a handoff page.

## B. Inventory the system

- Libraries connected to the file, and which ones the working page actually uses.
- Variable collections: name, modes and variable count. Note the naming pattern (for example `color/brand/primary`, `spacing/16`).
- Text styles: count, naming pattern, families and styles. Check every family loads.
- Effect and paint styles: count and naming pattern.
- Components and component sets: count, naming pattern, where they live.

## C. Read the conventions

- Naming of pages, frames, sections and layers.
- Canvas habits: section colors, labels, where backups and archives go.
- Layout habits: grid or column widths, common gaps and paddings, corner radii.
- Content patterns the team always uses (contact pattern, required legal pages, footer structure).

## D. Check the content sources

- Where the copy lives and how final it is (status lines, tracked changes, dates).
- Pages or sections with no copy yet.
- For a ticket: the user story, acceptance criteria, linked designs and open comments.

## E. Find the gaps and risks

- Text layers with no text style, fills not bound to variables, detached instances (counts plus a few example node IDs).
- Fonts that do not load in the plugin.
- Duplicate or conflicting tokens and styles.
- Missing states or breakpoints for the work ahead.
- Anything that would block the next step.

## Output: the context brief

```
# Context brief: <file name>, <YYYY-MM-DD>

Working page: <name> (<id>)
Source of truth: <frame name and id>
Breakpoints: <list>

System
- Libraries: <list, and which are in use>
- Variables: <collections, modes, counts, naming pattern>
- Text styles: <count, pattern, families> (fonts that fail to load: <list>)
- Components: <count, pattern, location>

Conventions
- <naming, canvas, layout and content habits worth following>

Content
- Copy: <where, status>; missing for: <pages or sections>

Gaps and risks
- <item>: <count>, e.g. <node ids>

Not checked
- <what you could not see, and why>
```

Keep it under a page. Hand it to the next skill, or stop here when this skill runs alone.
