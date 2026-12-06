#!/usr/bin/env python3
"""Cable case, cxg v4 (v3 from MakeCS: built from _work/megaview.md via _work/spine.md). Angle: worth switching to.
v2's build is kept in _work/v2build/. Every screen judged in _work/screens.md.
Pictures: _work/crops2.py makes the v2-* files (3x renders of Portfolio/cable/screens, the Rebuild's pickers diagram,
the Figma page's header diagram); the four feature tiles and Paper Trail 3.0 are v1's crops of the live pictures.
Run: python3 cable-v4/build.py (from ~/Claude/CxgCases)"""
import sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit
K.VERSION = 'v4'

def s(name, alt, w, h, maxw=None): return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def pic(name, alt, w, h, small, sw, sh, cls=''):
    """a wide desktop screen that becomes a detail crop on a phone, where the whole screen would be unreadable"""
    return (f'<picture class="{cls}"><source media="(max-width:600px)" srcset="img/{small}.webp" width="{sw}" height="{sh}">'
            + s(name, alt, w, h) + '</picture>')
def panel(*rows): return kit.panel(''.join(rows))

# ---- top: the whole product as I found it
body = K.top(
    'It worked.<br>Nobody used it.',
    'One screen, one feature, one pilot, no sales. Once I moved the product from reproducing steps to producing '
    'outcomes, the single feature grew into a suite of 10, and the pilot became Cable’s first paying client.',
    [('Role', 'Founding Designer'), ('Time well spent', '2.3 years'),
     ('Product', 'Compliance platform'), ('Market', 'B2B, financial crime'), ('Platform', 'Web')])
body += panel(kit.fig([
    (s('v2-v0', 'Cable v0.0: the single Paper Trail screen, trails as rows, one opened in place on its comments and a CSV of company IDs',
       2160, 1428),
     '<b>v0.0.</b> The whole product: one screen, each trail opening in place as a row.')], 'cs-1')) + '\n'

# ---- 1 the fault
body += kit.section(
    kit.block('The product was the manual process, reproduced in software. Nobody changes a habit for that.',
              'Cable automated how banks and fintechs prove their financial crime controls work. Specs came straight from users describing their day, so the team built each step faithfully and neglected the outcomes behind them. That asked people to change how they work for a marginal gain, a tough trade.',
              'The most important work was happening inside an attachment. The account IDs under review arrived as a CSV in a comment, and the reviewing happened in there. The product was just how the file got delivered.'),
    panel(kit.fig([
        (s('blueprint', 'Dissecting v0.0: the v0 screen drawn as a blueprint, annotated with overly generous white space, '
           'two menu bars, content living inside the rows, and flows triggered too far apart', 1800, 1160),
         '<b>My teardown.</b> 2 menu bars, content hidden inside rows, and 2 ways to close a trail, far apart.')], 'cs-1')))

# ---- 2 the first move: the work into the product
body += kit.section(
    kit.block('I moved the work out of the attachment and into the product.',
              'I audited the product and, with small moves engineering could afford, broke up the single screen first. I gave Paper Trails, the whole reason the product existed, a high level view of all trails. Each trail is a card associated with its state, a pattern users already knew.',
              'Then I gave each trail a view of its own, and moved the account IDs out of the attachment and into a component of their own, one click to copy each. Same feature set, different value proposition: over 90% of users engaged with it, and it stayed the most used in the product.'),
    panel(kit.fig([
        (s('v2-v1-board', 'Cable v1.0: the Paper Trails home, trails as cards grouped into Needs Reviewing, In Progress and Closed',
           2160, 1428),
         '<b>All trails.</b> Each trail a card in its state.'),
        (pic('v2-v1-trail', 'Cable v1.0: a single Paper Trail, its account IDs listed one per row with a copy button, beside the trail timeline',
             2160, 1428, 'v2-v1-list', 600, 1128, 'cb-tall'),
         '<b>One trail.</b> Its account IDs, one click to copy each.'),
    ], 'cs-2 cs-end')))

# ---- 3 the turn: the method (the v3 moment panel's idea and table are folded into the text, v14 round)
body += kit.section(
    kit.block('I stopped asking users how they worked, and asked what they needed. One feature became 10.',
              'That first win got me talking to the users, mostly MLROs in small fincrime teams. They could describe the steps they already took, but not a product that didn’t exist yet. So I stopped asking how they did the work. I asked what outcome they needed, how they were getting there, and whether a better route existed.',
              'I kept the workshops weekly with our pilot users, leaning on the 2 compliance experts on our team. It started with the card: supervisors spent their days assigning priority and owner, so both moved onto it, trivial to us, a big deal to them. Soon small tweaks to existing elements became full features. Nobody planned 10.'),
    panel(
        kit.fig([(s('v2-card-pickers', 'A trail card gaining a priority picker and an owner picker, from the plain card to the finished one',
                    1120, 973),
                  '<b>Priority and owner, on the card.</b> Seen in how supervisors worked, confirmed in interviews.')],
                'cs-1 cb-narrow'),
        kit.fig([
            (s('assurance', 'Assurance: every check against the bank’s controls, passed, failed or without data', 900, 640),
             '<b>Assurance, one of the 10.</b> Every account and transaction tested, continuously.'),
        ], 'cs-1 cb-mid')))

# ---- 4 the banks' ask
body += kit.section(
    kit.block('The banks asked for Cable inside Cable. I made it the same product with different data.',
              'The sponsor banks wanted Cable inside Cable: the same product pointed at the fintechs they oversee, so they could read those controls the way they read their own. Working out how that could exist was mine. In Oversight, Dashboard, Paper Trails and Assurance work exactly as they do outside it, so there was nothing new to learn and no second version to build.',
              'One rule sat behind every decision: a bank must never mistake a fintech’s Paper Trail for its own. So the fintech’s logo sits beside the tabs and on every card.'),
    panel(kit.fig([
        (s('v2-programs', 'Programs: the fintech programs a bank oversees, with their combined dashboard sliding over the list', 2160, 1536),
         '<b>All programs.</b> The fintechs a bank oversees, their combined dashboard on top.'),
        (s('v2-oversight-2', 'Oversight in 2.0: one fintech’s Paper Trails board, its logo beside the tabs and on every card', 2160, 1428),
         '<b>One fintech.</b> Its logo beside the tabs and on every card.'),
    ], 'cs-2 cs-end cb-eq')))

# ---- 5 the bridge into 3.0
body += kit.section(
    kit.block('Oversight broke the UI. That made the case for rebuilding it as one system.',
              'Every feature had grown its own way of doing things, and Oversight had stacked 4 headers on one screen. A full rebuild was a hard sell. Oversight pushed it through: the banks’ interest in it was rising. Engineering and I rebuilt the information architecture and the code beneath it.',
              'I found the patterns doing the same job in different ways, kept the strongest of each, and extended it to cover every case. I folded the headers into a single bar that still told you which bank, which fintech and which feature you were in. Testing showed most people navigated with the browser’s back button, so the new navigation could be quieter.'),
    panel(
        kit.fig([
            (s('v2-nav-2', 'Cable 2.0 Oversight: the top bar, the fintech with its tabs, the trail filters and the section heading, '
               'each layer tinted a different colour', 2474, 544),
             '<b>2.0.</b> 4 headers stacked on one screen.'),
            (s('v2-nav-3', 'Cable 3.0 Oversight: one floating bar with the feature tabs and the fintech, then the trail filters', 2474, 544),
             '<b>3.0.</b> Folded into a single floating bar.'),
        ], 'cs-1 cb-nav'),
        kit.fig([
            (s('paper-trail-3', 'Cable 3.0: a PEP QA trail under review, every account listed with its review state, '
               'one opened on its QA questions', 1240, 799, maxw=1040),
             '<b>Paper Trail 3.0.</b> A review state on every ID, and a close button that waits for a comment.')], 'cs-1')))

# ---- 6 the result
body += kit.section(
    kit.block('After 3.0, the free pilot became Cable’s first paying client.',
              'The suite was finished, solid and reliable, with the right amount of polish to be worth the price. Banks buy slowly, on trust, and on a return that outweighs the disruption of changing how people work. 3.0 cleared that bar. Tide, our pilot partner, converted first. Quaint Oak Bank, Griffin and Ramp followed.'))

# ---- close: the recap of the whole work and its results, in words, then the line to leave with
body += kit.section(
    kit.block('Working isn’t enough. It has to be worth switching to.',
              'I gave the one feature room, and the work a place to happen: the account IDs came out of an attachment and became the most used component in the product. I stopped asking for steps and designed for outcomes, and the single feature grew into a suite. When the banks wanted Cable inside Cable, I gave them the same product with different data, then rebuilt a bag of features as one system with engineering. The pilot paid, and more clients followed.',
              'Cable worked from day one. What it lacked was a reason to switch.'),
    cls='cs-last')

CSS = """
.cs-shot{border-radius:6px}
.cs-1 figure picture,.cs-2 figure picture{display:block}
.cs-1 figcaption{max-width:60ch}
.cs-panel .cs-row+.cs-row{margin-top:clamp(40px,6vw,80px)}
.cb-narrow{max-width:620px;margin-inline:auto}
.cb-mid{max-width:900px;margin-inline:auto}   /* the 900px screen at its own size, its caption on its left edge */
/* two desktop screens of different ratios (1.406 and 1.513): columns in that proportion, so the row is one height */
@media (min-width:601px){.cb-eq{grid-template-columns:1.406fr 1.513fr}}
/* facts as on Confirmo v14: columns as wide as their words, spread across the row */
@media (min-width:901px){.cs .cs-facts{grid-template-columns:repeat(var(--nf),auto);justify-content:space-between}}
.cb-nav{gap:clamp(24px,3vw,40px)}
.cb-nav .cs-shot{border-radius:0}
@media (max-width:600px){
  .cs-2{grid-template-columns:1fr}
  .cs-panel{margin-inline:-20px;border-radius:0;padding:24px 12px}
  .cs-row figcaption{padding-inline:8px}
  .cb-tall img{max-width:260px}
  .cs .cs-facts{grid-template-columns:1fr}.cs .cs-facts div{padding-bottom:0}   /* one fact per line, as on Confirmo v14 */
  .cs-end figcaption{min-height:0}   /* stacked: no reserved caption height */
}
"""
K.write_case('cable-v4', 'Cable · Cesar Garcia', body, tint='#2a63c4', css_extra=CSS,
             desc='It worked. Nobody used it.')
