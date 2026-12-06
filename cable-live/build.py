#!/usr/bin/env python3
"""Cable, the LIVE page (~/Claude/Portfolio/cable/index.html) redone in the Confirmo v14 design (BRIEF-live-redo.md,
his call 2026-12-06). Same story, title, lede, section titles, order, numbers and screens. Each section: statement
title + ONE text block + its panel; quotes, annotations and sub-heads folded into the block or a caption (his lines
cut, never reworded). Images are the live page's own files (img/v3), copied as they are.
Run: python3 cable-live/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
D = os.path.dirname(os.path.abspath(__file__))
from PIL import Image   # noqa: E402

def s(name, alt, ring=None):
    """a live-page image at its intrinsic size; ring = the live page's annotation ring (left, top, width, height in %)"""
    w, h = Image.open(f'{D}/img/{name}.webp').size
    img = kit.shot(f'img/{name}.webp', alt, w=w, h=h)
    if ring:
        l, t, rw, rh = ring
        img = f'<div class="cb-rw">{img}<span class="cb-ring" style="left:{l}%;top:{t}%;width:{rw}%;height:{rh}%"></span></div>'
    return img

def row(items, cls):
    return kit.fig([(i, c) for i, c in items], cls).replace('<figcaption>', '<figcaption class="cs-wide">')

TOPRING = (0, 0, 100, 21.639)   # the live page's ring over the stacked headers

# ---------------------------------------------------------------- hero
body = K.top(
    'It worked.<br><em>Nobody used it.</em>',
    'One screen, one feature, one pilot, no sales. Once I moved the product from reproducing steps to producing '
    'outcomes, the single feature grew into a fincrime suite that sold.',
    [('Role', 'Founding designer'), ('Users', 'Compliance officers (MLROs)'), ('Market', 'Financial crime, B2B SaaS'),
     ('Time well spent', '2.3 years'), ('Platform', 'Desktop web')],
    stats_row=[('Free &rarr; Paid', 'From pilot to paying clients'), ('10x', 'The feature set'), ('90%+', 'User engagement')])
body += kit.panel(s('hero', 'Paper Trail 3.0, the redesigned Cable product, in a browser window on the brand blue'), cls='cb-hero') + '\n'

# ---------------------------------------------------------------- 1. v0.0, the diagnosis
body += kit.section(
    kit.block('The product was the manual process, reproduced in software.',
              'The team had built each step faithfully and neglected the outcomes behind them. That asked people to change '
              'how they work for a marginal gain, a tough trade. The product had to create value, not mirror it.',
              'The most important work was happening inside an attachment. The product was just how the file got delivered. '
              'There was no blueprint to follow. I designed the first iterations on instinct, our pilot users and first '
              'principles.'),
    kit.panel(row([
        (s('v0', 'Cable v0.0: the single Paper Trail screen, with the trail list, an open trail and its comments',
           ring=(34.514, 52.731, 23.889, 6.303)),
         '<b>v0.0.</b> The account IDs under review arrived as a CSV uploaded into the chat.'),
        (s('blueprint', 'Dissecting v0.0: the v0 screen drawn as a blueprint, annotated with overly generous white space, '
           'two menu bars, content living inside the rows, and flows triggered too far apart'),
         '<b>Dissecting v0.0.</b> Generous white space, two menu bars, content inside the rows, flows too far apart.')],
        'cs-1')))

# ---------------------------------------------------------------- 2. v1.0, hierarchy
body += kit.section(
    kit.block('I gave the one feature room, and the work a place to happen.',
              'I broke up the single screen first. It blocked the two things the product needed: to grow, and to be worth '
              'using. I gave Paper Trails, the whole reason the product existed, a high level view of all trails. Each '
              'trail is a card associated with its state, a pattern users already knew.',
              'Then I gave each trail a view of its own. I moved the account IDs out of the attachment and into a component '
              'of their own, one click to copy each. Over 90% of users engaged with it. Same feature set. Different value '
              'proposition.'),
    kit.panel(row([
        (s('v1-dashboard', 'Cable v1.0: the Paper Trails dashboard, trails grouped into Needs Reviewing, In Progress and Closed cards'),
         '<b>v1.0 · Dashboard.</b> Every trail, grouped into Needs Reviewing, In Progress and Closed.'),
        (s('v1-paper-trail', 'Cable v1.0: a single Paper Trail, its account IDs listed one per row with a copy button, beside the trail timeline',
           ring=(30.665, 37.5, 14.757, 52.94)),
         '<b>v1.0 · Paper Trail.</b> The account IDs, one per row, each with a copy button.')],
        'cs-1')))

# ---------------------------------------------------------------- 3. v2.0, growth
body += kit.section(
    kit.block('Designed for outcomes, not steps. The product blossomed.',
              'I stopped asking users how they did the work. I asked what outcome they needed, how they were getting there, '
              'and whether a better route existed. I kept the workshops frequent. Soon small tweaks to existing elements '
              'became full features, and the roadmap took shape as we went.',
              'The sponsor banks wanted Cable inside Cable: the same product pointed at the fintechs they oversee, so they '
              'could read those controls the way they read their own. Oversight (then Programs) put immediate strain on '
              'the UI.'),
    kit.panel(row([
        (s('risk-assessment', 'Risk Assessment: each typology risk scored for inherent and residual risk as it is filled in'),
         '<b>Risk Assessment.</b> Scored as you fill it in, locked once approved.'),
        (s('reports', 'Reports: a PEP QA sample, reviewed account by account, with the QA score beside it'),
         '<b>Reports.</b> Sample, questions and score, ready for a regulator.'),
        (s('assurance', 'Assurance: every check against the bank’s controls, passed, failed or without data'),
         '<b>Assurance.</b> Every account and transaction tested, continuously.'),
        (s('actions', 'Actions hub: every finding with an owner, a due date and a state'),
         '<b>Actions.</b> Every finding carries an owner and a date.')], 'cs-2')),
    kit.panel(row([
        (s('program-dashboard', 'Program Dashboard: charts summarising a fintech program under the bank’s oversight'),
         '<b>Oversight.</b> A flagship on par with Paper Trails.'),
        (s('programs-overview', 'Programs Overview: the fintech programs a bank oversees, with the dashboard sheet sliding over the list'),
         '<b>Programs Overview.</b> The fintech programs a bank oversees.')], 'cs-2')))

# ---------------------------------------------------------------- 4. v3.0, the system
body += kit.section(
    kit.block('A bag of features, rebuilt as one system.',
              'A full rebuild was a hard sell. Oversight pushed it through: it was our most popular feature, and the banks’ '
              'interest in it was rising. Oversight had stacked four headers on one screen. I folded them into a single bar that '
              'still told you which bank, which fintech and which feature you were in.',
              'I designed all of it at once, because by then I knew what the product had to be. I found the patterns doing '
              'the same job in different ways, kept the strongest of each, and extended it to cover every case. We rebuilt '
              'the information architecture and the code beneath it.'),
    kit.panel(row([
        (s('oversight-v2', 'Cable v2 Oversight: a fintech’s Paper Trails board under the top bar, cards grouped into New, In Progress and Closed',
           ring=TOPRING),
         '<b>v2.0 · Top navigation.</b> Four headers stacked on one screen.'),
        (s('oversight-v3', 'Cable v3 Oversight: the same board with the blue side navigation and a single floating tab bar',
           ring=TOPRING),
         '<b>v3.0 · Top navigation.</b> A single bar: which bank, which fintech, which feature.')], 'cs-1')))

# ---------------------------------------------------------------- 5. the outcome
body += kit.section(
    kit.block('Working isn’t enough. It has to be worth switching to.',
              'The suite was finished, solid and reliable, with the right amount of polish to be worth the price. Tide, our '
              'pilot partner, converted first. Quaint Oak Bank, Griffin and Ramp followed, and in the years after, more '
              'than 50 banks and fintechs.',
              '“Compliance officers are conservative people,” said Natasha Vernier, co-founder and CEO of Cable, on The SPL '
              'podcast in 2023. Banks buy slowly, on trust, and on a return that outweighs the disruption of changing how '
              'people work. 3.0 cleared that bar. Cable was acquired in 2026.'),
    kit.panel(row([
        (s('paper-trail-3', 'Cable Paper Trail 3.0: a PEP QA trail under review, the maker’s accounts listed with their review states, one opened on its QA questions'),
         '<b>Paper Trail 3.0.</b> A PEP QA trail under review, one account opened on its QA questions.')], 'cs-1')),
    kit.panel(row([
        (s('risks-controls', 'Risks & Controls: each risk scored as it is filled in, with the controls that mitigate it'),
         '<b>Risks &amp; Controls.</b> Each risk scored as it is filled in, with its controls.'),
        (s('griffin-risk-assessment', 'Risk Assessment for a fintech (Griffin): its own assessment beside the programs it oversees, each scored for inherent and residual risk'),
         '<b>Griffin.</b> Its own risk assessment beside the programs it oversees.')], 'cs-2')))

# ---------------------------------------------------------------- the close: the live page's closing line, type-led
body += kit.section('<div class="cs-text cb-close"><h2>Design unlocked the value.<br>Value made it sell.</h2></div>', cls='cs-last')

CSS = """
html:root{--glow:rgba(36,89,209,.05)}
@media (prefers-color-scheme:dark){html:root:not([data-theme="light"]){--glow:rgba(111,154,232,.07)}}
html:root[data-theme="dark"]{--glow:rgba(111,154,232,.07)}
html{overflow-x:clip}
.cs{position:relative}
.cs::before{content:"";position:absolute;left:-180px;right:-180px;top:-30px;height:780px;z-index:-1;pointer-events:none;
  background:radial-gradient(720px 460px at 50% 110px,var(--glow),transparent 72%)}
/* the title's second line in the live page's blue */
.cs h1 em{font-style:normal;background:linear-gradient(115deg,#6F9AE8 10%,#2459D1 78%);-webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:#2459D1}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cs h1 em{background-image:linear-gradient(115deg,#cfe0ff 10%,#6F9AE8 78%)}}
:root[data-theme="dark"] .cs h1 em{background-image:linear-gradient(115deg,#cfe0ff 10%,#6F9AE8 78%)}
.cs-top .cs-lede{max-width:none}
@media (min-width:901px){.cs .cs-facts{grid-template-columns:repeat(var(--nf),auto);justify-content:space-between}}
@media (max-width:600px){.cs .cs-facts{grid-template-columns:1fr}.cs .cs-facts div{padding-bottom:0}.cs .cx-stats{grid-template-columns:1fr}}
.cx-stats b{white-space:nowrap}
/* the hero picture carries its own blue ground: no panel around it */
.cs-panel.cb-hero{padding:0;background:none}
.cb-hero .cs-shot{filter:none;border-radius:clamp(6px,1vw,14px)}
/* desktop screens: a little less panel padding so they read at 1440 */
.cs section>.cs-panel{padding:clamp(16px,4.4vw,64px)}
.cs section>.cs-panel+.cs-panel{margin-top:clamp(12px,1.6vw,20px)}
.cs-row.cs-1{gap:clamp(32px,4.4vw,64px)}
.cs-row figcaption{font-size:13px}
.cs-row.cs-1 figcaption.cs-wide{max-width:none}
.cs-shot{border-radius:clamp(3px,.6vw,8px)}
@media (max-width:700px){.cs-row.cs-2{grid-template-columns:1fr}.cs-row figcaption{font-size:12px;margin-top:10px}}
/* the live page's annotation rings */
.cb-rw{position:relative}
.cb-ring{position:absolute;box-sizing:border-box;border:2px solid #2459D1;border-radius:6px;box-shadow:0 0 0 4px rgba(36,89,209,.16);pointer-events:none}
@media (max-width:700px){.cb-ring{border-width:1.5px;border-radius:4px;box-shadow:0 0 0 2px rgba(36,89,209,.16)}}
/* the close: one statement, across the page */
.cs-text.cb-close{grid-template-columns:1fr}
.cs-text.cb-close h2{max-width:none;font-size:clamp(32px,4.6vw,64px)}
"""
K.write_case('cable-live', 'Cable · Cesar Garcia', body, tint='#2459D1',
             desc='Cable: one screen, one feature, one pilot, no sales. Moving the product from reproducing steps to producing outcomes grew it into a fincrime suite that sold.',
             css_extra=CSS)
