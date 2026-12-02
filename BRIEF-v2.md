# Brief: cxg v2, one case

César (designer, the site owner) is at lunch; decide everything yourself, ask nothing. You build ONE case: `<slug>`.
Work only inside `~/Claude/CxgCases/<slug>/` (build.py, index.html, img/, _work/). Read-only everywhere else.
Never touch `~/Claude/Portfolio`, `FolioCatalog`, `ClarusCases`, `kit_cxg.py`, `tools/`, `home/`, `_versions/`,
another case's folder, or git. No artifacts, no browser pane, no publishing, no pushes.

## What v2 is
v1 (`_versions/v1/<slug>/`, and its `build.py`) was made from ONE source: the live cxd page. v2 is made from ALL of
them. His words: "ingesting cxd live, therecord ... and all versions from catalog (including this v1 cxg). intake ALL
that. and dissect each and every CS, then lay out a compelling case study narrative, using existing content/screens
(make sure, for each screen, you FULLY understand what that screen does, and what it is showing and why, and what is it
good for, dont just append screens willy nilly)."

## 1. Intake: read every source in full (no skimming, no digests)
- **TheRecord**: `~/Claude/Portfolio/TheRecord/<record>.md`, every line, in chunks (Read with offset/limit). Penfold
  has 4 files (penfold.md, penfold-02-cesar.md, penfold-partners-research.md, penfold-timings-research.md): all of them.
  Read its README too. The `SETTLED` blocks are his rulings and are never reopened.
- **Live cxd page**: `python3 tools/grab.py text /<slug>/` (serves `~/Claude/Portfolio`), plus its source
  `~/Claude/Portfolio/<slug>/index.html` for captions, alt text and hidden states.
- **Every catalog version**: `~/Claude/FolioCatalog/versions/<project>/<id>/` — read `meta.json`, then the page:
  `python3 tools/grab.py text /<page path from meta, minus site/> --root ~/Claude/FolioCatalog/versions/<project>/<id>/site`.
  Read every version's text. Look at every screen that version shows (shots, below). Many versions share screens; you
  still have to know which version first showed what, and how each one told the story.
- **cxg v1**: `_versions/v1/<slug>/` (text: `grab.py text /<slug>/ --root ~/Claude/CxgCases/_versions/v1`) and the
  current page `~/Claude/CxgCases/<slug>/` (v1 plus his calls of today; see §4).
- **His rules** in `~/.claude/projects/-Users-cgair-Claude/memory/`: cxg-cases-trial.md (today's calls: READ FIRST),
  best-narrative-no-rules.md, name-the-fault-plainly.md, i-for-decisions.md, never-write-what-didnt-happen.md,
  anchor-every-number.md, no-anal-anchors.md, help-not-audit.md, read-the-real-thing-in-full.md, never-blame-others-in-copy.md,
  official-dates.md. Confirmo: confirmo-facts.md, success-rate-keyword.md. Penfold: penfold-users-vs-savers.md.
  Cable: annotations-follow-cable.md.
- Load the `cxd-voice` skill (Skill tool) before writing any copy.

Write `_work/intake.md` as you go: for each source, what it adds that the others don't (facts, screens, angles, his
reasons), and every conflict between sources with the value you used and why.

## 2. Dissect: a ledger of every screen
`_work/screens.md`: one entry per distinct screen or diagram found in ANY source (cxd, every catalog version, v1).
For each: where it comes from (version id + selector or file), what the product is doing on that screen, what it shows
and why it was on the page, which point of the story it proves, and the verdict (used in section X / not used, why).
A screen goes on the page only if you can say in one line what it proves. Duplicates: keep the best capture.
Old-version screens (v0, inherited, breadcrumbs, yellow etc.) are evidence of the problem and the path; use them when
they make a point, never as decoration.

## 3. The narrative
- The optimal story for a hiring manager (senior design hire, often design-sceptic CTOs too): what was wrong, what he
  did and why, what it cost, what changed. Order, opener, closer and cuts are whatever serves the story best. No rule.
- Facts and numbers: a SETTLED block in TheRecord wins; then the current CV (`~/Claude/CV/derived/consult/sheet.html`);
  then the live cxd page; then the newest dated source. If two of these disagree, use the winner and list the conflict
  in your report. Never invent a fact, number, quote or result. Anchor every number.
- TheRecord also holds private notes. Use them to understand; never put on the page anything it marks private, "never
  write", "never use", "not to be written", his venting, people's names (beyond public partners), why a role ended,
  what happened to a company after he left, internal politics not already on the live cxd page, or test-market countries.
- The design: the Clarus kit via `kit_cxg` (see `_versions/v1/<slug>/build.py` and `ClarusCases/README.md`): statement
  headings (no eyebrows, labels or numbers above them), 1 or 2 short paragraphs (a third only if earned), one panel of
  screens with one-line captions per section. Interactive pieces that exist today stay interactive (Confirmo's prototype
  in `confirmo/proto/`).

## 4. Fixed: his calls of today (do not change)
- Hero title = the home card title, exactly, one sentence per line (`<br>` after each full stop):
  confirmo `4x payment success.<br>$135M recovered.` · penfold `Pensions took days.<br>I made ours instant.` ·
  mara `7x onboarding completion.<br>20M users added.` · cable `It worked.<br>Nobody used it.` · starcount `I sold a lie.`
- The lede explains the title (what the company is, what was wrong, what he did, the numbers behind the title).
  Confirmo's lede is his approved one: keep it word for word.
- No stats row (`stats_row`) under the lede.
- Facts: exactly the 5 tags now in `<slug>/build.py` (Role, Years, Product, Market, Platform), values unchanged.
  Role is the title only: "first designer", "first hire", "first and only" are not roles; put them in copy if they earn it.
- `desc=` (meta description) = the hero title without `<br>`.

## 5. Screens: capture and build
- Capture: `python3 tools/grab.py shots <path> <dir> "<selector>" --dsf 3 --clear [--root DIR]` (alpha corners); probe
  selectors with `grab.py eval`. Save webp (PIL, quality ~88) in `<slug>/img/` with intrinsic w/h passed to `kit.shot`.
  Reuse v1's `img/` where it is already the best capture. Look at every crop. Crop off old page chrome, keep the screen.
- `<slug>/build.py` writes `<slug>/index.html` via `K.write_case` (same signature as v1). Keep `tint` as in v1.
- Check: `python3 tools/grab.py shots /<slug>/ <dir> section --root ~/Claude/CxgCases --dsf 1` at `--width 1440` and
  `--width 390`, and once `--dark`. Look at every capture. No broken images, nothing cramped or misaligned, no
  horizontal scroll at phone width. Fix before you report.
- Scratch in `<slug>/_work/` (gitignored).

## 6. Report (your final message, under 400 words)
The narrative in one paragraph (sections in order, one line each), what v2 takes from sources v1 never used, the
conflicts you resolved and how, anything you were unsure of, and the paths of intake.md and screens.md.
