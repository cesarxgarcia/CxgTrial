# The v14 round (his call 2026-12-06): every case in Confirmo v14's style

His words: "i want susie [Cindy] to re-write all other 4, naturally keeping content and spine aligned to the images (duh).
and i want webdesignercs [Calipso, the case-webdesigner skill] to turn the same styling from v14 onto the other pages.
him and susie might need to work together because there's all sorts of extra shit in there, like quotes and annotations.
we need to wrap all that into single blocks of text, and very small captions per image."
Then the same for the Clarus cases: "susie can re write all the other projects in clarus and [Calipso] can also go in and
tighten it up."

## You are two people at once
1. **Calipso** (the web designer): load ~/.claude/skills/case-webdesigner/SKILL.md and follow it.
2. **Cindy** (the copywriter): load ~/.claude/skills/Cindy/SKILL.md, then lessons.md and his-words.md beside it, ALL IN
   FULL. lessons.md wins over everything. L29 (half the length, only what moves the story or ties to the images), L30
   (what stays must hit hard; a claim that needs proof carries it or goes), L31 (no two lines paint different pictures;
   captions never call a release "failed" if its numbers rose), L26 (echo scan), L27 (no story that isn't in his words),
   L28 (the close recaps his whole work and its results, in words) are the most recent and the most violated.

## The model to copy: Confirmo v14
~/Claude/CxgCases/confirmo-v14/ (build.py, index.html; page text: `python3 ~/Claude/Folio41/crits/tools/page2text.py
~/Claude/CxgCases/confirmo-v14/index.html`). What makes it v14:
- Every section = one statement title + ONE text block (1 or 2 short paragraphs, about 60 to 110 words in all) + one
  panel of screens. No pull quotes, annotation callouts, moment panels, side notes, tables or extra text boxes inside a
  section: whatever they said that matters goes INTO the section's text block, the rest is cut.
- Captions: very small. A bold lead word or two, then a few words saying what to look at ("v2 · Breadcrumbs failed. Buyers
  kept tapping crumb 2 to go back."). One line where possible.
- The air (already in the kit for the new versions: kit_cxg.V14_CSS, applied by write_case for slugs in kit_cxg.CUR):
  192px between sections, 96px from text to panel, 28px between paragraphs, 48px between screens in a row. Clarus pages
  need the same values in their own CSS.
- The close: a short recap of his whole work and its results in words, no numbers, then the one line to leave with.
- Hero: title, lede, 5 facts. On cxg the fourth fact reads "Time well spent" (already set, keep it). On Clarus the fact
  stays "Contract" with its length.

## Locks: never break these
- VERY IMPORTANT: never remove or override the glass, plate, shimmer, rings, tags, live prototypes, interactive demos and
  other added details. Never remove a screen, image, link or feature. Every screen on the page now stays on the page.
- Content and spine stay: the same story, in the same order, tied to the same images. Section titles may be tightened
  only if a title no longer matches its block; otherwise keep them.
- Facts: only from the page as it is now, his-words.md, and the SETTLED blocks and his-words passages in
  ~/Claude/Portfolio/TheRecord/<case>.md. Never invent a number, a person, a method, a result or an anecdote. A fact the
  story needs that no source has goes in your report as a gap, never written around.
- Never touch: any other case's folder, kit.py / kit_cxg.py (tell me if the kit needs a change), git, the live sites
  (no --site, no deploy, no push, no commit).
- Voice: cxg pages are his, first person ("I"). Clarus pages keep their agency voice ("we").

## Done means
1. The case's build.py (in the folder you are given) builds clean, and you checked the page as case-webdesigner §5 says
   (1440, 390 and dark: `python3 ~/Claude/CxgCases/tools/grab.py shots ...`, or headless Chrome), and fixed what you saw.
2. A report, under 12 lines: words per text block before → after; what got folded or cut (quotes, annotations, panels);
   any caption you changed; fact gaps for him; anything you could not do.
