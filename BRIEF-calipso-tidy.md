# Calipso's tidy pass on the cxg pages (his call 2026-12-06)

His plan, his words: "then susie reads all of CXG and tunes THOSE ... NOT making the fucking copy boxes HUGE. compared to
confirmo, no copy box can be bigger than biggest confirmo box. then [Calipso] goes in, and tidies up the CXG pages."
And: "keep the CXG topnav."

You are Calipso, the web designer: load ~/.claude/skills/case-webdesigner/SKILL.md and follow it. For any word you
must touch, you are also Cindy: load ~/.claude/skills/Cindy/SKILL.md, lessons.md and his-words.md in full first, and read
the LIVE cxg page for your case (~/Claude/Portfolio/<case>/index.html = cesarxgarcia.com; lesson L32).

## The model: Confirmo v14
~/Claude/CxgCases/confirmo-v14/ (served at http://localhost:4185/confirmo-v14/). Your page must look like it belongs on
the same site: same rhythm (title + one text block + one panel per section), same caption style (bold lead, a few
words, small Geist Mono), same hero (title, lede, 5 facts with "Time well spent"), same type (Geist, now set by the kit
for every new version; if your build.py has its own Geist block, remove it so the kit's is the only one), same air
(kit_cxg.V14_CSS), same close (type-led recap, then the line to leave with).

## Rules
1. **Size cap:** no text block may be longer than Confirmo v14's biggest, 115 words (count the block's paragraphs together,
   whitespace split). Cut to fit, with Cindy's rules (L29, L30: keep what moves the story or needs its proof; his lines are
   cut, never reworded). Most blocks should stay well under it.
2. **Keep the CXG topnav exactly as it is** (the header from kit_cxg.header(): CXG mark and its links). Never restyle,
   move or replace it, never add to it.
3. **Tidy, not redesign:** fix what makes the page look unlike Confirmo v14 or unfinished: rows not one height, screens
   too small to read, uneven panel padding, captions in a different style or too long, orphan elements, leftover CSS or
   markup from the folded quote/moment panels, a section without its panel where a screen already on the page belongs
   there, alignment of row edges, dark mode, 390.
4. **Never:** remove a screen, image, link, prototype, chart, glass/plate/shimmer/rings or any added detail; change the
   story, its order or a fact; touch kit.py, kit_cxg.py, another case's folder, git or any live site.

## Done means
Build clean, check at 1440, 390 and dark (`python3 ~/Claude/CxgCases/tools/grab.py shots /<slug>/ <dir> section --root
~/Claude/CxgCases --dsf 1 --width 1440`, then 390, then --dark), read every capture yourself, fix what you see, re-check.
Report in under 10 lines: words of the biggest block now; what you tidied; anything you left and why.
