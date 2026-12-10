# Default handoff checklist

Used by `site-10-handoff-check` when a team has not set its own. Edit freely: the check audits only what is listed here.

## Copy

| Checklist item | Details / criteria |
|---|---|
| Copy matches the doc | Every Desktop page's visible text matches the copy doc line for line (no additions, removals or edits) |
| Buttons match the doc | Every button label comes from a bracketed doc line; buttons without one are hidden |
| Missing copy flagged | Pages without copy use obvious placeholder text, and every placeholder layer ends in ` [Placeholder]` |

## Desktop completion

| Checklist item | Details / criteria |
|---|---|
| Every page built | Each page in the page list has a `<Page> • Desktop` frame at 1440 wide |
| Required pages | Terms & Conditions, Privacy Policy, 404, Blog Hub and Blog Post exist |
| Built from components | Page sections are instances of `Global /` and `Inner /` component sets, not detached copies |
| Consistent globals | Nav, CTA and footer are the same components on every page |

## Mobile completion

| Checklist item | Details / criteria |
|---|---|
| Every page has Mobile | Each Desktop frame has a `<Page> • Mobile` twin at 390 wide, homepage included |
| Text parity | Mobile text matches Desktop text in the same order |
| No overflow | Nothing wider than 390; no horizontal scroll; tables restacked |
| Tap targets | Buttons and links at least 44px high |

## System and structure

| Checklist item | Details / criteria |
|---|---|
| Text styles | Every text layer uses a text style |
| Variables | Fills and strokes bound to color variables (images excepted) |
| Auto-layout | Layouts use auto-layout; no empty frames or groups used as spacers |
| Shadows not clipped | Clip content is off on parents of shadowed elements |
| Contact pattern | The contact pattern is one shared component, used the same way everywhere, and is not a standalone page unless the team's rules say so |

## Navigation

| Checklist item | Details / criteria |
|---|---|
| Desktop dropdowns | Every nav item with a submenu has a `Nav • Desktop • <Item> open` frame |
| Mobile menu | `Nav • Mobile • Menu open` exists, plus an expanded frame for each submenu |
| Real labels | Every nav label traces to the nav, the doc's page names or the footer |

## Images and assets

| Checklist item | Details / criteria |
|---|---|
| Asset sections | Every page with images has an `Assets • <Page>` Section with `Desktop_` and `Mobile_` frames |
| In sync | Each asset frame's fill matches its page slot |
| Sourced and logged | Every slot has a logged photo (source, ID, license or credits) or a frame named ` [Placeholder]` |
| No stretched images | Images fit their slots; no tall or stretched strips |

## Web assets

| Checklist item | Details / criteria |
|---|---|
| Cover and screenshot | `<Project>_Cover` (1920 x 1080) and `<Project>_Screenshot` (1920 wide) exist |
| Share images | `<Project>_Share_OG` (1200 x 630) and `<Project>_Share_X` (1200 x 675) exist, logo inside the safe center area |
| Favicons | 512, 180, 64, 32 and 16 px favicons exist and stay readable at small sizes |

## Naming and canvas

| Checklist item | Details / criteria |
|---|---|
| Frame names | Frames follow `<Page> • Desktop` / `<Page> • Mobile` |
| No generic names | No `Rectangle 123`, `Group 12`, `Frame 170` or `image 14` in delivered frames |
| No typos or duplicates | No misspelled layer or section names; no duplicated Sections |
| Tidy canvas | Sections do not overlap; every page sits in its own Section |
