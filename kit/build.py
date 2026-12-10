#!/usr/bin/env python3
"""Build the Handoff Kit docs site (kit.patberganio.com) from the kit's SKILL.md files."""
import html, re, shutil, pathlib, zipfile
import markdown

KIT = pathlib.Path("/home/claude/handoff-kit")
OUT = pathlib.Path("/home/claude/kit-site/dist")
IMG = pathlib.Path("/home/claude/patberganio-com/img/kit")
PORTFOLIO = "https://www.patberganio.com"
VERSION, UPDATED = "v0.3", "December 2026"

GROUPS = [
    ("found", "Foundations", "What every skill reads first: the principles, the file's context, and the build standard.",
     ["design-principles", "context-scan", "figma-craft"]),
    ("dir", "Direction", "From a brief and a brand to an approved homepage or a first screen.",
     ["homepage-directions", "brief-to-screen"]),
    ("site", "Site pipeline", "From an approved homepage and a copy doc to every page, ready to build.",
     ["build-site-mockups", "site-01-type-setup", "site-02-copy-extract", "site-03-components", "site-04-desktop-pages",
      "site-05-mobile-pages", "site-06-navigation-states", "site-07-asset-sections", "site-08-images",
      "site-09-web-assets", "site-10-handoff-check"]),
    ("spec", "Spec pipeline", "From a ticket with a user story to a spec engineers can build from.",
     ["ticket-to-spec", "spec-01-frame", "spec-02-concepts", "spec-03-states", "spec-04-write-spec"]),
    ("check", "Reviews", "Run on any Figma file, page or flow, any time.", ["copy-audit", "usability-audit", "design-system-audit", "spacing-pass"]),
]
TITLES = {
    "build-site-mockups": "Run the site pipeline", "site-01-type-setup": "Type setup", "site-02-copy-extract": "Copy extract",
    "site-03-components": "Components", "site-04-desktop-pages": "Desktop pages", "site-05-mobile-pages": "Mobile pages",
    "site-06-navigation-states": "Navigation states", "site-07-asset-sections": "Asset sections", "site-08-images": "Images",
    "site-09-web-assets": "Web assets", "site-10-handoff-check": "Handoff check", "ticket-to-spec": "Run the spec pipeline",
    "spec-01-frame": "Frame", "spec-02-concepts": "Concepts", "spec-03-states": "States", "spec-04-write-spec": "Write spec",
    "copy-audit": "Copy audit", "design-principles": "Design principles", "context-scan": "Context scan", "figma-craft": "Figma craft",
    "homepage-directions": "Homepage directions", "brief-to-screen": "Brief to screen", "usability-audit": "Usability audit",
    "design-system-audit": "Design system audit", "spacing-pass": "Spacing pass",
}
STEP = {"build-site-mockups": "All", "ticket-to-spec": "All", **{n: "Check" for n in ["copy-audit", "usability-audit", "design-system-audit", "spacing-pass", "design-principles", "context-scan", "figma-craft", "homepage-directions", "brief-to-screen"]}}
for n in TITLES:
    m = re.match(r"(site|spec)-(\d\d)-", n)
    if m: STEP[n] = m.group(2)
IO = {  # (starts from, hands back)
    "build-site-mockups": ("An approved homepage in Figma and the site's copy doc", "Every page on Desktop and Mobile, nav states, images, launch assets and a handoff report"),
    "site-01-type-setup": ("An approved homepage in Figma", "Desktop, Mobile and Body text styles, applied and documented on a Typography frame"),
    "site-02-copy-extract": ("A copy doc (Google Doc, .docx or markdown)", "Clean per-page specs with tracked changes rejected, and a list of pages missing copy"),
    "site-03-components": ("The homepage plus the page specs from step 02", "A mockups page and Desktop component sets for every repeating module"),
    "site-04-desktop-pages": ("The step 03 components and the page specs", "Every inner page at 1440, copy audited against the doc"),
    "site-05-mobile-pages": ("The finished Desktop pages and their components", "Mobile variants and 390 frames whose text matches Desktop exactly"),
    "site-06-navigation-states": ("The site's nav and its real page names", "Every desktop dropdown and mobile menu state, in context"),
    "site-07-asset-sections": ("Finished Desktop and Mobile pages", "One Assets section per page and a slot list for image sourcing"),
    "site-08-images": ("The slot list from step 07 and the image source you pick", "Real photos placed in every slot, recorded and in sync"),
    "site-09-web-assets": ("The approved design", "A cover, a homepage screenshot, social share images and favicons"),
    "site-10-handoff-check": ("A mockups page and a handoff checklist (the kit's or yours)", "A pass, partial, issue or missing report with Figma evidence"),
    "ticket-to-spec": ("A ticket with a user story, and your design system", "Concepts, a chosen direction with every state, and an approved spec back on the ticket"),
    "spec-01-frame": ("A ticket with a user story", "A framing block: who, problem, outcome, constraints, assumptions and questions"),
    "spec-02-concepts": ("An agreed framing block and your design system", "2 to 4 different concepts with tradeoffs, and a person's pick"),
    "spec-03-states": ("A chosen concept, or any existing screen", "The full flow with every state, checked against usability and accessibility basics"),
    "spec-04-write-spec": ("Finished states and the framing block", "A developer-ready spec with acceptance criteria, written back only after approval"),
    "copy-audit": ("A Figma page and the copy doc it was built from", "Every missing, extra and changed line, plus Desktop and Mobile parity"),
    "design-principles": ("Any design, plan or decision", "The 10 principles every skill follows, or a review of work against them"),
    "context-scan": ("A Figma file, plus any copy doc, ticket or design system", "A one-page context brief: pages, system, conventions, content, gaps and risks"),
    "figma-craft": ("Any build in Figma, or a frame to lint", "The build standard every skill follows, or a lint report with fixes"),
    "homepage-directions": ("A creative brief, a brand guide and a copy doc", "Three distinct directions polished into homepage options, ready for the site pipeline"),
    "brief-to-screen": ("A request, copy and brand basics", "A structured JSON brief, then the screen or homepage built from it"),
    "usability-audit": ("A Figma design, a live page or screenshots", "A scored audit with severity, heuristic, location and fix for every finding"),
    "design-system-audit": ("A frame or page and its design system", "Drift counts with node IDs, coverage numbers and a fix-first list"),
    "spacing-pass": ("A frame or page and the file's spacing variables", "Spacing checked against a proximity scale, fixed on request"),
}
GATES = {"site-08-images": "Asks which image source to use, and approves any spend", "spec-02-concepts": "A person picks the concept",
         "spec-04-write-spec": "A person approves before anything goes back to the ticket", "ticket-to-spec": "Two: the concept pick, and spec approval",
         "build-site-mockups": "One intake message, then runs without stopping",
         "homepage-directions": "The designer edits the moodboards and approves an option", "brief-to-screen": "The person can adjust the brief before the build"}
DEMO = {"site": ("#agency-ai-workflow", "See the review step run on a demo site"), "check": ("#agency-ai-workflow", "See a copy audit catch five planted mistakes"),
        "spec": ("#enterprise-ai-workflow", "See a demo ticket go from concepts to a spec"),
        "found": ("#agency-ai-workflow", "See the principles at work in a real review"), "dir": ("#agency-ai-workflow", "See where the site pipeline picks up")}

ORDER = [n for _, _, _, ns in GROUPS for n in ns]
GROUP_OF = {n: g for g, _, _, ns in GROUPS for n in ns}
GNAME = {g: name for g, name, _, _ in GROUPS}


def read_skill(name):
    raw = (KIT / "skills" / name / "SKILL.md").read_text()
    fm, body = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S).groups()
    import yaml
    desc = yaml.safe_load(fm)["description"].strip()
    body = re.sub(r"\A\s*# .*\n", "", body, count=1)  # drop the H1, the page has its own
    return desc, body, raw


def summary(desc):
    s = re.sub(r"^Handoff Kit (spec )?step \d\d\.\s*", "", desc)
    return s


def esc(s): return html.escape(s, quote=True)


def fix_lists(text):
    """Python-Markdown needs a blank line before a list; GitHub does not. Add one outside code fences."""
    item = re.compile(r"\s*(?:[-*+] |\d+\. )")
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"): fence = not fence
        if not fence and item.match(line) and out and out[-1].strip() and not item.match(out[-1]) and not out[-1].lstrip().startswith(("|", "```")) and not out[-1].startswith((" ", "\t")):
            out.append("")
        out.append(line)
    return "\n".join(out)


def md(text):
    text = fix_lists(text)
    m = markdown.Markdown(extensions=["fenced_code", "tables", "toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2-2"}})
    out = m.convert(text)
    toc = [(t["id"], t["name"]) for t in m.toc_tokens] if m.toc_tokens else []
    flat = []
    for t in m.toc_tokens:
        flat.append((t["id"], html.unescape(t["name"])))
    # turn `skill-name` references into links
    def link(mo):
        n = mo.group(1)
        return f'<a class="ref" href="/skills/{n}/"><code>{n}</code></a>' if n in TITLES else mo.group(0)
    out = re.sub(r"<code>([a-z0-9-]+)</code>", link, out)
    return out, flat


LOGO = '<svg width="26" height="26" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="9" fill="#1a1918"/><path d="M9 11h14M9 16h9M9 21h11" stroke="#fbfaf8" stroke-width="2.4" stroke-linecap="round"/><circle cx="23" cy="21" r="2.6" fill="#8fd3b4"/></svg>'


def sidebar(cur):
    h = ['<nav class="side" aria-label="Skills">']
    h.append(f'<a class="side-top{" on" if cur=="home" else ""}" href="/">Overview</a>')
    h.append(f'<a class="side-top{" on" if cur=="install" else ""}" href="/install/">Install</a>')
    for g, name, _, ns in GROUPS:
        h.append(f'<p class="side-h"><span class="dot g-{g}"></span>{name}</p><ul>')
        for n in ns:
            h.append(f'<li><a href="/skills/{n}/"{" class=on aria-current=page" if n==cur else ""}><span class="st">{STEP[n] if STEP[n] not in ("All","Check") else ("All" if STEP[n]=="All" else "")}</span>{TITLES[n]}</a></li>')
        h.append("</ul>")
    h.append("</nav>")
    return "".join(h)


def page(title, desc, cur, main, toc=None, path="/"):
    rail = ""
    if toc:
        rail = '<aside class="rail"><p class="rail-h">On this page</p>' + "".join(f'<a href="#{i}">{esc(n)}</a>' for i, n in toc) + "</aside>"
    full_title = f"{title} · Handoff Kit" if cur != "home" else "Handoff Kit · AI skills for design production in Figma"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full_title)}</title><meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full_title)}"><meta property="og:description" content="{esc(desc)}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&family=Bricolage+Grotesque:opsz,wght@12..96,500..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css"></head>
<body>
<header class="top"><a class="brand" href="/">{LOGO}<span>Handoff Kit</span><em>{VERSION}</em></a>
<nav class="top-nav"><a href="/#skills">Skills</a><a href="/install/">Install</a><a href="/handoff-kit.zip" download>Download</a><a href="https://github.com/patresaba/handoff-kit">GitHub</a><a class="by" href="{PORTFOLIO}">By Pat Berganio</a></nav>
<details class="mnav"><summary>Menu</summary>{sidebar(cur)}</details></header>
<div class="shell">{sidebar(cur)}<main id="main">{main}</main>{rail}</div>
<footer class="foot"><div><p class="foot-h">Handoff Kit</p><p>Open source AI skills for the production half of design work. MIT license.</p></div>
<div><p class="foot-h">Use it</p><a href="/install/">Install</a><a href="/handoff-kit.zip" download>Download the kit</a><a href="https://github.com/patresaba/handoff-kit">Source on GitHub</a></div>
<div><p class="foot-h">See it run</p><a href="{PORTFOLIO}/#agency-ai-workflow">Site pipeline case study</a><a href="{PORTFOLIO}/#enterprise-ai-workflow">Spec pipeline case study</a></div>
<div><p class="foot-h">Made by</p><a href="{PORTFOLIO}">Pat Berganio</a><a href="mailto:patberganio@gmail.com">patberganio@gmail.com</a></div>
<p class="foot-meta">{VERSION} · Updated {UPDATED}</p></footer>
<script>document.querySelectorAll('[data-copy]').forEach(b=>b.addEventListener('click',()=>{{navigator.clipboard&&navigator.clipboard.writeText(b.getAttribute('data-copy')).then(()=>{{const t=b.textContent;b.textContent='Copied';setTimeout(()=>b.textContent=t,1400)}})}}));</script>
</body></html>"""


def copybox(cmd):
    return f'<div class="cmd"><code>{esc(cmd)}</code><button type="button" data-copy="{esc(cmd)}">Copy</button></div>'


def skill_page(n):
    desc, body, raw = read_skill(n)
    g = GROUP_OF[n]
    content, toc = md(body)
    i = ORDER.index(n)
    prev_n = ORDER[i - 1] if i > 0 and GROUP_OF[ORDER[i - 1]] == g else None
    next_n = ORDER[i + 1] if i + 1 < len(ORDER) and GROUP_OF[ORDER[i + 1]] == g else None
    st = STEP[n]
    badge = {"All": "Runs every step", "Check": {"found": "Foundation", "dir": "Direction", "check": "Review"}.get(g, "Standalone")}.get(st, f"Step {st}")
    starts, gives = IO[n]
    gate = GATES.get(n)
    extra = sorted(p.relative_to(KIT / "skills" / n).as_posix() for p in (KIT / "skills" / n).rglob("*") if p.is_file() and p.name != "SKILL.md")
    files = "".join(f'<a href="/raw/{n}/{f}">{f}</a>' for f in ["SKILL.md"] + extra)
    demo_href, demo_label = DEMO[g]
    pn = '<nav class="pn">' + (f'<a class="prev" href="/skills/{prev_n}/"><span>Previous</span>{TITLES[prev_n]}</a>' if prev_n else "<span></span>") + \
        (f'<a class="next" href="/skills/{next_n}/"><span>Next</span>{TITLES[next_n]}</a>' if next_n else "<span></span>") + "</nav>"
    main = f"""<article class="doc">
<p class="crumb"><span class="dot g-{g}"></span>{GNAME[g]} · {badge}</p>
<h1>{TITLES[n]}</h1>
<p class="lede">{esc(summary(desc))}</p>
<dl class="glance g-{g}">
<div><dt>Starts from</dt><dd>{esc(starts)}</dd></div>
<div><dt>Hands back</dt><dd>{esc(gives)}</dd></div>
<div><dt>{"Human gate" if gate else "Runs alone"}</dt><dd>{esc(gate) if gate else "Yes. Give it these inputs and it runs without the other steps."}</dd></div>
</dl>
<div class="use">{copybox(f"cp -r handoff-kit/skills/{n} .claude/skills/")}<div class="files"><span>Files</span>{files}</div></div>
<div class="body">{content}</div>
<a class="demo" href="{PORTFOLIO}/{demo_href}"><span>See it run</span>{demo_label} →</a>
{pn}
<p class="meta">Skill name <code>{n}</code> · {VERSION} · Updated {UPDATED}</p>
</article>"""
    return page(TITLES[n], summary(desc), n, main, toc, f"/skills/{n}/")


def home():
    cards = []
    for g, name, blurb, ns in GROUPS:
        steps = []
        for n in ns:
            st = STEP[n]
            label = {"All": "Run all", "Check": ""}.get(st, st)
            steps.append(f'<a class="step" href="/skills/{n}/"><span class="st">{label}</span><b>{TITLES[n]}</b><span class="io">{esc(IO[n][1])}</span></a>')
        cards.append(f'<section class="grp g-{g}" id="{g}"><header><p class="crumb"><span class="dot g-{g}"></span>{name} · {len([n for n in ns if STEP[n] not in ("All",)])} {"steps" if g in ("site","spec") else "skills"}</p><h2>{blurb}</h2></header><div class="steps">{"".join(steps)}</div></section>')
    rules = [("Copy is sacred", "Text comes from the copy doc, word for word. Missing copy is reported, never filled in."),
             ("Build from the system", "Components, text styles and variables first. Gaps are listed, not improvised."),
             ("Auto-layout, never spacers", "Spacing comes from gap and padding, not empty frames."),
             ("People make the calls", "The agent drafts and checks. A person picks the direction, approves spend and signs off."),
             ("Verify before reporting", "Every step ends with a real check, not just a screenshot.")]
    rl = "".join(f'<li><span class="rn">{i+1:02d}</span><div><b>{a}</b><p>{b}</p></div></li>' for i, (a, b) in enumerate(rules))
    main = f"""<section class="hero">
<p class="crumb">Open source · {VERSION} · {len(ORDER)} skills</p>
<h1>The production half of design, as AI skills.</h1>
<p class="lede">Handoff Kit covers the stretch between "the direction is approved" and "this is ready to build." Point an agent that can drive Figma at an approved homepage or a ticket, and it runs the same steps a design lead would, with a person making every call that matters.</p>
<div class="cta"><a class="btn dark" href="/install/">Install the kit</a><a class="btn" href="/handoff-kit.zip" download>Download .zip</a><a class="btn" href="https://github.com/patresaba/handoff-kit">View on GitHub</a></div>
</section>
<section class="proof">
<figure><img src="/img/site-after.webp" alt="A demo Services page built and checked by the site pipeline" loading="lazy"><figcaption><b>Site pipeline</b> A demo page, built from a copy doc and checked line by line.</figcaption></figure>
<figure class="ph"><img src="/img/state-default.webp" alt="A demo receipt inbox screen from the spec pipeline" loading="lazy"><img src="/img/state-error.webp" alt="The same screen in its error state" loading="lazy"><figcaption><b>Spec pipeline</b> One chosen concept, with every state designed.</figcaption></figure>
</section>
<div id="skills"></div>
{"".join(cards)}
<section class="rules"><h2>The rules every skill follows</h2><ol>{rl}</ol><p class="more"><a class="ref" href="/skills/design-principles/"><code>design-principles</code></a> has all ten, and <a class="ref" href="/skills/figma-craft/"><code>figma-craft</code></a> has the build standard.</p></section>
<section class="why"><h2>Why it exists</h2><p>Most AI design tools help you decide what to build. Very few help with the production work after that decision: turning one approved page into a full, consistent, developer-ready site, or turning a vague ticket into a spec engineers can build from. That is where teams lose weeks. In agency production use, a version of the site pipeline helped cut full website builds from 12 to 16 weeks down to 8.</p>
<p>Every skill runs on its own. The two run-all skills, <a class="ref" href="/skills/build-site-mockups/"><code>build-site-mockups</code></a> and <a class="ref" href="/skills/ticket-to-spec/"><code>ticket-to-spec</code></a>, run a whole pipeline in order.</p></section>"""
    return page("Handoff Kit", "Open source AI skills for the production half of design work in Figma: a site pipeline, a spec pipeline and checks.", "home", main)


def install():
    main = f"""<article class="doc">
<p class="crumb">Use the kit</p><h1>Install</h1>
<p class="lede">Handoff Kit is a folder of <code>SKILL.md</code> files. Any agent that reads skills and can drive Figma can run it, for example Claude Code with the Figma MCP server.</p>
<div class="body">
<h2 id="get">1. Get the kit</h2><p>Download the zip and unpack it next to your project, or clone it from <a href="https://github.com/patresaba/handoff-kit">GitHub</a>.</p>
<div class="cta"><a class="btn dark" href="/handoff-kit.zip" download>Download handoff-kit.zip</a></div>
<h2 id="copy">2. Copy the skills in</h2><p>For one project, copy the folders into the project's skills folder:</p>{copybox("cp -r handoff-kit/skills/* .claude/skills/")}
<p>For every project on your machine:</p>{copybox("cp -r handoff-kit/skills/* ~/.claude/skills/")}
<p>Keep the folders side by side. Some skills use files from their neighbors, for example the copy parser in <a class="ref" href="/skills/site-02-copy-extract/"><code>site-02-copy-extract</code></a>.</p>
<h2 id="connect">3. Connect what the skills use</h2><ul><li>Figma, through the Figma MCP server or another way to run the Figma Plugin API.</li><li>For <a class="ref" href="/skills/ticket-to-spec/"><code>ticket-to-spec</code></a>: your tracker (Jira, Linear, ClickUp or similar). Without one, paste the ticket in and copy the spec out.</li><li>For <a class="ref" href="/skills/site-08-images/"><code>site-08-images</code></a>: whichever image source you choose when it asks.</li></ul>
<h2 id="run">4. Run one</h2><p>Ask for the job in plain words, or name the skill:</p>{copybox("Run build-site-mockups on this Figma file with this copy doc")}{copybox("Run ticket-to-spec on PROJ-142")}
<h2 id="customize">5. Make it yours</h2><p>Every skill keeps your team's conventions in one block called <b>House rules</b>. Common edits:</p><ul><li>Your contact pattern (slide-out panel, modal or page) and a link to its template.</li><li>Your required pages (legal, blog, 404).</li><li>Your canvas conventions (section colors, page naming).</li><li>Your image sources and price cap in <a href="/raw/site-08-images/sources.md"><code>sources.md</code></a>.</li><li>Your handoff checklist in <a href="/raw/site-10-handoff-check/checklist.md"><code>checklist.md</code></a>.</li></ul>
<h2 id="license">License</h2><p>MIT. Built and maintained by <a href="{PORTFOLIO}">Pat Berganio</a>. The site pipeline grew out of a workflow another agency shared publicly, then was rebuilt, extended and tested on real client projects.</p>
</div></article>"""
    toc = [("get", "1. Get the kit"), ("copy", "2. Copy the skills in"), ("connect", "3. Connect what the skills use"), ("run", "4. Run one"), ("customize", "5. Make it yours"), ("license", "License")]
    return page("Install", "Install the Handoff Kit skills in Claude Code or any agent that reads SKILL.md files.", "install", main, toc)


CSS = r"""
:root{--bg:#ecebe7;--card:#fbfaf8;--fg:#1a1918;--mute:#6b6862;--line:#dcd9d2;--soft:#e4e2dc;
--site:#cdefe0;--site-i:#0f4d33;--spec:#e6dcff;--spec-i:#2f1a7a;--check:#ffe2b8;--check-i:#663d00;
--ff:Geist,system-ui,sans-serif;--fd:'Bricolage Grotesque',Geist,sans-serif;--fm:'Geist Mono',ui-monospace,monospace}
*{box-sizing:border-box}html{scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.65 var(--ff);-webkit-font-smoothing:antialiased}
a{color:inherit}img{max-width:100%;display:block}
code{font-family:var(--fm);font-size:.86em;background:var(--soft);padding:.1em .38em;border-radius:6px}
.top{position:sticky;top:0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px clamp(16px,3vw,32px);background:rgb(236 235 231 / .88);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;font:600 17px var(--fd)}
.brand em{font:500 12px var(--fm);font-style:normal;color:var(--mute);background:var(--card);border:1px solid var(--line);padding:2px 7px;border-radius:999px}
.top-nav{display:flex;align-items:center;gap:22px;font-size:14.5px;font-weight:500}
.top-nav a{text-decoration:none;color:var(--mute)}.top-nav a:hover{color:var(--fg)}
.top-nav .by{color:var(--fg);background:var(--card);border:1px solid var(--line);padding:7px 14px;border-radius:999px}
.mnav{display:none}
.shell{display:grid;grid-template-columns:250px minmax(0,1fr) 200px;gap:clamp(24px,4vw,56px);max-width:1360px;margin:0 auto;padding:0 clamp(16px,3vw,32px)}
.side{position:sticky;top:69px;align-self:start;max-height:calc(100vh - 69px);overflow:auto;padding:28px 0 40px;font-size:14.5px}
.side-top{display:block;padding:7px 10px;border-radius:9px;text-decoration:none;font-weight:600}
.side-h{display:flex;align-items:center;gap:8px;margin:22px 10px 6px;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
.side ul{list-style:none;margin:0;padding:0}
.side li a{display:flex;gap:10px;align-items:baseline;padding:6px 10px;border-radius:9px;text-decoration:none;color:#3b3935}
.side a:hover{background:var(--soft)}.side a.on{background:var(--card);color:var(--fg);font-weight:600;box-shadow:0 0 0 1px var(--line)}
.side .st{font:500 11.5px var(--fm);color:var(--mute);min-width:22px}
.dot{width:9px;height:9px;border-radius:3px;display:inline-block;flex:none}
.dot.g-found{background:#1a1918}.dot.g-dir{background:#d0457f}.dot.g-site{background:#2c9c6a}.dot.g-spec{background:#6b4fd8}.dot.g-check{background:#d08a1b}
main{min-width:0;padding:40px 0 80px}
.rail{position:sticky;top:69px;align-self:start;padding:44px 0;font-size:13.5px;display:grid;gap:8px}
.rail-h{margin:0 0 4px;font-size:12px;font-weight:600;letter-spacing:.04em;text-transform:uppercase;color:var(--mute)}
.rail a{text-decoration:none;color:var(--mute);line-height:1.4}.rail a:hover{color:var(--fg)}
.crumb{display:flex;align-items:center;gap:8px;margin:0 0 14px;font:500 13px var(--fm);color:var(--mute)}
h1{font:600 clamp(36px,5vw,56px)/1.04 var(--fd);letter-spacing:-.025em;margin:0 0 18px}
h2{font:600 26px/1.2 var(--fd);letter-spacing:-.015em;margin:48px 0 14px}
h3{font:600 18px/1.3 var(--ff);margin:28px 0 8px}
.lede{font-size:19px;line-height:1.6;color:#3b3935;max-width:62ch;margin:0 0 28px}
.doc{max-width:760px}
.glance{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin:0 0 18px}
.glance div{background:var(--card);padding:16px 18px}
.glance dt{font:600 12px var(--ff);letter-spacing:.04em;text-transform:uppercase;color:var(--mute);margin-bottom:6px}
.glance dd{margin:0;font-size:14.5px;line-height:1.5}
.glance.g-found div:first-child{box-shadow:inset 3px 0 0 #1a1918}.glance.g-dir div:first-child{box-shadow:inset 3px 0 0 #d0457f}.glance.g-site div:first-child{box-shadow:inset 3px 0 0 #2c9c6a}.glance.g-spec div:first-child{box-shadow:inset 3px 0 0 #6b4fd8}.glance.g-check div:first-child{box-shadow:inset 3px 0 0 #d08a1b}
.use{display:grid;grid-template-columns:minmax(0,1fr);gap:10px;margin:0 0 8px}.use>*{min-width:0}
.cmd{display:flex;align-items:center;gap:10px;background:#1a1918;color:#f1efe9;border-radius:12px;padding:10px 10px 10px 16px}
.cmd code{background:none;color:inherit;padding:0;font-size:13.5px;flex:1;min-width:0;overflow-x:auto;white-space:nowrap}
.cmd button{font:600 12.5px var(--ff);border:0;border-radius:8px;padding:7px 12px;background:#34322e;color:#f1efe9;cursor:pointer;min-height:34px}
.cmd button:hover{background:#4a4742}.cmd+.cmd{margin-top:8px}
.files{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:13px}
.files span{color:var(--mute);font-weight:500}
.files a{font-family:var(--fm);font-size:12.5px;text-decoration:none;background:var(--card);border:1px solid var(--line);padding:3px 9px;border-radius:999px}
.files a:hover{border-color:var(--fg)}
.body{font-size:16px}
.body p,.body li{max-width:68ch}
.body ul,.body ol{padding-left:1.25em}.body li{margin:5px 0}.body li::marker{color:var(--mute)}
.body strong{font-weight:600}
.body pre{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px;overflow:auto;font-size:13px;line-height:1.6}
.body pre code{background:none;padding:0;font-size:inherit}
.body table{width:100%;border-collapse:collapse;font-size:14.5px;margin:18px 0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.body th,.body td{text-align:left;padding:10px 14px;border-bottom:1px solid var(--line);vertical-align:top}
.body th{font-size:12.5px;font-weight:600;color:var(--mute);background:var(--soft)}
.body tr:last-child td{border-bottom:0}
a.ref{text-decoration:none}a.ref code{box-shadow:inset 0 -1.5px 0 #9a968c}a.ref:hover code{background:#dcd9d2}
.demo{display:flex;flex-direction:column;gap:2px;margin:48px 0 0;padding:18px 20px;border-radius:16px;background:var(--card);border:1px solid var(--line);text-decoration:none;font-weight:600}
.demo span{font:500 12px var(--fm);color:var(--mute)}.demo:hover{border-color:var(--fg)}
.pn{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:16px 0 0}
.pn a{display:flex;flex-direction:column;gap:2px;padding:14px 18px;border:1px solid var(--line);border-radius:14px;text-decoration:none;font-weight:600}
.pn a span{font:500 12px var(--fm);color:var(--mute)}.pn .next{text-align:right}.pn a:hover{border-color:var(--fg);background:var(--card)}
.meta{margin-top:28px;font-size:13px;color:var(--mute)}
.btn{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:12px;border:1px solid var(--line);background:var(--card);text-decoration:none;font-weight:600;font-size:15px}
.btn.dark{background:var(--fg);color:var(--card);border-color:var(--fg)}.btn:hover{border-color:var(--fg)}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 16px}
.hero{padding:24px 0 8px;max-width:820px}.hero h1{font-size:clamp(40px,6vw,68px)}
.proof{display:grid;grid-template-columns:1.6fr 1fr;gap:16px;margin:36px 0 12px}
.proof figure{margin:0;background:var(--card);border:1px solid var(--line);border-radius:20px;overflow:hidden;display:flex;flex-direction:column}
.proof figure>img{width:100%;height:380px;object-fit:cover;object-position:top}
.proof .ph{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:20px 20px 0;background:#e4efe8}
.proof .ph img{height:auto;filter:drop-shadow(0 12px 18px rgb(20 30 25 / .16))}
.proof .ph figcaption{grid-column:1/-1;margin:0 -20px}
.proof figcaption{padding:14px 18px;font-size:14px;color:var(--mute);border-top:1px solid var(--line);background:var(--card);margin-top:auto}
.proof figcaption b{color:var(--fg);margin-right:6px}
.grp{margin:56px 0 0}.grp h2{margin:0 0 18px;font-size:24px;max-width:30ch}
.steps{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}
.step{display:flex;flex-direction:column;gap:4px;padding:16px;border-radius:14px;background:var(--card);border:1px solid var(--line);text-decoration:none;transition:transform .15s,border-color .15s}
.step:hover{border-color:var(--fg);transform:translateY(-2px)}
.step .st{font:500 12px var(--fm);color:var(--mute)}.step b{font:600 16px var(--ff)}
.step .io{font-size:13px;line-height:1.45;color:var(--mute)}
.g-site .step:first-child{background:var(--site);border-color:transparent}.g-site .step:first-child .st,.g-site .step:first-child .io{color:var(--site-i)}
.g-spec .step:first-child{background:var(--spec);border-color:transparent}.g-spec .step:first-child .st,.g-spec .step:first-child .io{color:var(--spec-i)}
.g-check .step:first-child{background:var(--check);border-color:transparent}.g-found .step{background:#1a1918;color:#f1efe9;border-color:#1a1918}.g-found .step .st,.g-found .step .io{color:#bdb9b0}.g-dir .step:first-child{background:#fdcef2;border-color:transparent}.g-dir .step:first-child .st,.g-dir .step:first-child .io{color:#62044c}.g-check .step:first-child .st,.g-check .step:first-child .io{color:var(--check-i)}
.rules{margin:64px 0 0}.rules ol{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:10px}
.rules li{display:flex;gap:14px;padding:18px;border-radius:14px;background:var(--card);border:1px solid var(--line)}
.rules .rn{font:500 13px var(--fm);color:var(--mute);padding-top:2px}.rules b{font-weight:600}.rules p{margin:4px 0 0;font-size:14.5px;color:var(--mute);line-height:1.5}
.rules .more{margin:14px 0 0;color:var(--mute);font-size:14.5px}.why{margin:56px 0 0;max-width:720px}.why p{color:#3b3935}
.foot{display:grid;grid-template-columns:2fr repeat(3,1fr);gap:28px;max-width:1360px;margin:0 auto;padding:40px clamp(16px,3vw,32px) 48px;border-top:1px solid var(--line);font-size:14px;color:var(--mute)}
.foot a{display:block;text-decoration:none;margin:4px 0}.foot a:hover{color:var(--fg)}
.foot-h{margin:0 0 8px;font-weight:600;color:var(--fg)}.foot p{margin:0}.foot-meta{grid-column:1/-1;font:500 12px var(--fm)}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:2px solid var(--fg);outline-offset:2px;border-radius:6px}
@media (max-width:1180px){.shell{grid-template-columns:230px minmax(0,1fr)}.rail{display:none}}
@media (max-width:860px){.shell{grid-template-columns:minmax(0,1fr)}.shell>.side{display:none}.top-nav{display:none}
.mnav{display:block;position:relative}.mnav summary{list-style:none;cursor:pointer;font-weight:600;font-size:14.5px;background:var(--card);border:1px solid var(--line);padding:8px 14px;border-radius:999px;min-height:40px;display:flex;align-items:center}
.mnav summary::-webkit-details-marker{display:none}.mnav .side{position:absolute;right:0;top:48px;width:min(320px,88vw);max-height:75vh;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px;box-shadow:0 20px 40px -12px rgb(0 0 0 / .2)}
.glance{grid-template-columns:1fr}.proof{grid-template-columns:1fr}.proof figure>img{height:260px}.foot{grid-template-columns:1fr 1fr}main{padding-top:28px}}
@media (prefers-reduced-motion:reduce){.step{transition:none}}
"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#1a1918"/><path d="M9 11h14M9 16h9M9 21h11" stroke="#fbfaf8" stroke-width="2.4" stroke-linecap="round"/><circle cx="23" cy="21" r="2.6" fill="#8fd3b4"/></svg>'


def main():
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / "img").mkdir(parents=True)
    (OUT / "style.css").write_text(CSS.strip())
    (OUT / "favicon.svg").write_text(FAVICON)
    (OUT / "index.html").write_text(home())
    (OUT / "install").mkdir(); (OUT / "install/index.html").write_text(install())
    for n in ORDER:
        d = OUT / "skills" / n; d.mkdir(parents=True); (d / "index.html").write_text(skill_page(n))
        src = KIT / "skills" / n
        for p in src.rglob("*"):
            if p.is_file():
                t = OUT / "raw" / n / p.relative_to(src); t.parent.mkdir(parents=True, exist_ok=True); shutil.copy(p, t)
    # site-10 is also listed under Checks on the overview via its own page; images
    for a, b in [("site-after-crop.webp", "site-after.webp"), ("state-default.webp", "state-default.webp"), ("state-error.webp", "state-error.webp")]:
        shutil.copy(IMG / a, OUT / "img" / b)
    with zipfile.ZipFile(OUT / "handoff-kit.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in sorted(KIT.rglob("*")):
            if p.is_file(): z.write(p, "handoff-kit/" + p.relative_to(KIT).as_posix())
    (OUT / "404.html").write_text(page("Not found", "This page does not exist.", "none", '<article class="doc"><p class="crumb">404</p><h1>That page isn\'t here.</h1><p class="lede">Try the overview or pick a skill from the list.</p><div class="cta"><a class="btn dark" href="/">Back to the overview</a></div></article>'))
    (OUT / "vercel.json").write_text('{"cleanUrls":true,"trailingSlash":true}')
    print("pages:", len(list(OUT.rglob("index.html"))))


if __name__ == "__main__":
    main()
