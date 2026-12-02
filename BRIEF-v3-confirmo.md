# Brief: Confirmo v3 (cxg)

You rebuild `~/Claude/CxgCases/confirmo/` from v2 (git tag `v2`; `confirmo/build.py` is v2 now). Touch only that folder.
Read first: `~/Claude/CxgCases/BRIEF-v2.md` (all of its rules still hold, except where this brief changes them),
`~/.claude/projects/-Users-cgair-Claude/memory/case-page-impress-rules.md` (his rules of today: READ IT), and
`confirmo/_work/screens.md` (the v2 ledger of every screen). Load the `cxd-voice` skill before writing copy.
Ask nothing; decide, and execute clinically. No git, no publishing.

## The goal
"this is meant to IMPRESS." A hiring manager reading ONLY the section titles and looking at the screens (and captions)
must get the whole story. Text blocks are for those who want more. Every title ties to its own screens. Every screen
gives the viewer something at a glance: what changed, what broke, what got better.

## Where v2 lost points (45 critics; fix every one)
1. Hero says 4x, the body says "tripled" (29 flags). Fix: the lede and the results title say both, each with its base:
   4x in key markets (11% to 43%), 3x overall (9% to 27%).
2. The biggest jump, 15% to 27%, was credited to "a visual finish" with no reason (26 flags). This is the strongest
   idea on the page, not a weakness: SETTLED in TheRecord, "v3 to v4 jump is almost all due to craft", the UX stayed
   the same, "craft adds trust, and on payments trust is king. simply working isn't enough. it has to convey solidity
   and a professional backing behind it". Make it its own section with a side-by-side proof (below).
3. After the results chart, wallet first and Subscriptions read as an encore with no outcome; the page then ended on a
   prototype and a slogan. Fix: one Subscriptions section, framed as what the checkout's result led to, then a recap.
4. The colour/timers section read as housekeeping; the design system board was too dense to read; "users still got
   stuck… helplessness" was the one vague claim. Fix below.
5. Do NOT add a research section (SETTLED: there was no user research; audit, workshops and Support's hot tickets stood in).

## His notes on v2 (verbatim intent)
- Cut "Every outcome became an entry in one log": no big idea, no load of work, no outcome.
- The yellow section: "good title, good hook, and then? the screens simply dont give instant visual cadence."
- The old-flow "3 screen loop" diagram (`trigger.webp`, from the 07-29 page) "looks like a fucking screenshot. shitty
  shadows and all", and the section title doesn't tie in with it. Never use captures of old page compositions.
- "why is that second screen a midget? bc it's actually desktop… it should have same height, but wider."
- Replace the closing slogan with a recap.

## Source screens only
Capture screens from the live cxd page's HTML screens: `.ph[data-id="…"]` in `~/Claude/Portfolio/confirmo/index.html`
(they are pixel-perfect rebuilds of his Figma), served by `python3 tools/grab.py shots /confirmo/ <dir> '<selector>' --dsf 3 --clear`
(alpha corners, no page background, no shadow baked in). Journa-only screens: same, with `--root` on the catalog
version. Never crop a screen out of a page screenshot. The page itself adds its one light shadow (kit `.cs-shot`).
Every row: all screens at ONE height. A desktop screen keeps that height and is wider. Look at every crop at full size.

## The page, in order (titles are drafts: keep the idea, perfect the words; screens are decided)
**Hero.** Title fixed: `4x payment success.<br>$135M recovered.` Lede: keep v2's, but its numbers sentence becomes:
payment success rose 4x in key markets, from 11% to 43%, and 3x overall, from 9% to 27%: successful payments grew from
$68M to $203M a year. Tags unchanged. Panel: the 4 shipped screens (v4 token, network, payment, paid), as v2.

**1. "9 in 10 payments were unsuccessful, 8 of which on one screen."** (his locked line) Panel: the 3 v0 screens,
clean (cxd `inherited-03`, `-05`, `-09`). The title must land on the images: the payment screen is the "one screen".
Captions carry the mechanism: Token, one tap moves on. Network, one tap locks the rate and creates the invoice.
Payment, no way back: 8 in 10 were lost here (wallet and address on one screen: some paid twice, some not at all).
Copy: first designer, reporting to the CPO; week 1 audit of 20+ screens and analytics; week 2 tickets with Sales,
Engineering, Product and Support; almost 80 problems; the most requested fix, a back button, could not be built.

**2. The yellow wireframe.** Title idea: "I pitched 59 fixes. The backend refused the one users wanted most."
The screens must show at a glance the range of the pitch AND what was refused vs approved. Use distinct screens, not 4
look-alike detail screens: yellow token (`yellow-02`), payment method with wallet and address in tabs (`yellow-09`),
payment details with the back arrow (`yellow-13`), paid (`yellow-14`). Captions say Approved / Refused plainly
(tabs and the Paid screen approved, the back arrow refused, because by then the invoice existed). Check each claim
against the cxd page and TheRecord; if `yellow-09`'s tabs weren't an approved change, caption what is true.
Copy: yellow on purpose so it could never ship; each change tied to an issue from the audit; the backend ones refused;
so every fix had to live in the front end.

**3. Breadcrumbs.** v2's title and copy work (11% to 16% in key markets; crumbs failed; rage clicks on crumb 2;
the clue). Panel: v2's 4 breadcrumb screens. Make the crumbs readable at a glance: if they are too small at page size,
show 3 screens, larger. Captions point at the crumbs.

**4. "I couldn't give users a back button, so I gave them a forward button."** v2's section (hold-token, hold-network,
hold-next; the held tap; built by the 3 front-end engineers; one more tap, traps fewer; the CEO wanted the brand back,
the compromise, all markets 9% to 15%, key markets 24%). The CEO compromise sets up section 5: keep it as the bridge.

**5. NEW: the craft test.** Title idea: "Same flow, a finished look. Success rose from 15% to 27%." Panel: a 3 × 2 grid,
top row v3 (cxd `first-shipped-*`: token, network, payment), bottom row v4 (`last-shipped-*`: the same 3 steps), same
height, same order, so the eye compares each pair. Captions: "v3" / "v4" plus what changed in that pair. Copy: the
UX stayed the same; only the craft changed; within days 27% all markets, 43% key markets; on payments trust is the
product (his words, made public-ready: never "scammy"). Find the matching data-ids yourself; verify each pair is the
same step.

**6. "One button took on three jobs."** dock asleep / waking / live, the monospace line. The design system board: only
if it reads at page size (a full-width panel of its own, or a readable crop of the button's 8 states); else cut it and
say it in one line.

**7. Colour.** "I held colour back, except for the timers." Timers, desktop (same height as the phones, wider), and the
2 branded screens: white-label in his 11-23 wording. One row, one height.

**8. Results.** Title idea: "4x in key markets, 3x overall, on the same $750M a year." The chart (as v2). Copy: within
days of the final release; past the 24% crypto average; $135M a year more on the same volume; support tickets about
getting stuck fell as success rose (SETTLED: "in reverse proportion"). Cut the vague "helplessness" sentence.

**9. Subscriptions.** Title idea: "The checkout's best idea became a new product: Subscriptions." Wallet first (the
one-click idea that stayed a concept in the checkout) is the seed; say it in copy, no wallet-first screens (the
prototype opens on wallet select). Panel A: the 3 Claude Code wireframes + the hi-fi Refresh balances screen
(wireframe to hi-fi, the AI evidence). Panel B: the live prototype, working. Copy: first new product in almost a
decade, with Circle and Solana, designed in under a month; Claude Code from PRD to wireframes, then to hi-fi in days;
testers went off script, Refresh balances came from that, before launch. Drop the 4-vs-2 step lists.

**10. Recap (replaces the slogan).** A statement heading, then a compact recap of the case: the numbers row (4x key
markets, 11% to 43% · 3x overall, 9% to 27%, past the 24% average · $135M a year recovered on the same $750M ·
0 backend changes), and 1 or 2 lines: first designer; the front-end layer; the first design system; Subscriptions
launched. Use `K.stats` for the numbers row (it is allowed here: this is the recap, not the hero). Then the footer.

## Check, then report
Captures at 1440, 390 and `--dark`: look at every one. All rows equal height, the desktop screen wider, nothing blurry
(dsf 3 sources), no old page chrome, no shadows baked into images, no broken image, no sideways scroll at 390. The
prototype must render at 390 (v2 showed it blank there: fix it if it is the page's CSS; report if it is the prototype).
Report under 300 words: the titles in order (that list alone should tell the story), what changed from v2 and why,
anything unsure. Update `_work/screens.md` with the v3 verdicts.
