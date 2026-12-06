# Redo the LIVE cxg page in the v14 design (his call 2026-12-06)

His words: "latest confirmo ... takes its design layout and slaps it on all CXG and clarus projects. then susie [Cindy]
reads all of CXG and tunes THOSE, taking into account how to merge quotes, annotations, and other copy outside of a copy
box ... NOT making the fucking copy boxes HUGE. compared to confirmo, no copy box can be bigger than biggest confirmo box.
then [Calipso] goes in, and tidies up the CXG pages." And, after a draft was shipped in its place: "I WANTED THE SAME
FUCKING PAGE THAT WAS LIVE, REDONE." And: "pay attention and do WHAT I FUCKING ASK."

## THE SOURCE IS THE LIVE PAGE, AND ONLY THE LIVE PAGE
- The page to redo: `~/Claude/Portfolio/<case>/index.html` (what is live on cesarxgarcia.com/<case> right now).
  Read it in full first: `python3 ~/Claude/Folio41/crits/tools/page2text.py ~/Claude/Portfolio/<case>/index.html`, and
  look at it rendered (`python3 ~/Claude/CxgCases/tools/grab.py shots /<case>/ <dir> section --root ~/Claude/Portfolio
  --dsf 1 --width 1440`).
- Its story, hero title, lede, section titles, section order, numbers, screens and every feature stay. That page, redone.
- NEVER open, copy or borrow from the CxgCases drafts of this case (`~/Claude/CxgCases/<case>/`, `<case>-v*/`): they are
  a different story and are not his page.

## What changes: the design, and the copy only as far as the design needs
1. **Design = Confirmo v14** (`~/Claude/CxgCases/confirmo-v14/`, live at cesarxgarcia.com/confirmo). Build the new page
   with the kit, as Confirmo v14 does: `kit_cxg` (`K.top`, `kit.section`, `kit.block`, `kit.panel`, `kit.fig`, `kit.shot`,
   `K.write_case('<case>-live', ...)`). Your slug `<case>-live` is already in `kit_cxg.CUR`, so write_case adds the v14 air,
   the Geist type and its fonts, and the CXG header (keep it; the live topnav is put back when it ships). Do not touch kit_cxg.py.
   Every section: statement title + ONE text block + its panel of screens, like Confirmo v14. Hero: title, lede, 5 facts;
   the fourth fact reads "Time well spent" with the contract length in years (Penfold 1 year, Mara 1.3 years,
   Cable 2.3 years, Starcount 3.4 years). The close: as the live page closes, in the v14 type-led recap style.
2. **Copy = Cindy** (load `~/.claude/skills/Cindy/SKILL.md`, then `lessons.md` and `his-words.md`, ALL in full; lessons.md
   wins). REWRITE mode: the live page's content is locked. Quotes, annotations, callouts, side notes and any copy outside a
   text block are folded INTO the section's one text block (what matters goes in; the rest is cut). His lines are cut,
   never reworded. No text block over 115 words (Confirmo's biggest); most well under. Captions: very small, a bold lead
   word or two, then what to look at, one line where possible. Facts only from the live page.
3. **Screens = Calipso** (load `~/.claude/skills/case-webdesigner/SKILL.md`). Every screen, image, chart, prototype,
   interactive demo and added detail on the live page stays on the page. Capture the live page's HTML screens as images
   when the kit needs images (`tools/grab.py shots ... --root ~/Claude/Portfolio`, webp q90 into your folder's `img/`);
   live interactive pieces stay interactive. Rows one height, readable at 1440, nothing broken at 390, dark mode works.

## Where, and never
- Work only in `~/Claude/CxgCases/<case>-live/` (create it; `build.py` there writes `index.html` there via
  `K.write_case('<case>-live', ...)`). Next-case link: Confirmo > Penfold > Mara > Cable > Starcount > Confirmo, made by write_case from kit_cxg.CUR.
- Never touch: kit.py, kit_cxg.py, Portfolio, any other folder, git, any live site.

## Done means
Build clean; check at 1440, 390 and dark, read every capture, fix what you see. Then report in under 12 lines: the
live page's sections → the new page's sections (same order?), words per block, what got folded, any screen you could not
bring over and why.
