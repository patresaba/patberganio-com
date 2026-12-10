---
name: site-09-web-assets
description: "Handoff Kit step 09. Build a website's launch assets in Figma from the approved design: a presentation cover with device mockups, a full-width homepage screenshot, social share images (Open Graph and X/Twitter sizes) and favicons in every standard size. Use on its own for \"make the OG images and favicons\"."
---

# Step 09: Web assets

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

The small assets every launch needs and nobody remembers until the week of launch. Prerequisite: the approved homepage (Desktop, and Mobile from Step 05 for the device mockups) and the brand's logo.

## House rules (edit for your team)

- **Copy is sacred.** No new marketing lines on any asset. Text, if any, comes from the copy doc or the brief.
- Photos come from Step 08 (or the same source and rules, if new ones are needed).
- Logos are instances or exact copies of the brand's logo, never redrawn.
- Return node IDs from every write.

## Inputs

- `<Project>`: the project's short name with no spaces.
- The logo, in full and icon-only versions. If there is no icon-only version, ask before cropping one from the full logo.
- The favicon background color (default: the brand's primary color, or white if the mark is dark).

## Build

A `Web Assets` Section at the right end of the mockups page's top row, holding these frames:

| Frame | Size | Contents |
|---|---|---|
| `<Project>_Cover` | 1920 x 1080 | Brand photo under a dark overlay, the logo near the top center, device mockups of the homepage (desktop in front, tablet and phone overlapping, using `Homepage • Mobile` for the phone) |
| `<Project>_Screenshot` | 1920 wide | A straight capture of the homepage's top (nav and hero) at full width |
| `<Project>_Share_OG` | 1200 x 630 | Full-bleed brand photo with the logo centered, for Facebook, LinkedIn and most link previews |
| `<Project>_Share_X` | 1200 x 675 | The same treatment at the X / Twitter large card size |
| `<Project>_Favicon_512x512` | 512 x 512 | Icon-only logo centered on the favicon background |
| `<Project>_Favicon_180x180` | 180 x 180 | Apple touch icon |
| `<Project>_Favicon_64x64` | 64 x 64 | |
| `<Project>_Favicon_32x32` | 32 x 32 | |
| `<Project>_Favicon_16x16` | 16 x 16 | Simplify the mark if fine detail disappears at this size, and say so |

Lay the frames out in one row with a `FAVICONS` label above the favicon row, evenly spaced, never overlapping.

## Verify and report

1. Every frame exists at its exact size and is named exactly as above.
2. Zoom check at 100%: the logo is crisp and centered; the 16 and 32 favicons are still readable.
3. Share images keep the logo inside a safe center area (about 80% of the width), since some platforms crop the edges.
4. Save `project` (`steps.web_assets`). Report: frames built, photos used, any favicon simplification. Next: Step 10 Handoff check.
