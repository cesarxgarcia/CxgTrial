#!/usr/bin/env python3
"""Penfold case, cxg v2 (Clarus design via kit_cxg). Sources and conflicts: _work/intake.md; every screen and its verdict:
_work/screens.md. Screens: v1's 3x captures of the live page (_work/cap.py + _work/prep.py) and, new in v2, the 2024 Figma
page's 33-step map, component map and transaction screens (_work/v2/prep2.py). The 2 ID diagrams and the App Store reviews
carousel are live HTML.
Run: python3 penfold/build.py"""
import json, sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit
K.VERSION = 'v4.9'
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


# ---- the wait, drawn (his idea, 2026-12-03): the same 2 screens. Before, a clock cloud sits between signup and home for up
# to 6 days. After, home arrives at once, in a puff of smoke.
CLOUD = ('<svg class="pw-cloud" viewBox="0 0 220 130" aria-hidden="true"><g class="pw-cl">'
         '<circle cx="62" cy="78" r="38"/><circle cx="108" cy="52" r="46"/><circle cx="158" cy="76" r="38"/>'
         '<rect x="62" y="70" width="96" height="46" rx="10"/></g>'
         '<circle class="pw-face" cx="110" cy="80" r="24"/><path class="pw-hand" d="M110 66v14l10 7"/></svg>')
PUFFS = [(-14,212,22),(8,226,26),(36,232,24),(64,232,25),(92,226,26),(114,210,22),(-20,182,18),(120,180,18),
         (-16,148,14),(118,144,14),(-12,112,10),(114,108,10),(-10,74,7),(112,70,7),(-16,40,5),(118,36,5),(-20,14,3),(122,10,3)]
SMOKE = ('<svg class="pw-smoke" viewBox="-40 -20 180 270" preserveAspectRatio="none" aria-hidden="true">'
         + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in PUFFS) + '</svg>')
def pw_phone(name, alt, cap, extra='', cls=''):
    return f'<figure class="pw-ph {cls}"><div class="pw-scr">{extra}{s(name, alt)}</div><figcaption>{cap}</figcaption></figure>'
WAIT = ('<div class="cs-panel pf-wait">'
        '<div class="pw-row"><p class="pw-l">Before</p><div class="pw-flow">'
        + pw_phone('shipped-1', 'Signup: email and password', 'Signup ends')
        + '<div class="pw-gap"><span class="pw-line"></span></div>'
        + '<figure class="pw-ph pw-wait">' + CLOUD + '<div class="pw-scr">' + s('complete-3', 'Onboarding complete: your pension is being created, our partners may take up to 6 days') + '</div><figcaption><b class="pw-days">Up to 6 days</b></figcaption></figure>'
        + '<div class="pw-gap"><span class="pw-line"></span></div>'
        + pw_phone('shipped-5', 'The dashboard: the pension, with the next payment set', 'The pension')
        + '</div></div>'
        '<div class="pw-row"><p class="pw-l">After</p><div class="pw-flow">'
        + pw_phone('shipped-1', 'Signup: email and password', 'Signup ends')
        + '<div class="pw-gap pw-now"><span class="pw-line"></span></div>'
        + pw_phone('shipped-5', 'The dashboard: the pension, there at once', 'The pension', SMOKE + '<b class="pw-inst">Instant!</b>', 'pw-puff')
        + '</div></div></div>')

# ---- 1. live in 7 days
body += kit.section(
    kit.block('The first version had 7 days and one bar: shippable.',
              'Penfold set out to give a pension to people who had none, the self-employed above all. I joined as first hire: a '
              'proof of concept, no customers, and a funding round that needed a live product in 7 days.',
              'I knew nothing about pensions, so the proof of concept taught me. Day 1, I read its code. Day 4, it went to our '
              'developer. Day 7, we were live, and the first customers came that week.',
              'The code depended on the order of its questions, so I kept that order. It shipped clunky: 10 pages, 33 steps, over '
              '15 minutes. It was enough. A slow drip of customers proved the model, and the round closed.'))

# ---- the 2 onboardings, as cover flow: the same time for each, so the modular one flips slower and counts lower
A_STEPS = [6, 2, 1, 7, 5, 4, 4, 2, 1, 1]      # steps per page of the first flow (the live page's data-steps): 33 in all
A_ALT = ['The 3 things to know about pensions', 'Sign up: name, phone, email and password', 'Know the amount, or get help',
         'The savings calculator', 'Plan, risk level and risks', 'The full sign-up form', 'Documents to agree to',
         'Monthly payment: amount and day', 'Standing order details', 'Done']
B_ALT = ['Module 1: how much to save', 'Module 2: how to invest it', 'Module 3: personal details', 'Module 4: the Direct Debit', 'Done']
def flow_lane(key, label, n, alts, steps=None):
    cards = ''.join(f'<figure class="cf-card"><img src="img/onb-{key}-{i+1:02d}.webp" alt="{kit.esc(a)}" loading="lazy" '
                    f'width="{SZ[f"onb-{key}-{i+1:02d}"][0]}" height="{SZ[f"onb-{key}-{i+1:02d}"][1]}"></figure>'
                    for i, a in enumerate(alts))
    cum = ','.join(str(sum(steps[:i + 1])) for i in range(n)) if steps else ''
    cnt = (f'<span><b class="cf-n" data-of="{n}">01</b> of {n} pages</span>'
           + (f'<span><b class="cf-s" data-cum="{cum}">{steps[0]:02d}</b> of {sum(steps)} steps</span>' if steps else ''))
    return (f'<div class="cf-lane" data-n="{n}"><p class="cf-l">{label}</p><div class="cf-stage">{cards}</div>'
            f'<p class="cf-count">{cnt}</p></div>')
FLOW = ('<div class="cs-panel pf-flow" aria-label="The first onboarding, 10 pages and 33 steps, against the modular one, 5 pages">'
        + flow_lane('a', 'The first version', 10, A_ALT, A_STEPS) + flow_lane('b', 'Modules', 5, B_ALT) + '</div>')

# ---- 2. all or nothing
body += kit.section(
    kit.block('Onboarding was all or nothing, so I split the account from the&nbsp;pension.',
              'Then I cut steps and put related questions together: your name with your address, the amount with the account it '
              'came from. A small gain.',
              'The bigger leak was the shape. We asked for things people didn’t have on them, so they left. Most never came back, '
              'and those who did wouldn’t start again from step 1.',
              'Modules were the fix, but onboarding had to end in a pension, and a pension needed every answer. So I worked with our '
              'developer to split the two. An email and a password opened the account, and the rest came in modules you could '
              'finish whenever it suited you: how much to save, how to invest it, then your personal details. 10 pages became 5. '
              'Finish them, and you had a pension. Almost.'),
    FLOW)

# ---- 3. the email
body += kit.section(
    kit.block('Modules and mobile tripled signups. Their email let me ask the rest&nbsp;why.',
              'More people started, more finished, and more came back to finish. Mobile came next, with one developer. Drawing the '
              'mobile views, I found most components were the same as on desktop, give or take spacing, size, or a part shown or '
              'hidden. So I made mobile the source that fed desktop: one set of components, built once. It halved the engineering load '
              'and let us ship daily. Then I suggested we become an app too, because people see an app very differently from a '
              'website. We wrapped the site and published it, and by April 2020 Penfold was in both app stores, still one set of '
              'components. Modules and mobile together tripled signups, from about 30 to 100 a month.',
              'Every morning I watched a few users’ sessions in FullStory, and every Friday I went through the week’s top tickets with '
              'Customer Support. An account that started with an email also meant I could reach the people who stopped: a referral bonus waiting if '
              'they finished, and paid interviews to ask why they hadn’t. They told me 2 things. Onboarding had to be done in one go: '
              'leave, and you started over. And finishing didn’t give you a pension: that took days. Modules had fixed the first.'),
    kit.panel(kit.fig([
        (s('duo-dashboard', 'The Penfold dashboard on desktop and on mobile: the yearly goal ring, fund, next payment, Combine, '
           'Top up and Referral'),
         '<b>One set of components.</b> The same dashboard on desktop and on mobile.'),
    ], 'cs-1 pf-duo')),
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
       'The fund took 5 business days to invest a first payment, so the money waited for the real IDs, not the saver.'),
    WAIT)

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
    ], 'We were already redesigning the website, so I rewrote it, and the ads, around Combine.'))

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
        ('wall-06', 'Combine: success, with Combine another and Dismiss', '<b>Combine another.</b> The next pot, without starting over.'),
    ], 'cs-4'))


# the climb, the Confirmo way: signups a month at each move (SETTLED: 30 → 100 → 600; timeline SETTLED 2026-09-29)
# Time runs from June 2019 (0) to the end of May 2020 (12), in months. Rates are the record's: about 30 a month in week 1, about
# 100 from week 2 (modules and mobile), about 600 from month 6 (the new target and Combine). Year one: 3,000 savers, £4M.
VMAX = 900
def X(m): return round(m / 12 * 100, 2)
def Y(v): return round(v / VMAX * 100, 2)
STEP = [(0, 30), (0.25, 100), (6, 600), (12, 600)]
def sx(m): return m / 12 * 1200
def sy(v): return 600 - v / VMAX * 600
_d = f'M0,{sy(30)}H{sx(0.25)}V{sy(100)}H{sx(6)}V{sy(600)}H1200'
CL_SVG = (f'<svg class="pc-svg" viewBox="0 0 1200 600" preserveAspectRatio="none" aria-hidden="true">'
          f'<defs><linearGradient id="pcg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5081" stop-opacity=".55"/>'
          f'<stop offset="1" stop-color="#ff5081" stop-opacity=".04"/></linearGradient></defs>'
          f'<path class="pc-area" d="{_d}V600H0Z" fill="url(#pcg)"/><path class="pc-line" d="{_d}" vector-effect="non-scaling-stroke"/></svg>')
MOVES = [  # (month, value, label line 1, line 2, placement)
    (0, 30, 'Week 1', 'Live, at ~30', 'u3'),
    (0.25, 100, 'Week 2', 'Modules and mobile', 'u1'),
    (2, 100, 'Month 2', 'Provisional IDs', 'u2'),
    (6, 600, 'Month 6', 'The new target, and Combine', 'l'),
    (10, 600, 'April 2020', 'In both app stores', 'u1'),
]
def mv(n, m, v, a, b, cls):
    return (f'<div class="pc-m {cls}" style="left:{X(m)}%;bottom:{Y(v)}%"><i>{n}</i>'
            f'<p><b>{a}</b>{b}</p></div>')
RATES = [(3.4, 100, '~100'), (8, 600, '~600')]
TICKS = [(0, 'Jun 2019'), (3, 'Sep'), (6, 'Dec'), (9, 'Mar'), (12, 'May 2020')]
CLIMB = ('<div class="pf-climb" role="img" aria-label="New signups a month, approximate, June 2019 to May 2020. Week 1, live: about 30. '
         'Week 2, modules and mobile: about 100. Month 2, provisional IDs: still about 100. Month 6, the new target and Combine: '
         'about 600. April 2020: in both app stores. Year one: 3,000 savers and £4M under management.">'
         '<p class="pc-end"><span>Year one</span>3,000 savers<br>£4M under management</p>'
         '<div class="pc-plot">' + CL_SVG
         + ''.join(f'<span class="pc-v" style="left:{X(m)}%;bottom:{Y(v)}%">{t}</span>' for m, v, t in RATES)
         + ''.join(mv(n + 1, *x) for n, x in enumerate(MOVES)) + '</div>'
         '<div class="pc-x">' + ''.join(f'<span style="left:{X(m)}%">{t}</span>' for m, t in TICKS) + '</div>'
         '<ol class="pc-leg">' + ''.join(f'<li><b>{a}</b> {b}</li>' for m, v, a, b, c in MOVES) + '</ol>'
         '<p class="pf-ckey">New signups a month, approximate</p></div>')

# ---- the close: the result, and the users' own words
QUOTES = [('“Setting up my pension with Penfold took me 5mins.”', 'Bobby, 14 May 2020'),
          ('“I’ve put off sorting out my pension for AGES as I always assumed it would be annoying and complicated.”', 'Kim, 13 May 2020'),
          ('“I’m a self-employed wedding photographer so I didn’t feel like I fit in properly with other providers.”', 'Cara, 14 May 2020')]
reviews = ('<div class="pf-voices"><p class="pf-qhead">App Store, April to June 2020 · 12 reviews, all five stars</p><div class="pf-qs">'
           + ''.join(f'<blockquote><p class="pf-q">{q}</p><p class="pf-who">{w}</p></blockquote>' for q, w in QUOTES) + '</div></div>')
body += kit.section(
    kit.block('We built it for people who didn’t care. The ones who did found it&nbsp;ready.',
              'Onboarding you could finish in parts, one set of components, a pension the moment signup ended: all of it was built '
              'while few were coming. It was ready when they came, and they brought their pensions with them.',
              'The moves that mattered most had no pixels: provisional IDs, the new target, one set of components for every '
              'platform, the app. Each one was my call.'),
    kit.panel(CLIMB, cls='pf-bare'),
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
/* the wait, drawn: 2 rows of the same 2 screens */
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .pf-wait{--pw-puff:#fff;--pw-op:.13}}
:root[data-theme="dark"] .pf-wait{--pw-puff:#fff;--pw-op:.13}
.cs-panel.pf-wait{--pw-puff:#fff;display:grid;gap:clamp(40px,6vw,88px);padding:clamp(28px,5vw,72px) clamp(16px,5vw,72px)}
.pw-row{display:grid;grid-template-columns:90px 1fr;align-items:center;gap:16px}
.pw-l{font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.pw-flow{display:grid;grid-template-columns:minmax(0,200px) minmax(28px,1fr) minmax(0,200px) minmax(28px,1fr) minmax(0,200px);align-items:start;max-width:900px;margin-right:clamp(0px,6vw,90px)}
.pw-now{grid-column:span 3}
.pw-flow>.pw-gap{align-self:stretch}
.pw-ph{position:relative;margin:0}
.pw-scr{position:relative}
.pw-ph img{position:relative;z-index:1}
.pw-ph figcaption{position:relative;z-index:1;margin-top:12px;text-align:center;font-size:14px;color:var(--body)}
.pw-gap{position:relative;min-height:60px}
.pw-gap .pw-line{position:absolute;top:50%;height:0;border-top:2px dashed color-mix(in srgb,var(--ink) 30%,transparent)}
.pw-gap .pw-line{left:0;right:0;top:calc(50% - 18px)}
.pw-now .pw-line{left:0!important;right:0!important;border-top-style:solid;border-color:var(--tint,#ff5081)}
.pw-cloud{position:absolute;z-index:3;left:50%;top:0;transform:translate(-50%,-46%);width:clamp(96px,11vw,150px);height:auto}
.pw-cl{fill:var(--pw-puff);opacity:var(--pw-op,1)}
.pw-wait .pw-cl{fill:color-mix(in srgb,var(--pw-puff) calc(var(--pw-op,1) * 100%),var(--bg));opacity:1}
.pw-face{fill:var(--bg);stroke:var(--ink);stroke-width:3}
.pw-hand{fill:none;stroke:var(--ink);stroke-width:3;stroke-linecap:round;stroke-linejoin:round}
.pw-days{font:600 clamp(12px,1.2vw,14px)/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink)}
.pw-smoke{position:absolute;z-index:0;left:-40%;top:-9.26%;width:180%;height:125%;fill:var(--pw-puff);opacity:var(--pw-op,1)}
.pw-inst{position:absolute;z-index:2;top:-8%;right:-34%;transform:rotate(-8deg);font:400 clamp(26px,3.2vw,44px)/1 "Instrument Serif",Georgia,serif;color:#ff5081}
@media (max-width:600px){
  .pw-row{grid-template-columns:1fr;gap:12px}
  .pw-flow{grid-template-columns:minmax(0,1fr) 14px minmax(0,1fr) 14px minmax(0,1fr)}
  .pw-cloud{width:64px}.pw-days{font-size:11px;text-align:center}
  .pw-inst{right:-8%;top:-8%}
  .pw-ph figcaption{font-size:11px}
}
/* the climb, all of year one: the Confirmo chart look on a time axis (gridlines every 100 that fade at the edges, a baseline,
   quiet mono labels), the moves as dots on the line, year one as the finish */
.pf-climb{--acc:#ff5081;--H:clamp(230px,30vw,400px);position:relative;max-width:1000px;margin:0 auto;padding-top:clamp(8px,2vw,24px)}
.pc-plot{position:relative;height:var(--H)}
.pc-plot::before{content:"";position:absolute;left:-4%;right:-4%;top:0;bottom:0;pointer-events:none;
  background:repeating-linear-gradient(to top,transparent 0 calc(var(--H) * 100 / 900 - 1px),color-mix(in srgb,var(--ink) 8%,transparent) calc(var(--H) * 100 / 900 - 1px) calc(var(--H) * 100 / 900));
  -webkit-mask-image:linear-gradient(to right,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(to right,transparent,#000 6%,#000 94%,transparent)}
.pc-plot::after{content:"";position:absolute;left:-7%;right:-7%;bottom:0;height:1px;background:color-mix(in srgb,var(--ink) 45%,transparent);
  -webkit-mask-image:linear-gradient(to right,transparent,#000 6%,#000 94%,transparent);mask-image:linear-gradient(to right,transparent,#000 6%,#000 94%,transparent)}
.pc-svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.pc-line{fill:none;stroke:var(--acc);stroke-width:2.5;stroke-linejoin:round}
.pc-v{position:absolute;transform:translate(-50%,-10px);font:600 clamp(12px,1.3vw,15px)/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink);white-space:nowrap}
.pc-m{position:absolute;width:0;height:0;z-index:2}
.pc-m i{position:absolute;left:-6px;top:-6px;width:12px;height:12px;border-radius:50%;background:var(--bg);border:2.5px solid var(--acc);box-sizing:border-box;font-size:0;font-style:normal}
.pc-m p{position:absolute;white-space:nowrap;font:500 12px/1.35 "IBM Plex Mono",ui-monospace,monospace;color:var(--body)}
.pc-m p b{display:block;font-weight:600;color:var(--ink)}
.pc-m p::before{content:"";position:absolute;background:color-mix(in srgb,var(--ink) 30%,transparent)}
.pc-m.u1 p{left:-6px;bottom:22px}.pc-m.u1 p::before{left:5px;top:100%;width:1px;height:14px}
.pc-m.u2 p{left:-6px;bottom:82px}.pc-m.u2 p::before{left:5px;top:100%;width:1px;height:74px}
.pc-m.u3 p{left:-6px;bottom:calc(var(--H) * 70 / 900 + 64px)}.pc-m.u3 p::before{left:5px;top:100%;width:1px;height:calc(var(--H) * 70 / 900 + 56px)}
.pc-leg{display:none}
.pc-m.l p{right:16px;top:calc(var(--H) * .22);text-align:right}
.pc-x{position:relative;height:28px;margin-top:10px}
.pc-x span{position:absolute;transform:translateX(-50%);font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft);white-space:nowrap}
.pc-x span:first-child{transform:none}.pc-x span:last-child{transform:translateX(-100%)}
.pc-end{text-align:right;margin-bottom:clamp(-60px,-4vw,-24px);position:relative;z-index:3;font:600 clamp(26px,3.6vw,48px)/1.05 "Inter Tight",Inter,sans-serif;letter-spacing:-.02em;color:var(--ink)}
.pc-end span{display:block;margin-bottom:10px;font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;letter-spacing:0;color:var(--soft)}
.pf-ckey{text-align:center;margin-top:clamp(18px,2.5vw,32px);font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.cs-panel.pf-bare{background:transparent;padding:clamp(24px,4vw,56px) 0 0}
@media (max-width:600px){
  .pc-x span{font-size:10px}
  .pc-m p{display:none}
  .pc-m i{left:-9px;top:-9px;width:18px;height:18px;display:grid;place-items:center;font:600 10px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink)}
  .pc-leg{display:grid;gap:6px;margin:18px 0 0;padding:0;list-style:none;counter-reset:l;font:500 12px/1.35 "IBM Plex Mono",ui-monospace,monospace;color:var(--body)}
  .pc-leg li{counter-increment:l}.pc-leg li::before{content:counter(l) "  ";font-weight:600;color:var(--acc)}
  .pc-leg b{color:var(--ink)}
  .pc-end{font-size:24px;margin-bottom:-8px}
  .pc-plot::after{left:-18px;right:-18px}
}
/* the 2 onboardings as cover flow: one lane plays while the other waits in grey */
.cs-panel.pf-flow{display:grid;gap:clamp(28px,4vw,56px);padding:clamp(28px,5vw,64px) 0;overflow:hidden}
.cf-lane{--cw:clamp(150px,22vw,290px);--gap:clamp(18px,2.6vw,34px);transition:opacity .5s,filter .5s}
.cf-lane.wait{opacity:.32;filter:grayscale(1)}
.cf-l{font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft);text-align:center;margin-bottom:clamp(14px,2vw,24px)}
.cf-stage{position:relative;height:calc(var(--cw) * 1.12);perspective:1100px;transform-style:preserve-3d}
.cf-card{position:absolute;left:50%;top:0;width:var(--cw);aspect-ratio:1/1.12;margin:0 0 0 calc(var(--cw) / -2);border-radius:10px;overflow:hidden;
  background:#fff;box-shadow:0 1px 2px rgba(16,21,25,.08),0 8px 24px rgba(16,21,25,.08);transition:transform .7s cubic-bezier(.3,.7,.2,1);backface-visibility:hidden}
.cf-card img{display:block;width:100%;height:auto}
.cf-count{display:flex;justify-content:center;gap:clamp(18px,3vw,40px);margin-top:clamp(16px,2.2vw,28px);font:500 13px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--body)}
.cf-count b{font:600 clamp(22px,2.4vw,32px)/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink);margin-right:6px;font-variant-numeric:tabular-nums}
.pf-duo figure{max-width:900px;margin-inline:auto}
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
TAIL = """<script>
(function(){
  var lanes=[].slice.call(document.querySelectorAll('.pf-flow .cf-lane')); if(!lanes.length) return;
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches, T=8000, HOLD=1800;
  function pad(n){return (n<10?'0':'')+n}
  function show(l,i){
    var cards=l.querySelectorAll('.cf-card'), cw=cards[0].offsetWidth, g=parseFloat(getComputedStyle(l).getPropertyValue('--gap'))||24;
    for(var k=0;k<cards.length;k++){var d=k-i, a=Math.abs(d), x=d===0?0:Math.sign(d)*(cw*.62+(a-1)*g);
      cards[k].style.transform=d===0?'translateZ(0)':'translateX('+x+'px) translateZ('+(-cw*.55)+'px) rotateY('+(-Math.sign(d)*58)+'deg)';
      cards[k].style.zIndex=100-a}
    var n=l.querySelector('.cf-n'); if(n) n.textContent=pad(i+1);
    var s=l.querySelector('.cf-s'); if(s) s.textContent=pad(+s.dataset.cum.split(',')[i]);
  }
  lanes.forEach(function(l){show(l,0)});
  if(still){lanes.forEach(function(l){show(l,+l.dataset.n-1)}); return}
  var cur=0, timer=null, on=false;
  function play(li){
    var l=lanes[li], n=+l.dataset.n, i=0, dt=T/n;
    lanes.forEach(function(o,j){o.classList.toggle('wait',j!==li)}); show(l,0);
    l.querySelectorAll('.cf-card').forEach(function(c){c.style.transitionDuration=Math.min(1.2,dt/1000*.75)+'s'});
    timer=setInterval(function(){ i++; if(i<n){show(l,i);return}
      clearInterval(timer); timer=setTimeout(function(){play((li+1)%lanes.length)},HOLD)},dt);
  }
  new IntersectionObserver(function(es){es.forEach(function(e){
    if(e.isIntersecting&&!on){on=true;play(cur)}
  })},{threshold:.35}).observe(document.querySelector('.pf-flow'));
  addEventListener('resize',function(){lanes.forEach(function(l){var n=l.querySelector('.cf-n');show(l,n?+n.textContent-1:0)})});
})();
</script>"""
HEAD = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">'
K.write_case('penfold', 'Penfold · Cesar Garcia', body, tint=TINT, css_extra=CSS, tail_extra=TAIL, head_extra=HEAD,
             desc='Pensions took days. I made ours instant. Then I found who wanted one.')
