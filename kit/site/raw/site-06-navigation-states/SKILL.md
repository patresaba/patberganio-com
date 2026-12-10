---
name: site-06-navigation-states
description: "Handoff Kit step 06. Design every open navigation state in Figma that a static homepage never shows: each desktop dropdown in context, the mobile menu, and each expanded mobile submenu, with labels traced to the site's real page names."
---

# Step 06: Navigation states

Part of the Handoff Kit site pipeline: 01 Type, 02 Copy, 03 Components, 04 Desktop, 05 Mobile, 06 Navigation, 07 Assets, 08 Images, 09 Web Assets, 10 Handoff Check. Each step runs on its own; `build-site-mockups` runs them in order.

A homepage shows only the closed nav, so developers end up guessing every open state. This step designs them. Prerequisite: `Global / Nav` with Desktop and Mobile variants (Steps 03 and 05).

## House rules (edit for your team)

- **Copy is sacred.** Nav labels come only from the existing nav, the doc's page names and the footer. Never invent labels or marketing lines inside a menu. Leave out pages marked on hold.
- Auto-layout everywhere except the dropdown panel and dim overlay, which sit absolute over the page; no spacer frames. Clip content off on parents of shadowed panels.
- Colors bound to variables (overlays may use an unbound paint with opacity); text on styles.
- A contact item in any menu opens the team's contact pattern from Step 03, never a page.
- Return node IDs from every write.

## Inputs

Read `project` for the page list and groups. Ask only what is unclear: which nav items have dropdowns and what sits under each. If the doc has no nav or sitemap, derive the menus from the page list and groups, and say so.

## Section

A `Navigation States` Section directly left of the Components Section, top edges aligned, never overlapping.

## Desktop: one 1440 frame per dropdown

Name: `Nav • Desktop • <Item> open`.
- Clone the homepage's top section so the menu shows in context. In the clone's nav, mark the active item (accent color, open indicator such as `+` becoming `−`, and an accent bar under the item, matched to the homepage's style).
- Dim the page below the nav with a translucent dark overlay (about 70%).
- Dropdown panel: absolute, aligned to the content grid, directly under the nav, using the site's surface color, a subtle border and soft shadow.
- Inside: a small hub link to the parent page, a rule, then columns. Column heading in the heading style, a thin rule, then child links in the body style. Show one hover state. Headings in a row share a height so the rules line up.
- Typical panels: services as one column per pillar; locations as one column per region with its own one-line description from the doc; About as page links plus team names and titles from the doc.
- Plain links (no submenu) get no dropdown frame.

## Mobile: 390 frames, at least 844 tall

Names: `Nav • Mobile • Menu open` and `Nav • Mobile • <Item> expanded`.
- Full-screen menu: header with the logo and a close icon, then one row per nav item in the heading style with a submenu indicator or an arrow for plain links, rows split by thin rules.
- Expanded state: active row in the accent color, a small hub link, then groups with child links indented.
- Bottom actions: the homepage's primary and secondary buttons (for example contact and call), as Button instances.

## Verify and report

1. Screenshot every Navigation States frame: correct active indicator, aligned column rules, no clipped links, panel on the grid.
2. Every label traces to the nav, the doc's page names or the footer.
3. Save `project` (`steps.nav`, frame IDs). Report: frames built, labels derived from page names, menus left out and why. Next: Step 07 Asset sections.
