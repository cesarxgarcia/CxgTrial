#!/usr/bin/env python3
"""Mara case, cxg v3 (MakeCS: built from _work/megaview.md via _work/spine.md). Run: python3 mara/build.py (from ~/Claude/CxgCases)

Angle: everything at its moment (the team's week first, KYC when money moves, biometrics at the first login, the parts
before the screens, the redesign last). Screens from megaview section C, all already in img/ (webp, alpha corners):
  old-01..27 the old signup · kyc-1..7 the old KYC flow · tx-* KYC at the first transaction · on-* the new signup ·
  login-pin, login-bio first login · vb-old/new-1..3 the amount input before and after · send-1..4 the new Send ·
  app-08, app-09 Trade (same steps) · home-2 the old Home · app-01, 03, 06, 07 the redesigned app.
The funnel is the live page's own SVG, lifted and themed. v2's build is kept in _work/v2build/."""
import re, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
from PIL import Image
kit = K.kit
K.VERSION = 'v3'
OUT = '/Users/cgair/Claude/CxgCases/mara'
TINT = '#ff7500'   # Mara's orange: the buttons and accents on every screen (#FF7500 in the screens' code)
SZ = {}

def size(name):
    if name not in SZ: SZ[name] = Image.open(f'{OUT}/img/{name}.webp').size
    return SZ[name]
def s(name, alt, maxw=None):
    w, h = size(name)
    return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def grid(cls, cells):
    """screens in a grid of their own (column counts per class in CSS), no captions"""
    return f'<div class="{cls}">' + ''.join(cells) + '</div>'
def gone(name, alt, mark=''):
    """a screen the user never reached: faded, optionally marked"""
    return f'<div class="mr-gone">{s(name, alt)}{mark}</div>'

def eq(groups, hmax, cls='', spacer=0):
    """a row of screens at ONE height (from confirmo/build.py): each figure grows in proportion to its aspect ratio;
    hmax caps the height. groups = [[(name, alt, caption), ...], ...]; on a phone each group is its own line."""
    items = [i for g in groups for i in g]
    total = sum(size(n)[0] / size(n)[1] for n, _, _ in items) + spacer
    def f(n, a, c):
        w, h = size(n)
        return f'<figure style="flex:{w / h:.4f} 1 0%">{s(n, a)}<figcaption>{c}</figcaption></figure>'
    gn = len(items) - 1 + (len(groups) - 1 if spacer else 0)
    sp = f'<div class="cf-sp" style="flex:{spacer:.4f} 1 0%"></div>' if spacer else ''
    return (f'<div class="cf-eq {cls}" style="--sum:{total:.4f};--gn:{gn};--hm:{hmax}px">'
            + sp.join('<div class="cf-grp">' + ''.join(f(*i) for i in g) + '</div>' for g in groups) + '</div>')

def moment(idea, rows, note='', head=('Before', 'After')):
    """a decision with no screen (from penfold/build.py): the idea in one line, then the rows, read row by row"""
    tr = ''.join(f'<div class="mo-r" role="row"><span class="mo-k" role="rowheader">{k}</span>'
                 f'<span class="mo-b" role="cell">{b}</span><span class="mo-a" role="cell">{a}</span></div>' for k, b, a in rows)
    return (f'<div class="cs-panel mo"><p class="mo-idea">{idea}</p>'
            f'<div class="mo-t" role="table" aria-label="{kit.esc(head[0])} and {kit.esc(head[1])}">'
            f'<div class="mo-r mo-h" role="row"><span role="columnheader"></span><span role="columnheader">{head[0]}</span>'
            f'<span role="columnheader">{head[1]}</span></div>{tr}</div>'
            + (f'<p class="mo-note">{note}</p>' if note else '') + '</div>')

# ---- the funnel: the live SVG, its colours put on the page's tokens
src = open('/Users/cgair/Claude/Portfolio/mara/index.html').read()
funnel = re.search(r'<svg viewBox="46 0 720 380".*?</svg>', src, re.S).group(0)
funnel = (funnel.replace('var(--ink2)', 'var(--body)')
          .replace('aria-label="onboarding funnel"', 'aria-label="One day of signups: 50,000 start, 6,000 reach Home. '
                   'KYC loses 23,800, more than every other step combined."'))

# ---- top
H1 = "Mara's signup let 12% of people in.<br>I moved the checks to the moments they were needed.<br>88% got in."
body = K.top(
    H1,
    'Mara was a crypto and fiat wallet for African markets, mostly Nigeria, with Coinbase as lead investor. 50,000 people '
    'a day tried to open an account, and its 27-screen signup asked for everything before they had seen the product. I '
    'moved KYC to the first transaction and biometrics to the first login, and cut the rest to email, details and PIN. '
    'Completion rose from 12% to 88%.',
    [('Role', 'Head of Design and Product Owner'), ('Years', '2022–24'),
     ('Product', 'Wallet'), ('Market', 'B2C, crypto and fiat'), ('Platform', 'iOS, Android')])
body += kit.panel(kit.shot('img/hero.webp', 'The Mara wallet home screen on an iPhone and an Android phone beside the Mara logo',
                           w=2400, h=1200), 'mr-hero') + '\n'

# ---- 1. the team's week
body += kit.section(
    kit.block("My first fix wasn't a screen. It was the team's week.",
              'I inherited 4 designers and no fixed way of working. Before touching the product, I built a pipeline: '
              'business goals agreed with the CPO, the biggest complaints from customer support, and my own audit of '
              "what was used, what wasn't, and what people tried to use but couldn't.",
              'The audit became a short and medium-term roadmap, signed off by the CPO and shown to the team, so they '
              'could see what structured work looked like. I kept about half my time hands-on: my own tickets, and any '
              'design that fell through.'),
    moment('Monday to Thursday is for the work. Friday is for the team.', [
        ('Friday', "The week's work shown and critiqued in the morning, the next week agreed in the afternoon.",
         'Work was done by Friday, so Monday started with 3 days of ideas behind it.'),
        ('Tickets', '1 each, 2 at most. The next one only after delivering.',
         'Nobody could sit on the good work, and delivery sped up.'),
        ('Review', 'The same day work was submitted.', 'Notes landed while the work was fresh.'),
        ('Misses', 'Talked through 1:1, never at Friday crit. When time was short, I fixed it and showed how and why.',
         'Mentoring happened on real work, not in booked meetings.'),
    ], "Week 1, the team didn't get it. Week 2, it did, with mishaps. Week 3, almost everything agreed was delivered. "
       'Week 4 was a perfect week.', head=('The rule', 'What it did')))

# ---- 2. the front door
OLD = ['splash', 'choose a language', 'intro: trade and invest', 'intro: transact money', 'intro: learn for free',
       'enter your email', 'check your email', 'verifying your email', 'email verified', 'country', 'phone number',
       'phone verification code', 'basic info', 'data sharing', 'account created', 'protect your account with a PIN',
       'create PIN', 'confirm PIN', 'enable biometrics', 'KYC: verify your identity', 'KYC: home address and BVN',
       'KYC: address verified', 'KYC: time to take a selfie', 'KYC: selfie scan', 'KYC: your selfie',
       'KYC: verifying your identity', 'Home']
wall = grid('mr-wall', [f'<div class="{"k" if 20 <= i + 1 <= 26 else ""}">{s(f"old-{i + 1:02d}", f"Old signup {i + 1} of 27: {t}")}</div>'
                        for i, t in enumerate(OLD)])
body += kit.section(
    kit.block('Signup asked for everything at the door: 27 screens, and 12% got through.',
              '50,000 people a day tried to open an account, with a $1M World Cup push about to double that. Signup asked '
              'them for everything before they had seen the product: email and SMS verification, Country 3 times, '
              'personal details, a PIN, biometrics and a full KYC check with a selfie.',
              'I ran a funnel analysis on every step and found 7 leaks. Of the 50,000 who started on a day, 6,000 '
              'reached Home. KYC lost more than the other 6 leaks combined.'),
    kit.panel(kit.fig([
        (wall, '<b>The old signup, all 27 screens.</b> Underlined: the 7 screens of KYC.'),
        (f'<div class="mr-funnel">{funnel}</div>',
         'One day of signups. Above each step, the people who reached it. Below, the people it lost.'),
    ], 'cs-1 mr-flows')))

# ---- 3. the bill
kyc_alt = ['KYC 1: Verify your identity, Start verification', 'KYC 2: home address and BVN number',
           'KYC 3: your address has been automatically verified', 'KYC 4: time to take a selfie',
           'KYC 5: selfie scan, put your face in the circle', 'KYC 6: your selfie, submit or retake',
           'KYC 7: we are verifying your identity']
X = '<span class="mr-x" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M2 10 L10 2 L20 12 L30 2 L38 10 L28 20 L38 30 L30 38 L20 28 L10 38 L2 30 L12 20 Z" fill="#c53a2c"/></svg></span>'
body += kit.section(
    kit.block('Every person KYC lost was paid for twice.',
              'The KYC provider billed per API call: $0.35 a user, whatever the outcome. That came to $400,000 a month.',
              'KYC was a flow of 7 screens nested inside an already heavy signup, and 23,800 people a day quit inside it. '
              'Each one was paid for once to acquire, and once more for the check that lost them.'),
    kit.panel(kit.fig([
        (grid('mr-strip', [s(f'kyc-{i + 1}', kyc_alt[i]) for i in range(7)]),
         '<b>Through.</b> 7 screens: address and BVN, a selfie, then a wait. $0.35.'),
        (grid('mr-strip', [s('kyc-1', kyc_alt[0]), s('kyc-2', kyc_alt[1]), gone('kyc-3', 'Not reached: ' + kyc_alt[2], X)]
              + [gone(f'kyc-{i + 1}', 'Not reached: ' + kyc_alt[i]) for i in range(3, 7)]),
         '<b>Dropped out on screen 3.</b> $0.35 all the same.'),
    ], 'cs-1 mr-flows')))

# ---- 4. KYC at the first transaction
tx = {'tx-amount': 'Add Funds: enter amount, 80,000 naira',
      'tx-verify': 'Add Funds preview: verify your account first, a one-time check that unlocks all future transactions',
      'tx-document': 'Verify Account: select a document, BVN or NIN',
      'tx-verified': 'Success: your account has been successfully verified',
      'tx-preview': 'Add Funds preview with the Add Funds button',
      'tx-sent': 'Success: the funds should be with you shortly',
      'tx-notice': 'Notification: the bank details for the deposit'}
body += kit.section(
    kit.block('KYC could legally wait for the first transaction. Useful checks rose from 15% to 98%.',
              'Only 15% of the people who finished signup ever transacted, so 85% of every KYC bill bought nothing. '
              'AML rules require verification before money moves, not at signup: the check could legally wait.',
              'So people got in unverified and could browse the market. The check came once, with their first '
              "transaction. The friction didn't go away: it moved to the moment people had a reason to get through it. "
              'KYC spend fell by $5.7M a year, at the new user volume.'),
    moment('Check people when they move money, not when they arrive.', [
        ('When', 'At signup, before the product', 'At the first transaction, once'),
        ('Billed for', 'Everyone who tried', 'Only people moving money'),
        ('Reason to finish', 'None yet', 'Their own deposit, waiting'),
    ]),
    kit.panel(kit.fig([
        (grid('mr-strip', [s(k, v) for k, v in tx.items()]),
         '<b>The first deposit.</b> Add Funds stops once for the check, then carries on. Every deposit after goes '
         'amount, preview, done.'),
    ], 'cs-1')))

# ---- 5. the rest of signup
body += kit.section(
    kit.block('Biometrics waited for the first login. Signup came down to email, details and PIN.',
              'Email became the one identifier and channel: a magic link replaced the SMS code, and the $100k a month SMS '
              'bill with it. Personal details became one screen, with Country asked once. Biometrics moved to the first '
              'login, offered right after the first PIN, when people know what it protects.',
              '27 screens became 8. 88% of the people who started got through, up from 12%. With the World Cup push, '
              'acquisition reached 2.1M new users a month.'),
    kit.panel(
        kit.fig([
            (s('on-splash', 'Signup: the Mara splash screen'), 'Open the app.'),
            (s('on-email', 'Signup: enter your email'), '<b>1 Email.</b> The one identifier.'),
            (s('on-inbox', 'Signup: check your email, sign up with the magic link'), 'A magic link, no SMS code.'),
            (s('on-details', 'Signup: basic info, full name, date of birth and country of residence'),
             '<b>2 Details.</b> Name, birth date and country, on one screen.'),
            (s('on-created', 'Signup: your account has been created'), 'The account is open.'),
            (s('on-pin', 'Signup: create PIN'), '<b>3 PIN.</b> Set it,'),
            (s('on-pin2', 'Signup: confirm PIN'), 'and confirm it. Then Home.'),
        ], 'mr-7')
        + kit.fig([
            (s('login-pin', 'First login: enter PIN, authenticate with your Mara PIN'), '<b>First login.</b> The PIN first,'),
            (s('login-bio', 'First login: enhance your protection with biometrics, enable or later'),
             'then biometrics, offered as the faster way in.'),
        ], 'mr-pair'), 'mr-stack'))

# ---- 6. the parts
body += kit.section(
    kit.block("I didn't redesign on day 1. I started with the parts.",
              'The new signup shipped onto the old app. Any redesign would have beaten it, but one made before knowing '
              'the product only makes the old problems look better. So I started with what the screens were made of.',
              'The app ran on an inherited library: a dark mode that never shipped, and many variants of components it '
              'barely used. I unified what was in use: one drawer replaced 8 components, in the design and in the code. '
              'The amount input, built differently in all 6 main flows, became one component. The designers then built '
              'only from parts in wide use, and those became a library of our own.'),
    kit.panel(kit.fig([
        (grid('mr-vb', [s(f'vb-old-{i}', f'The old amount input in {f}') for i, f in ((1, 'Deposit'), (2, 'Withdraw'), (3, 'Send'))]),
         '<b>Before.</b> The amount input in Deposit, Withdraw and Send, built 3 ways.'),
        (grid('mr-vb', [s(f'vb-new-{i}', f'The new amount input in {f}') for i, f in ((1, 'Deposit'), (2, 'Withdraw'), (3, 'Send'))]),
         '<b>After.</b> One component: currency, amount, balance and fee, always in the same place.'),
    ], 'cs-1 mr-flows')))

# ---- 7. one shape for every flow
body += kit.section(
    kit.block("Then every flow took Send's shape: action, preview, commit, outcome.",
              'The 6 main flows came in pairs, Send and Receive, Deposit and Withdraw, Buy and Sell, and each worked a '
              'different way. Send was the most used, so its shape was the one people already knew. I improved it, then '
              'built every other flow the same way.',
              'Every transaction became a Preview and Commit pair: there is always a preview tap before the commit tap, '
              'with the fee and total in view. Fixing one flow alone would only have moved the leak to the next.'),
    kit.panel(eq([
        [('send-1', 'Send, step 1: recipient chosen, amount empty, Preview off',
          '<b>Action.</b> Who, then how much. Preview waits for an amount.'),
         ('send-2', 'Send, step 1: amount entered, Preview on', 'An amount in, and Preview turns on.'),
         ('send-3', 'Send, preview: recipient, amount, fee, total and a note, with the Send button',
          '<b>Preview</b>, then <b>commit</b>. The note moved here, off the first screen.'),
         ('send-4', 'Send, success sheet: the transaction has been processed', '<b>Outcome.</b> One Success sheet.')],
        [('app-08', 'Trade, step 1: amount in bitcoin and naira, with Preview', '<b>Trade.</b> The same action screen,'),
         ('app-09', 'Trade, preview: selling, value, rate, fee and total, with the Sell button',
          'and the same preview before the Sell tap.')],
    ], 560, spacer=.25)))

# ---- 8. the redesign
body += kit.section(
    kit.block('The redesign came last, and took under a month.',
              'By then I knew the app and the people using it. I sketched every flow in 3 to 4 days, drew the 6 main flows '
              'in full to agree milestones with management and engineering, and designed the rest while the developers '
              'built the first batch.',
              'Home lost its inner tabs and became one view: the balance, then the portfolio. Academy moved to the '
              'navigation bar. Every flow reused the same components, so engineering reused whole flows, not just parts. '
              'It shipped to 24M users.'),
    kit.panel(eq([
        [('home-2', 'The old Home: Portfolio, Referrals and Academy tabs over a price chart',
          '<b>Before.</b> Home split by its own Portfolio, Referrals and Academy tabs.')],
        [('app-01', 'The redesigned Home: balance, then the portfolio', '<b>After.</b> One view: the balance, then the portfolio.'),
         ('app-03', 'The redesigned Portfolio: total balance, chart and transactions', '<b>Portfolio.</b> The total, then every transaction.'),
         ('app-06', 'The redesigned Market: search, filters, owned assets first', '<b>Market.</b> What you own, first.'),
         ('app-07', 'The redesigned Bitcoin page: value, chart, Buy and Sell', '<b>Bitcoin.</b> Its value, then Buy and Sell.')],
    ], 560, spacer=.25)))

# ---- close
body += kit.section(
    kit.block('The fix was the order: the team, the front door, the parts, then the app.',
              "Most of what Mara's old signup asked for was needed, just not at the door. Moved to the moments they were "
              'needed, the checks saved $6.9M a year, and with the World Cup push behind it, Mara added 20M users.',
              'The order held for the teams too. Once design ran on its rhythm, I took on engineering as interim lead, '
              'working through the lead developer, and then customer support through its 2 leads. I presented the roadmap '
              'and growth to the investors, led by Coinbase.'),
    cls='cs-last')

HEAD = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">')
CSS = """
/* Mara (cxg v3) */
.mr-hero{padding:0;overflow:hidden}
.mr-hero .cs-shot{filter:none;width:100%}
.cs-row.cs-1 figcaption{max-width:60ch}
.mr-flows{gap:clamp(36px,5vw,64px)}
.mr-stack .cs-row+.cs-row{margin-top:clamp(40px,5vw,72px)}
.cs-panel+.cs-panel{margin-top:clamp(16px,2vw,24px)}
/* the old signup: 27 screens in one row (9 a row on a phone); the KYC ones underlined in Mara's orange */
.mr-wall{display:grid;grid-template-columns:repeat(27,minmax(0,1fr));gap:clamp(3px,.45vw,6px);align-items:start}
.mr-wall .cs-shot{filter:drop-shadow(0 2px 4px rgba(0,0,0,.10))}
.mr-wall .k::after{content:"";display:block;height:3px;margin-top:6px;border-radius:2px;background:#ff7500}
.mr-strip{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(8px,1.3vw,18px);align-items:start}
.mr-vb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,2vw,28px);align-items:start;max-width:1020px}
.mr-strip .cs-shot{filter:drop-shadow(0 6px 12px rgba(0,0,0,.10)) drop-shadow(0 1px 3px rgba(0,0,0,.05))}
.mr-vb .cs-shot{filter:drop-shadow(0 4px 10px rgba(0,0,0,.07))}
.mr-gone{position:relative}
.mr-gone .cs-shot{opacity:.16;filter:none}
.mr-x{position:absolute;left:50%;top:42%;width:46%;transform:translate(-50%,-50%)}
.mr-x svg{display:block;width:100%;height:auto}
.mr-funnel svg{display:block;width:100%;height:auto;overflow:visible;font-family:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif}
.mr-funnel .env{fill-opacity:.48;stroke-opacity:.4}
.cs-row.mr-7{grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(20px,3vw,40px) clamp(10px,1.4vw,20px)}
.mr-7 figcaption{font-size:13px}
.cs-row.mr-pair{grid-template-columns:repeat(2,minmax(0,150px));justify-content:center;gap:clamp(20px,3vw,40px) clamp(16px,3vw,40px)}
/* one height per row (eq, from confirmo) */
.cf-eq{--g:clamp(12px,1.8vw,24px);display:flex;gap:clamp(24px,3vw,40px) var(--g);margin-inline:auto;
  max-width:calc(var(--hm) * var(--sum) + var(--gn) * var(--g))}
.cf-eq .cf-grp{display:contents}
.cf-eq figure{display:flex;flex-direction:column;min-width:0;margin:0}
.cf-eq .cs-shot{filter:drop-shadow(0 6px 12px rgba(0,0,0,.10)) drop-shadow(0 1px 3px rgba(0,0,0,.05))}
.cf-eq figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-eq figcaption b{font-weight:600;color:var(--ink)}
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
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .mr-funnel .env{fill-opacity:.07;stroke-opacity:.25}}
:root[data-theme="dark"] .mr-funnel .env{fill-opacity:.07;stroke-opacity:.25}
@media (max-width:860px){
  .cs-row.mr-7{grid-template-columns:repeat(4,minmax(0,1fr))}
}
@media (max-width:600px){
  .mr-wall{grid-template-columns:repeat(9,minmax(0,1fr));row-gap:10px}
  .mr-strip{grid-template-columns:repeat(4,minmax(0,1fr))}
  .mr-vb{grid-template-columns:minmax(0,300px);justify-content:center;row-gap:14px}
  .cs-row.mr-7{grid-template-columns:repeat(2,minmax(0,1fr))}
  .cs dl.cs-facts{grid-template-columns:1fr 1fr}
  .mr-funnel{overflow-x:auto;margin-inline:-8px;padding:0 8px 6px}
  .mr-funnel svg{width:600px;max-width:none}
  .cf-eq .cf-sp{display:none}
  .cf-eq{flex-direction:column}
  .cf-eq .cf-grp{display:flex;gap:10px}
  .cf-eq figcaption{font-size:12px}
  .mo-r{grid-template-columns:1fr 1fr}
  .mo-r .mo-k{grid-column:1/-1}
  .mo-r.mo-h span:first-child{display:none}
}
"""
K.write_case('mara', 'Mara · Cesar Garcia', body, desc=H1.replace('<br>', ' '), tint=TINT, css_extra=CSS, head_extra=HEAD)
