---
name: site-08-images
description: Handoff Kit step 08. Source, record and place real photos in every image slot of the mockups in Figma, from the source the designer picks at the start (brand library, free stock, a paid stock account with a price cap, AI images, or placeholders), keeping page slots and asset frames in sync.
---

# Step 08: Images

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

Prerequisite: the slot list from Step 07 (`slots` on the mockups page or `slots.json`). If it is missing, run Step 07 first.

## House rules (edit for your team)

- No long or stretched images; pick photos whose shape fits the slot.
- No photos of real public figures, and no recognizable people from a brand library without the team confirming they may be used.
- Never overwrite images a designer placed by hand.
- Never spend money or credits beyond what the designer approved.
- Return node IDs and image hashes from every write.

## 1. Ask which source (every run, one message)

Ask the designer which source to use. They can pick more than one, in order of preference. The options and what each needs are in `sources.md` in this skill folder:

| Source | What you need from the designer |
|---|---|
| **Brand or client library** | Where it is: a folder, a Figma page, or a shared drive link |
| **Free stock** (Unsplash, Pexels or similar) | Go-ahead to use a browser or the site's API; confirm the license fits their use |
| **Paid stock account** (Adobe Stock, Shutterstock, Getty or similar) | Which service, that they are signed in, the **price cap per photo** (for example 1 credit), the total they approve, and the go-ahead to license |
| **AI-generated** | Confirmation the brand allows AI imagery, and which tool |
| **Placeholders only** | Nothing; slots keep a documented placeholder |

In the same message, also collect:
- The **creative brief** or brand direction (audience, mood, setting, people, color feel, banned imagery). Save it as `brief.txt`.
- **Downloads:** access to the folder files will land in, if photos come from a browser.
- **Figma upload:** the go-ahead to upload photos into this file.
- **Count:** the number of photos from the slot list (plus Step 09 photos if it will run, so sourcing happens in one pass).

Ask every run; never carry permissions over from another run. If a permission is declined, leave those slots on documented placeholders and report what is waiting.

## 2. Pick per slot

- Choose the photo that fits that section's copy, any `image_notes` from the spec, and the brief.
- Keep the set consistent: same lighting and style, no clashing looks, no repeats unless the design repeats.
- Prefer shapes that fit the slot: landscape for bands, portrait for cards and team photos.

## 3. Get the files, by source

- **Brand library:** pick from the given location. Do not edit originals.
- **Free stock:** check each photo's license on its own page before downloading. Record the photographer and page URL.
- **Paid stock:** search photos only. Never trust a search grid for price: open the asset page or license dialog and license **only** when it shows a price at or under the approved cap. Before licensing, check the log and the account's license history, since a photo already licensed can usually be downloaded again at no cost. Stop if a sign-in wall, modal or price you cannot confirm appears.
- **AI-generated:** generate with the approved tool, matching the brief. Name each file with an `AI_` prefix so it is never mistaken for a real photo.
- **Placeholders:** leave the slot's neutral fill and name the frame with ` [Placeholder]`.

## 4. Record

Log every photo in `images.json`: slot, source, ID, title, page URL, license or credits used, file name, and a running total of anything spent.

## 5. Upload and place

- Bring the files into the workspace, downscale anything over about 3000px on the long edge, and upload them into the Figma file. Save each image hash in `images.json`.
- Apply each hash (scaleMode FILL) to the slot's Desktop and Mobile page slots and to the matching `Desktop_` / `Mobile_` asset frames. On frames with stacked IMAGE fills, replace the top visible one.

## Verify and report

1. Every slot has a photo or a flagged placeholder; every paid photo is at or under the cap; the spend total matches the log.
2. Each asset frame's fill matches its page slot.
3. Screenshot one Desktop and one Mobile page per group: no awkward crops, no faces cut off.
4. Save `images` and `project` (`steps.images`). Report: photos by source, total spent, skipped slots and blockers. Next: Step 09 Web assets.
