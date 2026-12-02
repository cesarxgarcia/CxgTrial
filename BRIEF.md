# Brief: rebuild one cxg case in the Clarus case design (localhost trial)

César (designer, the site owner) is asleep; decide everything yourself, ask nothing. Work only inside
`~/Claude/CxgCases/<slug>/`. Never touch `~/Claude/Portfolio` (the live site's repo: read only), `ClarusCases/`,
`kit_cxg.py` or `tools/`. No git, no artifacts, no browser pane, no publishing.

## The job, in his words
"a trial site, localhost, that mimics my cxg and all 5 pages, but in the style you just did for clarus. dont reduce
them, but do READ whole page, then interpret, take all screens, and then rebuild the narrative as close or far from
what's on cxg as you think adequate. use the same method, and same styling, just the only difference, is that I wanted
the clarus ones very short and spartan, and on this ones, dont reduce as a rule, reduce only if that's the right thing
to do. present me the optimal narrative for each case."
And his correction: "best narrative. with cuts only if it favors it. and if the closer is stronger with some other
screen, or screens arrangement, then present that. there's no rule to open close in any way, other than whatever
serves the narrative best."
- Tone: the current cxg tone ("I" for his decisions; results belong to the product). Load the `cxd-voice` skill
  (Skill tool) before writing any copy and follow it.
- Facts (the Role / Timeline / Users-style list on the cxg page): the same as on the current cxg page, word for word.
  Cut one only if the narrative needs it. Never add one.
- Keep his numbers exactly as the live page states them. Never invent a fact, a number, a quote or a result.

## The method (from `~/Claude/ClarusCases/README.md`, read it)
1. Read the whole live page (`python3 tools/grab.py text /<slug>/`), and look at EVERY section and every screen
   (`grab.py shots /<slug>/ <scratch dir> section --dsf 1`, then open each PNG with Read). Also read the page source
   `~/Claude/Portfolio/<slug>/index.html` where you need captions, alt text or hidden states.
2. Work out what the product is, what was wrong, what he did and why, what changed. Be critical: say what the screens show.
3. Decide the optimal narrative for a hiring manager reading this case: the order, the opener, the closer, which
   screens carry which point, how screens are grouped. Stay as close or go as far from the cxg page as serves it.
   Cut only what weakens the story. More sections than Clarus (3-5) is fine when the story has them.
4. Write it in the page design: one headline that tells the whole story, a lede, the facts, then sections of a
   statement heading + 1 or 2 short paragraphs (a third only if earned) + a panel of screens with one-line captions.
   No eyebrows, labels or numbers above headings (no "v0.0 DIAGNOSIS"): the heading is the statement. Digits for numbers.

## Read these first (his standing rules, in `~/.claude/projects/-Users-cgair-Claude/memory/`)
name-the-fault-plainly.md, i-for-decisions.md, never-write-what-didnt-happen.md, anchor-every-number.md,
no-anal-anchors.md, help-not-audit.md, read-the-real-thing-in-full.md, best-narrative-no-rules.md, clarus-cases.md.
Confirmo only: confirmo-facts.md, success-rate-keyword.md.

## Reference builds (same design, already approved by him)
- `~/Claude/ClarusCases/kit.py` (the page design and helpers) and `~/Claude/CxgCases/kit_cxg.py` (the cxg wrapper:
  `K.top(h1, lede, facts, stats_row=None)`, `K.write_case(slug, title, body, desc, tint, css_extra, head_extra, tail_extra)`).
- `~/Claude/ClarusCases/confirmo/build.py`, `orbispay/build.py`, `trust-wallet/build.py`: how a case is assembled.
- The first approved page: `~/Claude/StatefarmAir/clarus/index.html`.

## Screens
- Capture with `python3 tools/grab.py shots /<slug>/ <dir> "<selector>" --dsf 3 --clear` (alpha corners), probe
  selectors with `grab.py eval`. Many cxg screens are live HTML, not images: pictures of them are fine.
  Save as webp (PIL, quality ~88) in `<slug>/img/`, with intrinsic w/h passed to `kit.shot`. Look at every crop.
- Crop off anything that is the old page's chrome (annotation lines, labels, page backgrounds); keep the screen.
- Interactive pieces (Confirmo's prototype) stay interactive: lift their code and assets into `<slug>/` (pass
  styles/scripts via css_extra / head_extra / tail_extra) and check they work.
- `tint`: the product's main UI colour (as in the Clarus builds).

## Build and check
- `~/Claude/CxgCases/<slug>/build.py` writes `<slug>/index.html` via `K.write_case`. Run with `python3 <slug>/build.py`.
- Check your page: `python3 tools/grab.py shots /<slug>/ <dir> section --root ~/Claude/CxgCases --dsf 1` at
  `--width 1440` and `--width 390`, and once with `--dark`. Look at every capture. Fix anything broken, cramped,
  misaligned or unreadable before you report. No broken images, no horizontal scroll on phone width.
- Use your scratchpad or `<slug>/_work/` for intermediate files.

## Report back (this is all I see)
1. The narrative in one paragraph: the story as you now tell it.
2. Section list in order: heading, which screens, and for each: kept / moved / merged / cut vs the cxg page, and why.
3. What you cut entirely, and why it was the right call.
4. Anything you could not lift or verify, and any number or fact you were unsure about (quote the source line).
