#!/usr/bin/env python3
"""Cable case, cxg v3 (MakeCS: built from _work/megaview.md via _work/spine.md). Angle: worth switching to.
v2's build is kept in _work/v2build/. Every screen judged in _work/screens.md.
Pictures: _work/crops2.py makes the v2-* files (3x renders of Portfolio/cable/screens, the Rebuild's pickers diagram,
the Figma page's header diagram); the four feature tiles and Paper Trail 3.0 are v1's crops of the live pictures.
Run: python3 cable/build.py"""
import sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit
K.VERSION = 'v3'

def moment(idea, rows, note='', head=('Before', 'After')):
    """a decision with no screen: the idea in one line, then before and after, row by row"""
    tr = ''.join(f'<div class="mo-r" role="row"><span class="mo-k" role="rowheader">{k}</span>'
                 f'<span class="mo-b" role="cell">{b}</span><span class="mo-a" role="cell">{a}</span></div>' for k, b, a in rows)
    return (f'<div class="cs-panel mo"><p class="mo-idea">{idea}</p>'
            f'<div class="mo-t" role="table" aria-label="{kit.esc(head[0])} and {kit.esc(head[1])}">'
            f'<div class="mo-r mo-h" role="row"><span role="columnheader"></span><span role="columnheader">{head[0]}</span>'
            f'<span role="columnheader">{head[1]}</span></div>{tr}</div>'
            + (f'<p class="mo-note">{note}</p>' if note else '') + '</div>')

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

# ---- 1 the fault
body += kit.section(
    kit.block('The product was the manual process, reproduced in software. Nobody changes a habit for that.',
              'Specs came straight from users describing their day. Each step they named became a UI element, built faithfully, '
              'and the outcome behind the steps was left out. The product did the job exactly the way compliance teams '
              'already did it by hand.',
              'The most important work happened inside an attachment: the account IDs under review arrived as a CSV in a comment, '
              'and the reviewing happened in there. People change how they work for a tool many times better. '
              'This one added almost nothing on top.'),
    panel(kit.fig([
        (s('blueprint', 'Dissecting v0.0: the v0 screen drawn as a blueprint, annotated with overly generous white space, '
           'two menu bars, content living inside the rows, and flows triggered too far apart', 1800, 1160),
         '<b>My teardown of v0.0.</b> Generous white space, 2 menu bars, content hidden inside rows that push the rest '
         'out of view, and 2 ways to close a trail, far apart.')], 'cs-1')))

# ---- 2 the first move: the work into the product
body += kit.section(
    kit.block('I moved the work out of the attachment. Over 90% of users engaged with it.',
              'I audited it and tuned it up first, with small moves engineering could afford. I split the single screen in two. '
              'Paper Trails got a home of its own: each trail a card in its state, a pattern users knew from their project '
              'management tools, which let me drop the filter component.',
              'Then each trail got a view of its own, and the account IDs came out of the attachment into a list, one click to '
              'copy each. Same feature set, different value proposition. The list stayed the most used component in the product.'),
    panel(kit.fig([
        (s('v2-v1-board', 'Cable v1.0: the Paper Trails home, trails as cards grouped into Needs Reviewing, In Progress and Closed',
           2160, 1428),
         '<b>All trails.</b> Cards grouped by state: Needs Reviewing, In Progress, Closed.'),
        (pic('v2-v1-trail', 'Cable v1.0: a single Paper Trail, its account IDs listed one per row with a copy button, beside the trail timeline',
             2160, 1428, 'v2-v1-list', 600, 1128, 'cb-tall'),
         '<b>One trail.</b> Its account IDs in a list of their own, each with a copy button.'),
    ], 'cs-2 cs-end')))

# ---- 3 the turn: the method
body += kit.section(
    kit.block('I stopped asking users how they worked, and asked what they needed. One feature became 10.',
              'That first spark got me talking to the users, mostly MLROs in small fincrime teams. They weren’t technical '
              'people, and they could only describe the steps they already took. So I changed the question, and asked it '
              'weekly with our pilot users, leaning on the two compliance experts on our team.',
              'The first wins were small. Supervisors spent their days assigning priority and owner, so both moved onto the card: '
              'trivial to us, a big deal to them. Nobody planned 10 features. Each one grew from the answers to the last.'),
    moment('Users can describe their steps. They can’t describe a product that doesn’t exist yet.',
           [('The question', 'How do you do the work?', 'What outcome do you need, and is there a better route to it?'),
            ('What it built', 'Each step, as a UI element', 'A feature, with the steps automated or made easier'),
            ('With users', 'Requests, shipped as requirements', 'Weekly research and workshops with the pilot’s users'),
            ('What came next', 'The next request', 'The same question every time: what else can we help with?')],
           head=('How specs were made', 'How I made them')),
    panel(
        kit.fig([(s('v2-card-pickers', 'A trail card gaining a priority picker and an owner picker, from the plain card to the finished one',
                    1120, 973),
                  '<b>Priority and owner, on the card.</b> Seen in how supervisors worked, then confirmed in interviews.')],
                'cs-1 cb-narrow'),
        kit.fig([
            (s('assurance', 'Assurance: every check against the bank’s controls, passed, failed or without data', 900, 640),
             '<b>Assurance.</b> Every account and transaction tested against the bank’s controls, continuously, not a sample once a quarter.'),
            (s('risk-assessment', 'Risk Assessment: each typology risk scored for inherent and residual risk as it is filled in', 900, 640),
             '<b>Risk Assessment.</b> The yearly assessment, built in rather than in a spreadsheet: scored as you fill it in, locked once approved.'),
        ], 'cs-2')))

# ---- 4 the banks' ask
body += kit.section(
    kit.block('The banks asked for Cable inside Cable. I made it the same product with different data.',
              'Sponsor banks asked to see the fintechs they oversee the way they see their own controls. Working out how that could '
              'exist was mine. Dashboard, Paper Trails and Assurance work exactly as they do outside Oversight, so there was '
              'nothing new to learn and no second version to build.',
              'One rule sat behind every decision: a bank must never mistake a fintech’s Paper Trail for its own. So the fintech’s '
              'logo sits beside the tabs and on every card.'),
    panel(kit.fig([
        (s('v2-programs', 'Programs: the fintech programs a bank oversees, with their combined dashboard sliding over the list', 2160, 1536),
         '<b>All programs.</b> The fintechs a bank oversees, with their combined dashboard sliding over the list.'),
        (s('v2-oversight-2', 'Oversight in 2.0: one fintech’s Paper Trails board, its logo beside the tabs and on every card', 2160, 1428),
         '<b>One fintech.</b> Moneygreen’s trails, seen by its bank: its logo beside the tabs and on every card.'),
    ], 'cs-2 cs-end')))

# ---- 5 the bridge into 3.0
body += kit.section(
    kit.block('Oversight broke the UI. That made the case for rebuilding it as one system.',
              'Every feature had grown its own way of doing things, and Oversight stacked header on header. A full rebuild was a '
              'hard sell. Oversight pushed it through, with the banks’ interest in it rising, and engineering rebuilt the '
              'information architecture and the code beneath it.',
              'Removing the menu bar looked like a small design change and was a big engineering one, because so much of the '
              'structure hung on it. With the code being rewritten anyway, I found the patterns doing the same job in different '
              'ways, kept the strongest of each and extended it to every feature, and bundled in fixes users had asked for. '
              'Testing showed most people navigated with the browser’s back button, so the new navigation could be quieter.'),
    panel(
        kit.fig([
            (s('v2-nav-2', 'Cable 2.0 Oversight: the top bar, the fintech with its tabs, the trail filters and the section heading, '
               'each layer tinted a different colour', 2474, 544),
             '<b>2.0.</b> Oversight stacked 4 headers to say which bank, which fintech and which feature you were in.'),
            (s('v2-nav-3', 'Cable 3.0 Oversight: one floating bar with the feature tabs and the fintech, then the trail filters', 2474, 544),
             '<b>3.0.</b> One floating bar carries the bank, the fintech and the feature.'),
        ], 'cs-1 cb-nav'),
        kit.fig([
            (s('paper-trail-3', 'Cable 3.0: a PEP QA trail under review, every account listed with its review state, '
               'one opened on its QA questions', 1240, 799, maxw=1040),
             '<b>Paper Trail 3.0.</b> Review states on every ID line, actions assigned from the rest of the suite, '
             'and a close button that waits for a comment.')], 'cs-1')))

# ---- 6 the result
body += kit.section(
    kit.block('After 3.0, the free pilot became Cable’s first paying client.',
              'Banks buy slowly, on trust, and on a return worth the disruption of changing how people work. '
              'Tide, our pilot partner, converted first. Quaint Oak Bank, Griffin and Ramp followed.'),
    panel(kit.fig([
        (s('v2-griffin', 'Griffin’s Cable: its own risk assessment beside the fintech programs it oversees', 1800, 1280, maxw=1040),
         '<b>Griffin.</b> Its own risk assessment, beside the fintech programs it oversees.')], 'cs-1')))

# ---- close
body += kit.section(
    kit.block('Working isn’t enough. It has to be worth switching to.',
              'Cable worked from day one. What it lacked was a reason to switch: the work happening inside it, features built '
              'for what users needed, and one system holding them together.',
              'The 10 features were never the point. The change in how we found them was.'),
    cls='cs-last')

HEAD = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">')
CSS = """
.cs-shot{border-radius:6px}
.cs-1 figure picture,.cs-2 figure picture{display:block}
.cs-1 figcaption{max-width:60ch}
.cs-panel .cs-row+.cs-row{margin-top:clamp(40px,6vw,80px)}
.cb-narrow{max-width:620px;margin-inline:auto}
.cb-nav{gap:clamp(24px,3vw,40px)}
.cb-nav .cs-shot{border-radius:0}
/* the moment: a decision with no screen. The idea in the page's only serif, then the rows */
.cs-panel.mo{padding:clamp(36px,6.5vw,96px) clamp(20px,6vw,88px)}
.mo-idea{font:400 clamp(34px,4.9vw,66px)/1.04 "Instrument Serif",Georgia,serif;letter-spacing:-.01em;color:var(--ink);max-width:19ch;text-wrap:balance;margin:0}
.mo-t{margin-top:clamp(36px,5.5vw,72px)}
.mo-r{display:grid;grid-template-columns:minmax(96px,.55fr) 1fr 1fr;gap:6px clamp(16px,3vw,40px);padding:16px 0;border-top:1px solid var(--rule);font-size:16px;line-height:1.45}
.mo-r.mo-h{border-top:0;padding:0 0 10px;font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-k{font:500 12px/1.9 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-b{color:var(--soft)}
.mo-a{color:var(--ink);font-weight:600}
.mo-note{margin:clamp(20px,2.5vw,32px) 0 0;padding-top:16px;border-top:1px solid var(--rule);font-size:15px;line-height:1.5;color:var(--body);max-width:60ch}
@media (max-width:600px){
  .cs-2{grid-template-columns:1fr}
  .cs-panel{margin-inline:-20px;border-radius:0;padding:24px 12px}
  .cs-row figcaption{padding-inline:8px}
  .cb-tall img{max-width:260px}
  .cs .cs-facts{grid-template-columns:1fr 1fr}
  .mo-r{grid-template-columns:1fr 1fr}
  .mo-r .mo-k{grid-column:1/-1}
  .mo-r.mo-h span:first-child{display:none}
}
"""
K.write_case('cable', 'Cable · Cesar Garcia', body, tint='#2a63c4', css_extra=CSS,
             desc='It worked. Nobody used it.', head_extra=HEAD)
