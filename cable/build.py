#!/usr/bin/env python3
"""Cable case, cxg v2 (Clarus design via kit_cxg). Written from every source: TheRecord/cable.md, the live cxd page,
all nine FolioCatalog versions and cxg v1 (notes in _work/intake.md, every screen judged in _work/screens.md).
Pictures: _work/crops2.py makes the v2-* files (3x renders of Portfolio/cable/screens, the Rebuild's pickers diagram,
the Figma page's header diagram); the four feature tiles and Paper Trail 3.0 are v1's crops of the live pictures.
Run: python3 cable/build.py"""
import sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit

def s(name, alt, w, h, maxw=None): return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def pic(name, alt, w, h, small, sw, sh, cls=''):
    """a wide desktop screen that becomes a detail crop on a phone, where the whole screen would be unreadable"""
    return (f'<picture class="{cls}"><source media="(max-width:600px)" srcset="img/{small}.webp" width="{sw}" height="{sh}">'
            + s(name, alt, w, h) + '</picture>')
def panel(*rows): return kit.panel(''.join(rows))

# ---- top: the whole product as I found it
body = K.top(
    'It worked.<br>Nobody used it.',
    'Banks and fintechs have to prove their financial crime controls work. Cable automated that proof, and it worked. '
    'But it was one screen, one feature, one free pilot and no sales: it gave nobody a reason to change how they worked. '
    'As its only designer, I rebuilt it around outcomes. It grew into a suite of 10 features, '
    'and the pilot became Cable’s first paying client.',
    [('Role', 'Founding Designer'), ('Years', '2020–22'),
     ('Product', 'Compliance platform'), ('Market', 'B2B, financial crime'), ('Platform', 'Web')])
body += panel(kit.fig([
    (s('v2-v0', 'Cable v0.0: the single Paper Trail screen, trails as rows, one opened in place on its comments and a CSV of company IDs',
       2160, 1428),
     '<b>v0.0, the whole product when I joined.</b> One screen: each trail opens in place, as a row, '
     'with its comments underneath.')], 'cs-1')) + '\n'

# ---- the fault
body += kit.section(
    kit.block('The product was the manual process, reproduced in software.',
              'Specs came straight from users describing their day. Each step they named became a UI element, built faithfully, '
              'and the outcome behind the steps was left out. The product did the job exactly the way compliance teams '
              'already did it by hand.',
              'The most important work happened inside an attachment: the account IDs under review arrived as a CSV in a comment, '
              'and the reviewing happened in there. A tool has to be many times better before people give up a habit. '
              'This one added almost nothing on top.'),
    panel(kit.fig([
        (s('blueprint', 'Dissecting v0.0: the v0 screen drawn as a blueprint, annotated with overly generous white space, '
           'two menu bars, content living inside the rows, and flows triggered too far apart', 1800, 1160),
         '<b>My teardown of v0.0.</b> Generous white space, 2 menu bars, content hidden inside rows that push the rest '
         'out of view, and 2 ways to close a trail, far apart.')], 'cs-1')))

# ---- v1.0: room for the feature, a place for the work
body += kit.section(
    kit.block('I gave the one feature room, and the work a place to happen.',
              'I audited it and tuned it up first, with small moves engineering could afford. I split the single screen in two. '
              'Paper Trails got a home of its own: each trail a card in its state, a pattern users knew from their project '
              'management tools, which let me drop the filter component.',
              'Then each trail got a view of its own, and the account IDs came out of the attachment into a list, one click to '
              'copy each. Same feature set, different value proposition: over 90% of users engaged with the list, and it stayed '
              'the most used component in the product.'),
    panel(kit.fig([
        (s('v2-v1-board', 'Cable v1.0: the Paper Trails home, trails as cards grouped into Needs Reviewing, In Progress and Closed',
           2160, 1428),
         '<b>All trails.</b> Cards grouped by state: Needs Reviewing, In Progress, Closed.'),
        (pic('v2-v1-trail', 'Cable v1.0: a single Paper Trail, its account IDs listed one per row with a copy button, beside the trail timeline',
             2160, 1428, 'v2-v1-list', 600, 1128, 'cb-tall'),
         '<b>One trail.</b> Its account IDs in a list of their own, each with a copy button.'),
    ], 'cs-2 cs-end')))

# ---- v2.0: the method, and what it grew
body += kit.section(
    kit.block('I asked users for outcomes, not steps. Each answer became a feature.',
              'I stopped asking how they did the work. I asked what outcome they needed, how they were getting there, and whether '
              'a better route existed. I ran that research weekly with our pilot users, mostly MLROs in small fincrime teams, '
              'and leaned on the two compliance experts on our team.',
              'They were not technical people, so the first wins were small. Supervisors spent their days assigning priority and '
              'owner, so both moved onto the card: trivial to us, a big deal to them. Every feature ended with the same question, '
              'what else can we help with, and the roadmap took shape as we went.'),
    panel(
        kit.fig([(s('v2-card-pickers', 'A trail card gaining a priority picker and an owner picker, from the plain card to the finished one',
                    1120, 973),
                  '<b>Priority and owner, on the card.</b> Seen in how supervisors worked, then confirmed in interviews.')],
                'cs-1 cb-narrow'),
        kit.fig([
            (s('risk-assessment', 'Risk Assessment: each typology risk scored for inherent and residual risk as it is filled in', 900, 640),
             '<b>Risk Assessment.</b> The yearly assessment, built in rather than in a spreadsheet: scored as you fill it in, locked once approved.'),
            (s('reports', 'Reports: a PEP QA sample, reviewed account by account, with the QA score beside it', 900, 640),
             '<b>Reports.</b> The product drew the QA sample, asked the questions and returned the score, ready for a regulator.'),
            (s('assurance', 'Assurance: every check against the bank’s controls, passed, failed or without data', 900, 640),
             '<b>Assurance.</b> Every account and transaction tested against the bank’s controls, continuously, not a sample once a quarter.'),
            (s('actions', 'Actions hub: every finding with an owner, a due date and a state', 900, 640),
             '<b>Actions.</b> Every finding, wherever it surfaced, carries an owner and a date.'),
        ], 'cs-2')))

# ---- Oversight: the banks' ask, and what it did to the UI
body += kit.section(
    kit.block('The banks wanted Cable inside Cable.',
              'Sponsor banks asked to see the fintechs they oversee the way they see their own controls. Working out how that could '
              'exist was mine. I made it the same product with different data: Dashboard, Paper Trails and Assurance work exactly '
              'as they do outside Oversight, so there was nothing new to learn and no second version to build.',
              'One rule sat behind every decision: a bank must never mistake a fintech’s Paper Trail for its own. So the fintech’s '
              'logo sits beside the tabs and on every card. Oversight, then called Programs, put immediate strain on the UI.'),
    panel(kit.fig([
        (s('v2-programs', 'Programs: the fintech programs a bank oversees, with their combined dashboard sliding over the list', 2160, 1536),
         '<b>All programs.</b> The fintechs a bank oversees, with their combined dashboard sliding over the list.'),
        (s('v2-oversight-2', 'Oversight in 2.0: one fintech’s Paper Trails board, its logo beside the tabs and on every card', 2160, 1428),
         '<b>One fintech.</b> Moneygreen’s trails, seen by its bank: its logo beside the tabs and on every card.'),
    ], 'cs-2 cs-end')))

# ---- v3.0: one system
body += kit.section(
    kit.block('A bag of features, rebuilt as one system.',
              'A full rebuild was a hard sell. Oversight pushed it through: it was our most popular feature, and the banks’ '
              'interest in it was rising. Removing the menu bar looked like a small design change and was a big engineering one, '
              'because so much of the structure hung on it. We rebuilt the information architecture and the code beneath it.',
              'I designed all of it at once, because by then I knew what the product had to be. I found the patterns doing the '
              'same job in different ways, kept the strongest of each, and extended it to cover every case. Testing showed most '
              'people navigated with the browser’s back button, so the new structure could afford quieter navigation.'),
    panel(
        kit.fig([
            (s('v2-nav-2', 'Cable 2.0 Oversight: the top bar, the fintech with its tabs, the trail filters and the section heading, '
               'each layer tinted a different colour', 2474, 544),
             '<b>2.0.</b> Oversight stacked 4 headers to say which bank, which fintech and which feature you were in.'),
            (s('v2-nav-3', 'Cable 3.0 Oversight: one floating bar with the feature tabs and the fintech, then the trail filters', 2474, 544),
             '<b>3.0.</b> One floating bar says all 3.'),
        ], 'cs-1 cb-nav'),
        kit.fig([
            (s('paper-trail-3', 'Cable 3.0: a PEP QA trail under review, every account listed with its review state, '
               'one opened on its QA questions', 1240, 799, maxw=1040),
             '<b>Paper Trail 3.0.</b> Review states on every ID line, actions assigned from the rest of the suite, '
             'and a close button that waits for a comment.')], 'cs-1')))

# ---- outcome
quote = ('<blockquote class="cb-quote"><p>“Compliance officers are conservative people.”</p>'
         '<footer>Natasha Vernier, co-founder and CEO of Cable<span>The SPL podcast, 2023</span></footer></blockquote>')
body += kit.section(
    kit.block('Working isn’t enough. It has to be worth switching to.',
              'Banks buy slowly, on trust, and on a return that outweighs the disruption of changing how people work. '
              '3.0 cleared that bar.',
              'Tide, our pilot partner, converted first. Quaint Oak Bank, Griffin and Ramp followed. '
              'Every client got Cable in its own brand, themed by hand from its guidelines.'),
    panel(kit.fig([
        (s('v2-griffin', 'Griffin’s Cable, in Griffin’s brand: its own risk assessment beside the fintech programs it oversees', 1800, 1280),
         '<b>Griffin, in its own brand.</b> Its risk assessment, beside the fintech programs it oversees.'),
        (s('v2-griffin-risks', 'Griffin’s risks and controls: each risk scored as it is filled in, with the controls that cover it', 1800, 1280),
         '<b>Its risks and controls.</b> Each risk scored as it is filled in, against the controls that cover it.'),
    ], 'cs-2')),
    f'<div class="cb-end">{quote}</div>')

CSS = """
.cs-shot{border-radius:6px}
.cs-1 figure picture,.cs-2 figure picture{display:block}
.cs-1 figcaption{max-width:60ch}
.cs-panel .cs-row+.cs-row{margin-top:clamp(40px,6vw,80px)}
.cb-narrow{max-width:620px;margin-inline:auto}
.cb-nav{gap:clamp(24px,3vw,40px)}
.cb-nav .cs-shot{border-radius:0}
.cb-end{margin-top:clamp(56px,8vw,112px)}
.cb-quote p{font:600 clamp(26px,3vw,40px)/1.15 "Inter Tight",Inter,sans-serif;letter-spacing:-.015em;color:var(--ink);text-wrap:balance;max-width:18ch}
.cb-quote footer{margin-top:16px;font-size:15px;color:var(--body)}
.cb-quote footer span{display:block;font-size:13px;color:var(--soft)}
@media (max-width:600px){
  .cs-2{grid-template-columns:1fr}
  .cs-panel{margin-inline:-20px;border-radius:0;padding:24px 12px}
  .cs-row figcaption{padding-inline:8px}
  .cb-tall img{max-width:260px}
  .cs .cs-facts{grid-template-columns:1fr 1fr}
}
"""
K.write_case('cable', 'Cable · Cesar Garcia', body, tint='#2a63c4', css_extra=CSS,
             desc='It worked. Nobody used it.')
