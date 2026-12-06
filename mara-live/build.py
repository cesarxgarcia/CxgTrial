#!/usr/bin/env python3
"""Mara, the LIVE page (~/Claude/Portfolio/mara/index.html) redone in the Confirmo v14 design (BRIEF-live-redo.md,
his call 2026-12-06). Same story, title, lede, section titles, order, numbers and screens as the live page.
Each section: statement title + ONE text block (the live bullets, as sentences) + its panel. The live labels above the
titles are gone (no eyebrows); the bridge paragraph is folded into the audit block; diagram notes became captions.
Screens: captured from the live page's HTML screens (tools/grab.py, dsf 3) into img/. The funnel and the route lines
are the live page's own SVG (_work/funnel.svg, _work/hijack.svg).
Run: python3 mara-live/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
D = os.path.dirname(os.path.abspath(__file__))
SZ = {}
from PIL import Image   # noqa: E402

def size(name):
    if name not in SZ: SZ[name] = Image.open(f'{D}/img/{name}.webp').size
    return SZ[name]

def s(name, alt, cls=''):
    w, h = size(name)
    return kit.shot(f'img/{name}.webp', alt, w=w, h=h).replace('class="cs-shot"', f'class="cs-shot {cls}"'.replace(' "', '"'), 1)

def eq(groups, hmax, cls=''):
    """a row of screens at ONE height (Confirmo v14's helper): each figure grows in proportion to its aspect ratio;
    hmax caps the height on wide screens"""
    items = [i for g in groups for i in g]
    total = sum(size(n)[0] / size(n)[1] for n, _, _ in items)
    def f(n, a, c):
        w, h = size(n)
        return f'<figure style="flex:{w / h:.4f} 1 0%">{s(n, a)}' + (f'<figcaption>{c}</figcaption>' if c else '') + '</figure>'
    return (f'<div class="cf-eq {cls}" style="--sum:{total:.4f};--gn:{len(items) - 1};--hm:{hmax}px">'
            + ''.join('<div class="cf-grp">' + ''.join(f(*i) for i in g) + '</div>' for g in groups) + '</div>')

cap = lambda t: f'<p class="mr-cap">{t}</p>'
eager = lambda h: h.replace(' loading="lazy"', '')   # screens inside a strip that scrolls sideways on a phone: never lazy

# ---------------------------------------------------------------- top: the live hero (title, lede, its 3 numbers, image)
body = K.top(
    '20M users added.<br><em>$6.9M saved.</em>',
    '50,000 people a day tried to open a Mara account, with a $1M World Cup push about to double that. A 27-step '
    'gauntlet wasted most of it. Paid to get them, paid to lose them.',
    [('Role', 'Head of Design and Product Owner'), ('Product', 'Digital wallet, B2C fintech'),
     ('Users', 'Wallet users in Africa, mostly Nigerian'), ('Time well spent', '1.3 years'),
     ('Platform', 'Android and iOS')],
    stats_row=[('$5.7M', 'saved on KYC alone'), ('2.1M', 'new users a month'), ('88%', 'success, from 12%')])
body += kit.panel('<img class="mr-heroimg" src="img/hero.webp" width="2400" height="1200" fetchpriority="high" '
                  'alt="The Mara wallet home screen on an iPhone and an Android phone beside the Mara logo">',
                  cls='mr-hero') + '\n'

# ---------------------------------------------------------------- 1. the funnel
funnel = open(f'{D}/_work/funnel.svg').read().replace('var(--ink2)', 'var(--body)')
body += kit.section(
    kit.block('Seven leaks. KYC alone cost 700,000 users a month.',
              'Signup asked for everything up front: email and SMS verification, Country three times, personal details, '
              'a PIN and biometrics. Every added step raised drop-off, before users had even tried the product.',
              'KYC lost more users than every other step combined.'),
    kit.panel(f'<div class="mr-scroll"><div class="mr-funnel">{funnel}</div></div>'
              + cap('<b>Funnel.</b> 50,000 start each day, 6,000 reach Home. KYC drops 23,800.')))

# ---------------------------------------------------------------- 2. KYC billed per attempt: the finished check and the dropped one
KYC = (('kyc-1', 'KYC: Verify your identity, Start verification'),
       ('kyc-2', 'KYC: Home address, Country and BVN number'),
       ('kyc-3', 'KYC: Your address has been automatically verified'),
       ('kyc-4', 'KYC: Time to take a selfie'),
       ('kyc-5', 'KYC: Selfie scan, put your face in the circle'),
       ('kyc-6', 'KYC: Your selfie, Submit selfie'),
       ('kyc-7', 'KYC: We are verifying your identity'))
row1 = ''.join(s(n, a) for n, a in KYC)
row2 = ''.join(s(n, a if i < 2 else '', 'mr-ghost' if i >= 2 else '') for i, (n, a) in enumerate(KYC))
X = ('<div class="mr-x"><svg viewBox="0 0 40 40" width="52" height="52" aria-hidden="true"><path d="M2 10 L10 2 L20 12 L30 2 '
     'L38 10 L28 20 L38 30 L30 38 L20 28 L10 38 L2 30 L12 20 Z" fill="#c53a2c"/></svg><span>User dropped out</span></div>')
BRACE = ('<div class="mr-brace"><svg viewBox="0 0 18 100" preserveAspectRatio="none" aria-hidden="true"><path d="M2,1 C10,1 10,20 10,40 '
         'C10,46 10,50 16,50 C10,50 10,54 10,60 C10,80 10,99 2,99" fill="none" stroke="currentColor" stroke-width="2" '
         'vector-effect="non-scaling-stroke"/></svg><div class="mr-price"><b>$0.35</b><span>per user</span></div></div>')
kyc = (f'<div class="mr-scroll"><div class="mr-kyc"><div class="mr-rows"><div class="mr-row">{row1}</div>'
       f'<div class="mr-row">{row2}{X}</div></div>{BRACE}</div></div>')
body += kit.section(
    kit.block('KYC billed per attempt: $400,000 a month, losses included.',
              'The KYC provider billed per API call, regardless of outcome. The nested KYC flow compounded an already '
              'heavy signup, so many users quit mid-check.',
              'A user lost at KYC was paid for twice: once to acquire them, and once on the check that lost them.'),
    kit.panel(eager(kyc) + cap('<b>KYC.</b> 7 screens inside signup. Finished or dropped, the check was billed.')))

# ---------------------------------------------------------------- 3. KYC on the first transaction: the live route diagram
TX = (('tx-1', 'Add funds: enter amount, 80,000 naira', 0.00, 54.46),
      ('tx-2', 'Add funds preview: Verify account, a one-time check', 17.31, 6.25),
      ('tx-3', 'Verify account: select a document, BVN or NIN', 30.88, 6.25),
      ('tx-4', 'Success: your account has been successfully verified', 44.46, 6.25),
      ('tx-5', 'Add funds preview: Add funds', 61.77, 54.46),
      ('tx-6', 'Success: the funds should be with you shortly', 75.34, 54.46),
      ('tx-7', 'Notification: the transfer details for the deposit', 88.92, 54.46))
route = (open(f'{D}/_work/hijack.svg').read().replace('fill="#cdc2ab">AFTER', 'fill="var(--soft)">AFTER')
         + ''.join(f'<span class="mr-hjs" style="left:{x:.2f}%;top:{y:.2f}%">{s(n, a)}</span>' for n, a, x, y in TX))
body += kit.section(
    kit.block('KYC moved to the first transaction. Useful checks hit 98%.',
              'Only 15% of onboarded users ever transacted, so 85% of every KYC bill bought nothing. AML rules require '
              'verification before money moves, not at signup: the check could legally wait.',
              'At transaction time users have clear intent and a real reward: useful checks rose from 15% to 98%.'),
    kit.panel(eager(f'<div class="mr-scroll"><div class="mr-hj">{route}</div></div>')
              + cap('<b>First transaction.</b> Add funds detours through KYC once. After that, it goes straight through.')))

# ---------------------------------------------------------------- 4. onboarding in three actions
ON = (('on-1', 'Onboarding: the Mara splash screen'), ('on-2', 'Onboarding: enter your email'),
      ('on-3', 'Onboarding: check your email, open email app'), ('on-4', 'Onboarding: basic info, name, date of birth and Country in one step'),
      ('on-5', 'Onboarding: your account has been created'), ('on-6', 'Onboarding: create PIN'),
      ('on-7', 'Onboarding: confirm PIN'), ('on-8', 'The wallet home with the balance chart'))
CHK = ('<svg width="48" height="48" viewBox="0 0 40 40" aria-hidden="true"><path d="M9,21 L17,29 L31,12" fill="none" '
       'stroke="#2f8f5a" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/></svg>')
STEPS = ((2, '<b>1 · Email.</b> The single identifier and channel.'),
         (4, '<b>2 · Details.</b> One step, Country included.'),
         (6, '<b>3 · PIN.</b> Biometrics wait for first login.'))
on = ('<div class="mr-scroll"><div class="mr-on">'
      + ''.join(f'<span class="mr-ck" style="grid-column:{c}/span 2">{CHK}</span>' for c, _ in STEPS)
      + ''.join(s(n, a).replace('<img ', f'<img style="grid-column:{i + 1};grid-row:2" ', 1) for i, (n, a) in enumerate(ON))
      + ''.join(f'<p class="mr-cap" style="grid-column:{c}/span 2;grid-row:3">{t}</p>' for c, t in STEPS)
      + '</div></div>')
body += kit.section(
    kit.block('Six more leaks cut. Onboarding ended at three actions.',
              'Email became the single identifier and channel, cutting the $100k a month SMS verification bill. Personal '
              'details collapsed into one step with Country included; biometrics moved to first login.',
              'Acquisition rose to 2.1M new users a month.'),
    kit.panel(eager(on)))

# ---------------------------------------------------------------- 5. the audit (the live bridge paragraph is folded in here)
body += kit.section(
    kit.block('The market ran to crypto. The app couldn’t keep up.',
              'Signups were never the goal. A wallet earns nothing while an account sits empty, and most accounts sat '
              'empty. The naira lost 70% of its value, and Nigerians moved close to $60B into crypto as a store of value. '
              'Onboarding was fixed, but still only 15% of the users it delivered ever traded.',
              'The app was the blocker: a home screen split by secondary navigation, and a Send flow hiding its main '
              'action behind the keyboard. The money itself, sending, depositing, trading, still ran through a maze. '
              'Fixing that meant every flow in the app.'),
    kit.panel(eq([[('audit-home', 'The old home: ID verification banner, Portfolio, Referrals and Academy tabs, the referral queue',
                    '<b>Messy home.</b> Split by secondary navigation.'),
                   ('audit-send', 'The old Send: recipient, description, source and amount, with Swipe to send cut off by the keyboard',
                    '<b>Hard send.</b> The main action sits behind the keyboard.')]], hmax=640)))

# ---------------------------------------------------------------- 6. one rhythm: the 4 stacks, as on the live page
LY = ((0.00, 136.90), (15.68, 141.13), (41.68, 145.50), (87.68, 150.00))   # the live stack: left and width of each layer, of 237.68
FLOW = ('Deposit', 'Buy', 'Withdraw', 'Send')
STEP = ('the amount, empty', 'the amount entered, Preview lit', 'the preview, ready to commit', 'success')
def stack(c):
    return ('<div class="mr-stack">' + ''.join(
        s(f'rh-{c}{l + 1}', f'{FLOW[l]}: {STEP[c - 1]}').replace(
            '<img ', f'<img style="left:{x / 237.68 * 100:.3f}%;width:{w / 237.68 * 100:.3f}%;z-index:{l + 1}" ', 1)
        for l, (x, w) in enumerate(LY)) + '</div>')
body += kit.section(
    kit.block('One rhythm, every flow: action, preview, commit, outcome.',
              'Fixing only transactions would move the leak to Deposits, then Withdrawals, then Send. Every action in the '
              'app was mapped to the same four steps.',
              'One pattern made every flow familiar on first use.'),
    kit.panel('<div class="mr-stacks">' + ''.join(stack(c) for c in (1, 2, 3, 4)) + '</div>'
              + cap('<b>One rhythm.</b> Deposit, Buy, Withdraw and Send, stacked at each of the four steps.')))

# ---------------------------------------------------------------- 7. the close: the live finale, type-led
body += kit.section(
    kit.block('20M users and $6.9M a year, from holding structure, not fixing flows.',
              '$5.7M a year saved on KYC, $1.2M on SMS: $6.9M in total, at the new user volume. Each step of the old flow '
              'was defensible in isolation; together they broke the product.',
              'Someone had to define that system and hold it. That was me.'), cls='cs-last')

CSS = """
/* the live page's orange, on the hero's second line */
.cs h1 em{font-style:normal;background:linear-gradient(115deg,#f7a25c 10%,#ef6a1e 78%);-webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:#ef6a1e}
html{overflow-x:clip}
.cs-top .cs-lede{max-width:none}
@media (max-width:600px){.cs .cs-facts{grid-template-columns:1fr}.cs .cs-facts div{padding-bottom:0}.cs .cx-stats{grid-template-columns:1fr}}
@media (min-width:901px){.cs .cs-facts{grid-template-columns:repeat(var(--nf),auto);justify-content:space-between}}
/* hero: the live image, edge to edge in its panel */
.cs-panel.mr-hero{padding:0;overflow:hidden}
.mr-heroimg{display:block;width:100%;height:auto}
/* captions outside a figure: the same small type */
.mr-cap{margin-top:clamp(20px,2.6vw,32px);font:400 14px/1.45 'Geist Mono',ui-monospace,monospace;color:var(--body)}
.mr-cap b{font-weight:600;color:var(--ink)}
/* one height per row (Confirmo v14) */
.cf-eq{--g:clamp(16px,3.4vw,48px);display:flex;gap:clamp(24px,3vw,40px) var(--g);margin-inline:auto;
  max-width:calc(var(--hm) * var(--sum) + var(--gn) * var(--g))}
.cf-eq .cf-grp{display:contents}
.cf-eq figure{display:flex;flex-direction:column;min-width:0}
.cf-eq figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-eq figcaption b{font-weight:600;color:var(--ink)}
/* wide diagrams: on a phone they keep a readable size and scroll inside their panel, as on the live page */
/* 1. the funnel: the live SVG */
.mr-funnel{max-width:900px;margin-inline:auto;--tf:.48;--ts:.4}
.mr-funnel svg{display:block;width:100%;height:auto;overflow:visible}
.mr-funnel .env{fill-opacity:var(--tf);stroke-opacity:var(--ts)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .mr-funnel{--tf:.07;--ts:.2}}
:root[data-theme="dark"] .mr-funnel{--tf:.07;--ts:.2}
/* 2. the KYC rows: the finished check, the dropped one, one price for both */
.mr-kyc{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:clamp(14px,2vw,26px);align-items:stretch}
.mr-rows{display:flex;flex-direction:column;gap:clamp(16px,2.2vw,28px);min-width:0}
.mr-row{position:relative;display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(8px,1.2vw,16px)}
.mr-row .mr-ghost{filter:grayscale(1);opacity:.08}
.mr-x{position:absolute;left:calc(200% / 7 + clamp(14px,2vw,28px));top:0;bottom:0;display:flex;flex-direction:column;align-items:flex-start;justify-content:center;gap:14px;
  font-size:15px;font-weight:600;color:var(--ink);white-space:nowrap}
.mr-brace{display:flex;align-items:center;gap:clamp(10px,1.4vw,18px)}
.mr-brace svg{width:20px;align-self:stretch;display:block;color:var(--soft)}
.mr-price b{display:block;font-size:clamp(24px,2.6vw,34px);line-height:1;font-weight:700;letter-spacing:-.02em;color:var(--ink)}
.mr-price span{display:block;margin-top:6px;font:500 12px/1 'Geist Mono',ui-monospace,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--body)}
/* 3. the route: the live diagram, screens on its lines */
.mr-hj{position:relative;aspect-ratio:884/478}
.mr-hj>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible;z-index:1}
.mr-hj text{font-family:'Geist Mono',ui-monospace,monospace}
.mr-hjs{position:absolute;width:11.08%;z-index:2}
/* 4. onboarding: 8 screens, a tick and a caption on each of the 3 actions */
.mr-on{display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:0 clamp(8px,1.2vw,16px)}
.mr-ck{grid-row:1;display:flex;justify-content:center;padding-bottom:clamp(10px,1.6vw,20px)}
.mr-ck svg{width:clamp(30px,3.4vw,48px);height:auto}
.mr-on .mr-cap{margin-top:16px;padding-top:12px;border-top:1px solid var(--rule)}
/* 6. the 4 stacks: 4 flows behind each other at each step, as on the live page */
.mr-stacks{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(20px,3vw,40px) clamp(16px,2.6vw,36px)}
.mr-stack{position:relative;aspect-ratio:237.68/333.33}
.mr-stack img{position:absolute;top:50%;transform:translateY(-50%);margin:0}
@media (max-width:760px){
  .mr-stacks{grid-template-columns:repeat(2,minmax(0,1fr))}
  .mr-funnel{min-width:600px}.mr-kyc{min-width:640px}.mr-hj{min-width:680px}.mr-on{min-width:720px}
  .mr-scroll{overflow-x:auto;overflow-y:hidden;scrollbar-width:none;-webkit-overflow-scrolling:touch;margin:-24px -24px -32px;padding:24px 24px 32px}
  .mr-scroll::-webkit-scrollbar{display:none}
  .mr-cap,.cf-eq figcaption{font-size:12px}
  .cf-eq{--g:12px}
}
"""

K.write_case('mara-live', 'Mara · Cesar Garcia', body, tint='#ef6a1e',
             desc='20M users added. $6.9M saved.', css_extra=CSS)
