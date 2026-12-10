---
name: site-02-copy-extract
description: Handoff Kit step 02. Turn a website copy doc (Google Doc, .docx or markdown) into clean per-page specs with tracked changes rejected, find the required pages, and list every page that is missing copy. Use on its own for "split this copy doc by page" or "what copy is missing".
---

# Step 02: Copy extract

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

Every later step builds from these specs, so this is where "copy is sacred" starts: the specs hold the doc's text byte for byte, and nothing downstream may add to them.

## House rules (edit for your team)

- **Copy is sacred.** Specs hold the doc's exact text: spelling, casing, punctuation, ampersands, quotes and line breaks kept. Nothing is rewritten, trimmed, summarized or added.
- **Tracked changes:** current copy, suggestions rejected (default). Change only if the designer says to accept suggestions.
- **Button labels** come only from bracketed lines like `[Book a call]`.
- **Required pages** (default, edit for your team): Terms & Conditions, Privacy Policy, 404, Blog Hub and Blog Post.

## Inputs

- The copy doc: a Google Doc (exported as .docx through a Drive connector), a .docx file, or markdown.
- The page list and grouping, if the designer has one. Otherwise derive it from the doc and show it.

## A. Extract

```
python scripts/parse_copy.py <file.docx | export.json | file.md> copy.txt
```

The script drops suggested insertions and restores suggested deletions, so `copy.txt` holds the accepted copy, one line per paragraph. Save everything in a working folder: `handoff_kit/<ProjectShort>/`.

## B. Split by page

- Find page boundaries from the doc's own markers (page titles, folder headings, emoji prefixes, heading levels) and map each to a page. Show the mapping when it is not obvious.
- Required pages often hide under other names (`Terms of Use`, `Privacy`, `Articles`, `Insights`). Search the whole doc before calling one missing.

## C. Write the specs

One JSON file per page in `specs/`, section by section, in doc order:
- `heading`, `paragraphs`, `list_items`
- `cards`: title / body / label groups
- `faq`: question / answer pairs
- `table`: rows
- `buttons`: bracketed labels
- `image_notes`: any image direction written in the doc

Every string byte for byte. Empty doc sections are recorded as empty, never filled.

## D. Missing copy

Write `missing_copy.json`: each page with no copy, or with empty sections, and which parts are missing. Required pages without copy are still built later, with obvious placeholder text.

## Project state

If a Figma mockups page already exists, save the page list and copy status into `project` (`page.setSharedPluginData('handoff_kit', 'project', JSON)`) and mark `steps.copy` done. If not, Step 03 reads the working folder and creates the page.

## Verify and report

1. Line count of `copy.txt` matches the doc's non-empty paragraphs.
2. Every doc line lands in exactly one page spec (no orphans, no duplicates).
3. Report: pages found (name and group), required pages found or missing, empty sections, bracketed buttons per page. Next: Step 03 Components.
