#!/usr/bin/env python3
"""Penfold case, cxg v2 (Clarus design via kit_cxg). Sources and conflicts: _work/intake.md; every screen and its verdict:
_work/screens.md. Screens: v1's 3x captures of the live page (_work/cap.py + _work/prep.py) and, new in v2, the 2024 Figma
page's 33-step map, component map and transaction screens (_work/v2/prep2.py). The 2 ID diagrams and the App Store reviews
carousel are live HTML.
Run: python3 penfold/build.py"""
import json, sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit
K.VERSION = 'v4.5'
SZ = json.load(open('/Users/cgair/Claude/CxgCases/penfold/_work/sizes.json'))

def s(name, alt, maxw=None):
    w, h = SZ[name]; return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def duo(name, alt, cls='', small=None):
    """a picture with a light and a dark version (white paper in light, black paper in dark); small = a detail of it for phones"""
    w, h = SZ[name + '-lt']; src = ''
    if small:
        sw, sh = SZ[small + '-lt']
        src = (f'<source media="(max-width:600px) and (prefers-color-scheme: dark)" srcset="img/{small}-dk.webp" width="{sw}" height="{sh}">'
               f'<source media="(max-width:600px)" srcset="img/{small}-lt.webp" width="{sw}" height="{sh}">')
    return (f'<picture>{src}<source media="(prefers-color-scheme: dark)" srcset="img/{name}-dk.webp" width="{w}" height="{h}">'
            f'<img class="cs-shot pf-flat {cls}" src="img/{name}-lt.webp" alt="{kit.esc(alt)}" loading="lazy" width="{w}" height="{h}"></picture>')
def pic(name, alt, small):
    """a wide picture that becomes a readable detail on a phone"""
    sw, sh = SZ[small]
    return f'<picture><source media="(max-width:600px)" srcset="img/{small}.webp" width="{sw}" height="{sh}">' + s(name, alt) + '</picture>'
def row(names, cls, alts):
    """screens with no captions (the hero)"""
    return f'<div class="cs-row {cls}">' + ''.join(f'<figure>{s(n, a)}</figure>' for n, a in zip(names, alts)) + '</div>'

# ---- top
body = K.top(
    'Pensions took days.<br>I made ours instant.<br>Then I found who wanted one.',
    'Penfold is a UK pension you open on your phone or computer. I joined as first hire and took it live in 7 days. Creating '
    'a pension took 3 partners and up to 6 days, so I sent them provisional IDs all at once: it existed the moment signup ended, '
    'and fewer than 1 in 10 left without paying in. Then I moved our target to people who already had a pension, and rebuilt the '
    'website and Combine around them. Signups grew from about 100 to 600 a month, and year one closed at 3,000 savers and £4M under management.',
    [('Role', 'Founding Designer'), ('Years', '2019–20'), ('Product', 'Pension app'),
     ('Market', 'B2C, private pensions'), ('Platform', 'Responsive web')])
body += kit.panel(row(['hero-1', 'hero-2', 'tx-2'], 'cs-3 pf-hero', [
    'Penfold dashboard: the yearly goal ring, with contributions paused',
    'Penfold saving: monthly amount, payment day, growth chart and debit details',
    'Penfold transactions: payments in, tax bonuses, a combined pension and referrals'])) + '\n'

# ---- the moment: a section whose proof is a decision, not a screen (reusable: copy moment() and its CSS into any case)
def moment(idea, rows, note='', head=('Before', 'After')):
    """idea: the move in one line (display serif). rows: (name, before, after), read row by row. note: one line under it."""
    tr = ''.join(f'<div class="mo-r" role="row"><span class="mo-k" role="rowheader">{k}</span>'
                 f'<span class="mo-b" role="cell">{b}</span><span class="mo-a" role="cell">{a}</span></div>' for k, b, a in rows)
    return (f'<div class="cs-panel mo"><p class="mo-idea">{idea}</p>'
            f'<div class="mo-t" role="table" aria-label="{kit.esc(head[0])} and {kit.esc(head[1])}">'
            f'<div class="mo-r mo-h" role="row"><span role="columnheader"></span><span role="columnheader">{head[0]}</span>'
            f'<span role="columnheader">{head[1]}</span></div>{tr}</div>'
            + (f'<p class="mo-note">{note}</p>' if note else '') + '</div>')
def phones(items, cls='cs-3'):
    return kit.panel(kit.fig([(s(n, a), c) for n, a, c in items], cls))

# ---- the design system: a sample board of the real components, exported from the Penfold Figma file (_work/ds/prep_ds.py)
def dsi(i, alt, k=1.4):
    """one component at k times its size in the product (the export is 3 to 6 times that)"""
    w, h, sc = SZ[f'ds-{i:02d}']
    return (f'<img class="ds-i" src="img/ds-{i:02d}.webp" alt="{kit.esc(alt)}" loading="lazy" width="{w}" height="{h}" '
            f'style="width:{round(w / sc * k)}px">')
def dsg(label, *items, cls=''):
    return f'<div class="ds-g {cls}"><p class="ds-l">{label}</p><div class="ds-row">' + ''.join(items) + '</div></div>'
DS = ('<div class="cs-panel ds">'
      + dsg('Buttons', dsi(0, 'Primary button: Nominate'), dsi(2, 'Secondary button: Level 1'), dsi(1, 'Disabled button: Combine'),
            dsi(3, 'Disabled button: Request'), dsi(4, 'Module button with its label: Growth profile, Basic 1'),
            dsi(5, 'Round module button with a shadow', 1.0), dsi(12, 'Round help button', 1.0), dsi(6, 'Menu button'), dsi(7, 'Back button'), cls='ds-btn')
      + dsg('Fields and controls', dsi(8, 'Dropdown field: Legal guardian'), dsi(9, 'Text field, filled: John Smith'),
            dsi(10, 'Text field, empty, with a placeholder'), dsi(13, 'Checkbox, ticked'), dsi(14, 'Info icon'), dsi(15, 'Success tick'))
      + dsg('Icons: actions, and transaction types on and off', *[dsi(i, a, 1.0) for i, a in [
            (16, 'Combine'), (17, 'Top up'), (18, 'Share')]], *[dsi(i, a) for i, a in [
            (19, 'Paid in'), (20, 'Tax bonus'), (21, 'Combine'), (22, 'Referral'),
            (23, 'Paid in, off'), (24, 'Tax bonus, off'), (25, 'Combine, off'), (26, 'Referral, off')]])
      + '<div class="ds-split">'
      + dsg('Transaction line: 4 types, a total and a filter', *[dsi(i, a, 1.2) for i, a in [
            (28, 'Paid in, completed, £2,001'), (29, 'Tax bonus, completed, £46'), (30, 'Combine from Funding Circle, completed, £5,123'),
            (31, 'Referral from John Smith, completed, £30'), (32, 'Total, yearly, £23,392'), (33, 'Filter row: the 4 types, off')]], cls='ds-col')
      + dsg('Goal ring', dsi(27, 'Donut: paid in £1,350 of a yearly goal of £1,600, Jul 2019 to Apr 2020', 1.2), cls='ds-col')
      + '</div>'
      + dsg('Transaction line: states, and opened', *[dsi(i, a, 1.1) for i, a in [
            (34, 'Paid in, expected 01-02-2020'), (35, 'Combine, needs action'), (37, 'Combine, processing'), (36, 'Referral, expired')]],
            '<span class="ds-br"></span>', *[dsi(i, a, 1.2) for i, a in [
            (38, 'Paid in, opened: payment details and fund'), (39, 'Combine, opened: request details'),
            (40, 'Referral, opened and expired, with Refer again')]], cls='ds-top')
      + dsg('One header, mobile and desktop', dsi(41, 'Module header on mobile: Back, Beneficiary', 1.0),
            dsi(42, 'The same module header on desktop: logo, Beneficiary, Back', 1.0), cls='ds-wide')
      + dsg('Navigation', dsi(43, 'Mobile dashboard bar: pot, gain or loss, menu', 1.0), dsi(44, 'Menu row: Transactions', 1.4))
      + '</div>')

# ---- 1. live in 7 days
body += kit.section(
    kit.block('The first version had 7 days and one bar: shippable.',
              'Penfold set out to give a pension to the people who had none, the self-employed above all. I joined as first hire. '
              'They had a proof of concept, no customers, and a funding round that needed a live product in 7 days. I knew nothing '
              'about pensions. Day 1, I read the proof of concept’s code and sketched. Day 4, it went to our developer.',
              'The code depended on the order of its questions, so I kept that order rather than ask for a rewrite on the same deadline. '
              'It shipped clunky: 10 pages, 33 steps, over 15 minutes to sign up. It was enough. A slow drip of customers proved '
              'the model, and the round closed.'),
    kit.panel(kit.fig([
        (duo('sketches', 'Day-one sketches: notes, a 3D pot, dashboard layouts, the donut and the transaction rows'),
         'Day 1: notes and sketches for the pot, the donut and the transaction view.'),
        (s('first-onboarding', 'The first onboarding, all 10 pages: the 3 things to know, sign-up, savings path and calculator, '
           'plan selection, the full sign-up form, documents, monthly payment, standing order and confirmation'),
         'The first onboarding, all 10 pages. Personal details were split over 2 of them, far apart: the 2nd and the 6th.'),
    ], 'cs-1 pf-wide')))

# ---- 2. all or nothing
body += kit.section(
    kit.block('Onboarding was all or nothing, so I split the account from the&nbsp;pension.',
              'First I cut steps and put related questions together: your name with your address, the amount with the account it came '
              'from. A small gain. The bigger leak was the shape. We asked for things people didn’t have on them, so they left, and most '
              'never came back. Those who did wouldn’t start again from step 1.',
              'Modules were the fix, but onboarding had to end in a pension, and a pension needed every answer. So I worked with our '
              'developer to split the two. An account now needed only an email and a password, and the rest came in modules you could '
              'finish whenever it suited you: how much to save, then how to invest it, then your personal details. Finish them, and you '
              'had a pension. Almost.'),
    kit.panel(kit.fig([
        (s('modular-onboarding', 'The modular onboarding: contribution, investment risk level, personal info, Direct Debit, and done'),
         'The modular onboarding: how much to save, how to invest it, then personal details and the Direct Debit.'),
    ], 'cs-1 pf-wide')))

# ---- 3. the email
body += kit.section(
    kit.block('Modules and mobile tripled signups. Their email let me ask the rest&nbsp;why.',
              'More people started, more finished, and more came back to finish. Mobile came next, with one developer. Drawing the '
              'mobile views, I found most components were the same as on desktop, give or take spacing, size, or a part shown or '
              'hidden. So I made mobile the source that fed desktop: one set of components, built once. It halved the engineering load '
              'and let us ship daily. Then I suggested we become an app too, because people see an app very differently from a '
              'website. We wrapped the site and published it, and by April 2020 Penfold was in both app stores, still one set of '
              'components. Modules and mobile together tripled signups, from about 30 to 100 a month.',
              'An account that started with an email also meant I could reach the people who stopped: a referral bonus waiting if '
              'they finished, and paid interviews to ask why they hadn’t. They told me 2 things. Onboarding had to be done in one go: '
              'leave, and you started over. And finishing didn’t give you a pension: that took days. Modules had fixed the first.'),
    kit.panel(kit.fig([
        (pic('components', 'The dashboard on mobile, desktop and mobile, every component outlined by the change it needed: '
             'green for none, blue for spacing, yellow for size, red for shown or hidden and size', 'components-sm'),
         'The dashboard from one set of components. Green: no change. Blue: spacing. Yellow: size. Red: shown or hidden, and size.'),
    ], 'cs-1 pf-wide')),
    DS,
    phones([('shipped-1', 'Sign up for free: email and password', '<b>Sign up.</b> An email and a password, nothing else.'),
            ('shipped-2', 'Welcome: 3 steps, investment fund first, 25% complete', '<b>Welcome.</b> 3 modules, 25% done.'),
            ('shipped-4', 'Welcome: personal information complete, payment details left, 75% complete',
             '<b>Back again.</b> 1 module left, 75% done.')]))

# ---- 4. the wait, and moment 1: provisional IDs
body += kit.section(
    kit.block('The biggest lever: the pension still took up to 6 days, and the moment to pay&nbsp;in&nbsp;passed.',
              'Once someone had done their part, nobody could pay in until the pension existed. Most people wanted to pay in right as '
              'they finished. 6 days later, many had forgotten about it.',
              'I tried every way around it: calling it a pot, not a pension, to get compliance to sign off; taking the money and '
              'holding it ourselves, which the rules didn’t allow; a ledger of whose money was whose. None held. So I went to where '
              'the wait was: 3 partners in a row, each waiting on an ID from the one before. Then I asked what an engineer asks: what '
              'happens if an ID is wrong? The answer: nothing, as long as it’s right before the saver retires.'),
    moment('A wrong ID cost nothing until retirement. So&nbsp;we sent them early.', [
        ('The order', 'One partner after another', 'All 3 partners at once'),
        ('The IDs', 'Each partner waits for the last one’s', 'Provisional IDs, each swapped for the real one as it arrives'),
        ('The wait', 'Up to 24 hours, then 72, then 48: 144 in all', 'Only the slowest counts: up to 72 hours'),
        ('The pension', 'Up to 6 days after signup', 'The moment signup ends'),
        ('Paying in', '6 days later, if they still remembered', 'At signup: fewer than 1 in 10 left without paying in'),
    ], 'The idea was mine. Our engineers built it in half a day, and tracked every provisional ID until its real one replaced it. '
       'The fund took 5 business days to invest a first payment, so the money waited for the real IDs, not the saver.'))

# ---- 6. moment 2: the new target
body += kit.section(
    kit.block('Signups stalled at 100 a month, so I&nbsp;went after people who already had a pension.',
              'People who signed up were paying in. Not enough people were signing up. For months we tried to teach people without a '
              'pension why they needed one: the free money from the government, and what a few pounds today grow into. We brought in '
              'a marketing expert. Nothing landed. They simply didn’t care.',
              'So I proposed the opposite: people who already had a pension, often several, with other providers. They had proven '
              'they cared, and the best way to reach someone without a pension is a friend who has one. Winning them meant beating '
              'other providers on product, and the product was ready: Combine, which moves an old pension into Penfold, had been '
              'there from the start.'),
    moment('People without a pension listen to friends who have one. So we went after the&nbsp;friends.', [
        ('Who', 'People without a pension, mostly the self-employed', 'People with a pension, often several'),
        ('What we said', 'Free money from the government', 'How simple and fast Penfold is'),
        ('The fight', 'Educating every signup first', 'Product merit, against other providers'),
        ('The way in', 'A new, empty pension', 'Combine, with a pot from day one'),
    ], 'We were already redesigning the website, so I rewrote it, and the ads, around Combine.'),
    kit.panel(kit.fig([
        (pic('web-before', 'The Penfold website before: hero “Create a new pension in minutes”, the page as a minimap with '
           'Find and combine marked 9th from the top, and the Find and combine section', 'web-before-sm'),
         '<b>Before.</b> “Create a new pension in minutes.” Find and combine, 9th from the top.'),
        (pic('web-after', 'The Penfold website redesigned: hero “Create a new pension, or Combine existing ones”, the page as a '
           'minimap with Combine old pensions marked 3rd from the top, and the Combine section', 'web-after-sm'),
         '<b>After.</b> “Create a new pension, or Combine existing ones.” Combine, 3rd from the top.'),
    ], 'cs-1 pf-wide')))

# ---- 7. Combine
body += kit.section(
    kit.block('Most new users came to move a pension, not start one. Combine became the flagship&nbsp;overnight.',
              'So I moved the focus from onboarding to Combine, and every change shipped the moment it was ready, some days more '
              'than once. I hated the first two versions, but each beat what we had, '
              'and together they carried hundreds of requests.',
              'The form asked for the old provider’s postal address. Nobody knows that, so I compiled every provider’s address '
              'myself, and the question became a dropdown. Signups grew from about 100 to 600 a month, and each one arrived with '
              'a pot.'),
    phones([
        ('combine-1', 'Combine, first version: employer, provider, policy number and amount, all optional',
         '<b>Bare minimum.</b> There from the start, barely touched for months.'),
        ('combine-3', 'Combine: provider picked from a dropdown, no address',
         '<b>Address gone.</b> Pick the provider from a list.'),
        ('combine-5', 'Combine: employer, provider, scheme number and amount, with help buttons',
         '<b>Employer back.</b> People named each pot as they combined several.'),
    ], 'cs-3'))

# ---- the close: the result, and the users' own words
QUOTES = [('“Setting up my pension with Penfold took me 5mins.”', 'Bobby, 14 May 2020'),
          ('“I’ve put off sorting out my pension for AGES as I always assumed it would be annoying and complicated.”', 'Kim, 13 May 2020'),
          ('“I’m a self-employed wedding photographer so I didn’t feel like I fit in properly with other providers.”', 'Cara, 14 May 2020')]
reviews = ('<div class="pf-voices"><p class="pf-qhead">App Store, April to June 2020 · 12 reviews, all five stars</p><div class="pf-qs">'
           + ''.join(f'<blockquote><p class="pf-q">{q}</p><p class="pf-who">{w}</p></blockquote>' for q, w in QUOTES) + '</div></div>')
body += kit.section(
    kit.block('We built it for people who didn’t care. The ones who did found it&nbsp;ready.',
              'A dozen customers in week one became 3,000 savers, and £4M under management, by the end of year one.',
              'Onboarding you could finish in parts, one set of components, a pension the moment signup ended: all of it was built '
              'while few were coming. It was ready when they came, and they brought their pensions with them.',
              'The moves that mattered most had no pixels: provisional IDs, the new target, one set of components for every '
              'platform, the app. Each one was my call.'),
    reviews, cls='cs-last')


TINT = '#ff5081'      # Penfold's pink: its buttons (Sign up, Save, Combine, Create account) and the yearly-goal ring
CSS = """
.pf-hero{max-width:900px}
.cs-5{grid-template-columns:repeat(5,1fr)}
.pf-two{grid-template-columns:repeat(2,1fr);max-width:680px}
.cs-row figcaption b,.cs-3 figcaption b{margin-right:0}
.pf-wide figcaption{max-width:60ch}
.pf-wide figure+figure{margin-top:clamp(24px,4vw,56px)}
.pf-tight{margin-top:16px}
/* paper pictures (sketches, the Estimate montage): no shadow; white paper sinks into the panel in light, black in dark */
.cs-shot.pf-flat{filter:none;mix-blend-mode:multiply}
@media (prefers-color-scheme:dark){.cs-shot.pf-flat{mix-blend-mode:screen}}
/* App Store reviews: 3, static */
.pf-voices{margin-top:clamp(40px,5vw,72px);border-top:1px solid var(--rule);padding-top:20px}
.pf-qhead{font-size:14px;color:var(--soft)}
.pf-qs{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(24px,3vw,48px);margin-top:clamp(20px,2.5vw,32px)}
.pf-q{font:600 clamp(20px,1.9vw,26px)/1.25 "Inter Tight",Inter,sans-serif;letter-spacing:-.01em;color:var(--ink);text-wrap:pretty}
.pf-who{margin-top:12px;font-size:15px;color:var(--body)}
@media (max-width:760px){.pf-qs{grid-template-columns:1fr}}
/* the moment: a decision with no screen. The idea in the page's only serif, then before and after, row by row */
.cs-panel.mo{padding:clamp(36px,6.5vw,96px) clamp(20px,6vw,88px)}
.mo-idea{font:400 clamp(34px,4.9vw,66px)/1.04 "Instrument Serif",Georgia,serif;letter-spacing:-.01em;color:var(--ink);max-width:19ch;text-wrap:balance}
.mo-t{margin-top:clamp(36px,5.5vw,72px)}
.mo-r{display:grid;grid-template-columns:minmax(96px,.55fr) 1fr 1fr;gap:6px clamp(16px,3vw,40px);padding:16px 0;border-top:1px solid var(--rule);font-size:16px;line-height:1.45}
.mo-r.mo-h{border-top:0;padding:0 0 10px;font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-k{font:500 12px/1.9 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-b{color:var(--soft)}
.mo-a{color:var(--ink);font-weight:600}
.mo-note{margin-top:clamp(20px,2.5vw,32px);padding-top:16px;border-top:1px solid var(--rule);font-size:15px;line-height:1.5;color:var(--body);max-width:60ch}
@media (max-width:600px){
  .mo-r{grid-template-columns:1fr 1fr}
  .mo-r .mo-k{grid-column:1/-1}
  .mo-r.mo-h span:first-child{display:none}
}
/* the design-system board: real components on the product's white, in light and dark */
.cs-panel.ds{background:#fff;color:#1d3557;padding:clamp(24px,4.5vw,64px);display:grid;gap:clamp(28px,3.5vw,48px)}
.ds-l{font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:#7a8597;margin:0 0 14px}
.ds-row{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px}
.ds-i{display:block;height:auto;max-width:100%;filter:none;box-shadow:none}
.ds-split{display:grid;grid-template-columns:auto auto;gap:clamp(28px,4vw,64px);justify-content:start}
.ds-col .ds-row{flex-direction:column;align-items:flex-start;gap:10px}
.ds-wide .ds-row{flex-direction:column;align-items:flex-start}
.ds-top .ds-row{align-items:flex-start}
.ds-br{flex-basis:100%;height:0}
@media (max-width:760px){.ds-split{grid-template-columns:1fr}}
@media (max-width:600px){
  .ds-row{gap:12px 14px}
  .ds-btn .ds-i{max-width:44%}
  .ds-top .ds-i:nth-child(n+6):not(:last-child){display:none}
}
/* the closing line */
.pf-close p{font:600 clamp(38px,6.4vw,88px)/1.03 "Inter Tight",Inter,sans-serif;letter-spacing:-.022em;color:var(--ink)}
@media (max-width:860px){
  .cs-5{grid-template-columns:repeat(3,1fr)}
}
@media (max-width:600px){
  .cs-5,.cs-4{gap:12px}
  .cs-4 figcaption{font-size:13px}
  .pf-combine{grid-template-columns:repeat(2,1fr)}
  .cs-5 figcaption{font-size:12px}
  .cs-2{grid-template-columns:1fr}
}
"""
TAIL = ''
HEAD = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">'
K.write_case('penfold', 'Penfold · Cesar Garcia', body, tint=TINT, css_extra=CSS, tail_extra=TAIL, head_extra=HEAD,
             desc='Pensions took days. I made ours instant. Then I found who wanted one.')
