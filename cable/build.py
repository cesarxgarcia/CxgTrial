#!/usr/bin/env python3
"""Cable case, cxg trial (Clarus design via kit_cxg). Screens are the live page's own pictures
(~/Claude/Portfolio/cable/img/v3), cropped by _work/crops.py; two wide screens swap to a readable detail on a phone.
Run: python3 cable/build.py"""
import sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit

def s(name, alt, w, h, maxw=None): return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def pic(name, alt, w, h, small, sw, sh, cls=''):
    """a wide desktop screen that becomes a detail crop on a phone, where the whole screen would be unreadable"""
    return (f'<picture class="{cls}"><source media="(max-width:600px)" srcset="img/{small}.webp" width="{sw}" height="{sh}">'
            + s(name, alt, w, h) + '</picture>')

# ---- top
body = K.top(
    'Cable worked, and nobody used it. Built for outcomes, it grew into a suite that sold.',
    'One screen, one feature, one pilot, no sales. That was Cable when I joined: '
    'financial-crime software for the compliance teams at banks and fintechs.',
    [('Role', 'Founding Designer'), ('Years', '2020–22'),
     ('Product', 'Compliance platform'), ('Market', 'B2B, financial crime'), ('Platform', 'Web')],
    stats_row=[('Free → Paid', 'From pilot to paying clients'), ('10x', 'The feature set, from 1 feature'),
               ('90%+', 'Of users engaged with the account ID list')])
body += kit.panel(s('paper-trail-3', 'Cable 3.0: a PEP QA trail under review, every account listed with its review state, '
                    'one opened on its QA questions', 1240, 799, maxw=1040)) + '\n'

# ---- v0: the fault
body += kit.section(
    kit.block('The product was the manual process, reproduced in software.',
              'The team had built each step faithfully and neglected the outcomes behind them. '
              'That asked people to change how they work for a marginal gain, a tough trade.',
              'The most important work was happening inside an attachment. The account IDs under review arrived as a CSV '
              'uploaded into the chat, and the reviewing happened in there. The product was just how the file got delivered.'),
    kit.panel(kit.fig([
        (pic('v0', 'Cable v0.0: the single Paper Trail screen, trails as rows, one opened on its comments and a CSV of company IDs',
             1800, 1190, 'v0-detail', 520, 190),
         '<b>v0.0, the only screen.</b> Trails open in place, as rows. The list under review is the CSV in a comment.'),
        (s('blueprint', 'Dissecting v0.0: the v0 screen drawn as a blueprint, annotated with overly generous white space, '
           'two menu bars, content living inside the rows, and flows triggered too far apart', 1800, 1160),
         '<b>Dissecting v0.0.</b> My teardown: content hidden inside rows that push the rest out of view, 2 menu bars, '
         'generous white space, and 2 ways to close a trail, far apart.'),
    ], 'cs-1')))

# ---- v1: room for the feature, a place for the work
body += kit.section(
    kit.block('I gave the one feature room, and the work a place to happen.',
              'I broke up the single screen first. It blocked the two things the product needed: to grow, and to be worth using. '
              'There was no blueprint to follow, so I designed on instinct, our pilot users and first principles.',
              'Paper Trails, the whole reason the product existed, got an overview: each trail a card with its state, '
              'a pattern users already knew. Then each trail got a view of its own, and the account IDs came out of the '
              'attachment into a list, one click to copy each. Same feature set, different value proposition: '
              'over 90% of users engaged with it.'),
    kit.panel(kit.fig([
        (s('v1-dashboard', 'Cable v1.0: the Paper Trails overview, trails grouped into Needs Reviewing, In Progress and Closed cards', 1800, 1190),
         '<b>All trails.</b> Cards grouped by state: Needs Reviewing, In Progress, Closed.'),
        (pic('v1-trail', 'Cable v1.0: a single Paper Trail, its account IDs listed one per row with a copy button, beside the trail timeline',
             1800, 1160, 'v1-trail-detail', 375, 705, 'cb-tall'),
         '<b>One trail.</b> Its account IDs in a list of their own, each with a copy button.'),
    ], 'cs-1')))

# ---- v2: outcomes, not steps
body += kit.section(
    kit.block('Designed for outcomes, not steps, the product grew feature by feature.',
              'Fincrime tooling was new ground, so our pilot partners had little reference for what to ask for. '
              'Something worth reacting to changed the quality of what came back.',
              'I stopped asking users how they did the work. I asked what outcome they needed, how they were getting there, '
              'and whether a better route existed. In frequent workshops, small tweaks to existing elements became full features, '
              'and the roadmap took shape as we went.'),
    kit.panel(kit.fig([
        (s('risk-assessment', 'Risk Assessment: each typology risk scored for inherent and residual risk as it is filled in', 900, 640),
         '<b>Risk Assessment.</b> Scored as you fill it in, locked once approved.'),
        (s('reports', 'Reports: a PEP QA sample, reviewed account by account, with the QA score beside it', 900, 640),
         '<b>Reports.</b> Sample, questions and score, ready for a regulator.'),
        (s('assurance', 'Assurance: every check against the bank’s controls, passed, failed or without data', 900, 640),
         '<b>Assurance.</b> Every account and transaction tested, continuously.'),
        (s('actions', 'Actions hub: every finding with an owner, a due date and a state', 900, 640),
         '<b>Actions.</b> Every finding carries an owner and a date.'),
    ], 'cs-2')))

# ---- Oversight: the ask that strained the UI
body += kit.section(
    kit.block('The banks wanted Cable inside Cable.',
              'The sponsor banks wanted the same product pointed at the fintechs they oversee, '
              'so they could read those controls the way they read their own.',
              'Oversight (then Programs) became a flagship on par with Paper Trails, and it put immediate strain on the UI.'),
    kit.panel(kit.fig([
        (s('programs-overview', 'Programs: the fintech programs a bank oversees, with the dashboard sheet sliding over the list', 1240, 882, maxw=1040),
         '<b>Programs.</b> The fintechs a bank oversees, with a dashboard sheet sliding over the list: headers on headers.'),
    ], 'cs-1')))

# ---- v3: one system
body += kit.section(
    kit.block('A bag of features, rebuilt as one system.',
              'A full rebuild was a hard sell. Oversight pushed it through: it was our most popular feature, '
              'and the banks’ interest in it was rising.',
              'I designed all of it at once, because by then I knew what the product had to be. I found the patterns doing '
              'the same job in different ways, kept the strongest of each, and extended it to cover every case. '
              'We rebuilt the information architecture and the code beneath it.'),
    kit.panel(kit.fig([
        (s('nav-v2', 'Cable 2.0 Oversight: the top bar, the fintech with its tabs, then the trail filters, stacked', 1800, 600),
         '<b>Before.</b> Oversight had stacked header on header to say where you were.'),
        (s('nav-v3', 'Cable 3.0 Oversight: the blue side navigation and a single floating bar with the tabs and the fintech', 1800, 600),
         '<b>After.</b> One bar that still tells you which bank, which fintech and which feature you are in.'),
    ], 'cs-1')))

# ---- outcome
quote = ('<blockquote class="cb-quote"><p>“Compliance officers are conservative people.”</p>'
         '<footer>Natasha Vernier, co-founder and CEO of Cable<span>The SPL podcast, 2023</span></footer></blockquote>')
body += kit.section(
    kit.block('Working isn’t enough. It has to be worth switching to.',
              'Banks buy slowly, on trust, and on a return that outweighs the disruption of changing how people work. '
              '3.0 cleared that bar.',
              'Tide, our pilot partner, converted first. Quaint Oak Bank, Griffin and Ramp followed, and in the years after, '
              'more than 50 banks and fintechs.'),
    kit.panel(kit.fig([
        (s('griffin', 'Risk Assessment for Griffin: its own assessment beside the programs it oversees, each scored for inherent and residual risk',
           1240, 882, maxw=1040),
         '<b>Griffin.</b> Its own risk assessment, beside the fintech programs it oversees.'),
    ], 'cs-1')),
    f'<div class="cs-text cb-end">{quote}<div><p>Cable was acquired in 2026.</p></div></div>')

CSS = """
.cs-shot{border-radius:6px}
.cs-1 figure picture{display:block}
.cs-1 figcaption{max-width:60ch}
.cb-end{margin-top:clamp(56px,8vw,112px);align-items:end}
.cb-quote p{font:600 clamp(26px,3vw,40px)/1.15 "Inter Tight",Inter,sans-serif;letter-spacing:-.015em;color:var(--ink);text-wrap:balance;max-width:18ch}
.cb-quote footer{margin-top:16px;font-size:15px;color:var(--body)}
.cb-quote footer span{display:block;font-size:13px;color:var(--soft)}
.cb-end > div p{font:600 clamp(22px,2.2vw,30px)/1.25 "Inter Tight",Inter,sans-serif;color:var(--ink)}
@media (max-width:600px){
  .cs-2{grid-template-columns:1fr}
  .cs-panel{margin-inline:-20px;border-radius:0;padding:24px 12px}
  .cs-row figcaption{padding-inline:8px}
  .cb-tall img{max-width:260px}
  .cs .cs-facts{grid-template-columns:1fr 1fr}
  .cs .cx-stats div:first-child{grid-column:1/-1}
}
"""
K.write_case('cable', 'Cable · Cesar Garcia', body, tint='#2a63c4', css_extra=CSS,
             desc='Cable worked, and nobody used it. Built for outcomes, it grew into a suite that sold.')
