#!/usr/bin/env python3
"""Mara case, cxg trial (Clarus design via kit_cxg). Run: python3 mara/build.py

Source: the live page ~/Claude/Portfolio/mara/index.html. Its screens are live HTML in shadow roots; every image in img/
is one of them captured with _work/grab2.py (a copy of tools/grab.py that waits for the shadow-root images), alpha corners,
the old page's orange frame and glow left off:
  kyc-1..7      the 7 KYC screens of the business-case strip (.kycflows, first row)
  tx-*          the 7 screens of the "KYC on first transaction" diagram (.hijack)
  on-*          the 8 screens of the new signup (.fixflow)
  audit-*       Messy home, Hard send (.m5row)
  rhythm-1..4   the 4 design-system stacks (.m6col), each one step across Send, Withdraw, Buy and a 4th flow
  hero.webp     the live hero picture, as is
The funnel is the live page's own SVG, lifted and themed."""
import re, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
from PIL import Image
kit = K.kit
OUT = '/Users/cgair/Claude/CxgCases/mara'

def s(name, alt, maxw=None):
    w, h = Image.open(f'{OUT}/img/{name}.webp').size
    return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)

def strip(cells):
    """a flow of up to 7 screens in one row (4 per row on a phone). cells: html strings"""
    return '<div class="mr-strip">' + ''.join(cells) + '</div>'
def gone(name, alt, mark=''):
    """a screen the user never reached: faded, optionally marked"""
    return f'<div class="mr-gone">{s(name, alt)}{mark}</div>'
SKIP = '<div class="mr-skip" aria-hidden="true"></div>'

# ---- the funnel: the live SVG, its colours put on the page's tokens
src = open('/Users/cgair/Claude/Portfolio/mara/index.html').read()
funnel = re.search(r'<svg viewBox="46 0 720 380".*?</svg>', src, re.S).group(0)
funnel = (funnel.replace('var(--ink2)', 'var(--body)')
          .replace('aria-label="onboarding funnel"', 'aria-label="One day of signups: 50,000 start, 6,000 reach Home. '
                   'KYC loses 23,800, more than every other step combined."'))

# ---- top
body = K.top(
    'Mara’s 27-step signup, cut to 3 actions: 88% got through, up from 12%.',
    '50,000 people a day tried to open a Mara account, with a $1M World Cup push about to double that. A 27-step gauntlet '
    'wasted most of it. Paid to get them, paid to lose them. I moved KYC to the first transaction and cut the rest of '
    'signup to email, details and PIN.',
    [('Role', 'Head of Design and Product Owner'), ('Years', '2022–24'),
     ('Product', 'Wallet'), ('Market', 'B2C, crypto and fiat'), ('Platform', 'iOS, Android')],
    stats_row=[('20M', 'users added'), ('2.1M', 'new users a month'), ('$6.9M', 'saved a year, $5.7M of it on KYC')])
body += kit.panel(kit.shot('img/hero.webp', 'The Mara wallet home screen on an iPhone and an Android phone beside the Mara logo',
                           w=2400, h=1200), 'mr-hero') + '\n'

# ---- 1. the funnel
body += kit.section(
    kit.block('7 leaks, and KYC lost more users than the other 6 combined.',
              'Signup asked for everything up front: email and SMS verification, Country 3 times, personal details, KYC, '
              'a PIN and biometrics. Every added step raised drop-off, before anyone had tried the product.',
              'Of 50,000 people who started on a day, 6,000 reached Home: 12%. KYC alone lost 23,800 of them, '
              '700,000 a month.'),
    kit.panel(kit.fig([(f'<div class="mr-funnel">{funnel}</div>',
                        'One day of signups. Above each step, the people who reached it. Below, the people it lost.')], 'cs-1')))

# ---- 2. the bill
kyc_alt = ['KYC 1: Verify your identity, Start verification', 'KYC 2: home address and BVN number',
           'KYC 3: your address has been automatically verified', 'KYC 4: time to take a selfie',
           'KYC 5: selfie scan, put your face in the circle', 'KYC 6: your selfie, submit or retake',
           'KYC 7: we are verifying your identity']
X = '<span class="mr-x" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M2 10 L10 2 L20 12 L30 2 L38 10 L28 20 L38 30 L30 38 L20 28 L10 38 L2 30 L12 20 Z" fill="#c53a2c"/></svg></span>'
body += kit.section(
    kit.block('KYC was billed per attempt: $400,000 a month, losses included.',
              'The provider billed per API call: $0.35 a user, whatever the outcome. The check was a nested flow of its '
              'own inside an already heavy signup, so many people quit mid-check.',
              'A user lost at KYC was paid for twice: once to acquire them, and once on the check that lost them.'),
    kit.panel(kit.fig([
        (strip([s(f'kyc-{i + 1}', kyc_alt[i]) for i in range(7)]),
         '<b>Through.</b> 7 screens: address and BVN, a selfie, then a wait. $0.35.'),
        (strip([s('kyc-1', kyc_alt[0]), s('kyc-2', kyc_alt[1]), gone('kyc-3', 'Not reached: ' + kyc_alt[2], X)]
               + [gone(f'kyc-{i + 1}', 'Not reached: ' + kyc_alt[i]) for i in range(3, 7)]),
         '<b>Dropped out on screen 3.</b> $0.35 all the same.'),
    ], 'cs-1 mr-flows')))

# ---- 3. KYC at the first transaction
tx = {'tx-amount': 'Add Funds: enter amount, 80,000 naira',
      'tx-verify': 'Add Funds preview: verify your account first, a one-time check that unlocks all future transactions',
      'tx-document': 'Verify Account: select a document, BVN or NIN',
      'tx-verified': 'Success: your account has been successfully verified',
      'tx-preview': 'Add Funds preview with the Add Funds button',
      'tx-sent': 'Success: the funds should be with you shortly',
      'tx-notice': 'Notification: the bank details for the deposit'}
body += kit.section(
    kit.block('I moved KYC to the first transaction. Useful checks rose from 15% to 98%.',
              'Only 15% of onboarded users ever transacted, so 85% of every KYC bill bought nothing. AML rules require '
              'verification before money moves, not at signup: the check could legally wait.',
              'At the first transaction people have clear intent and a real reward. '
              'KYC savings came to $5.7M a year, at the new user volume.'),
    kit.panel(kit.fig([
        (strip([s(k, v) for k, v in tx.items()]),
         '<b>First transaction.</b> Add Funds stops once for the check, then carries on to the deposit.'),
        (strip([s('tx-amount', tx['tx-amount']), SKIP] + [s(k, tx[k]) for k in ('tx-preview', 'tx-sent', 'tx-notice')]),
         '<b>Every one after.</b> Amount, preview, done.'),
    ], 'cs-1 mr-flows')))

# ---- 4. the new signup
body += kit.section(
    kit.block('The rest of signup came down to 3 actions: email, details, PIN.',
              'Email became the single identifier and channel, which cut the $100k a month SMS verification bill. '
              'Personal details collapsed into one step with Country included, and biometrics moved to first login.',
              'With KYC out as well, 88% of the people who started signup got through, up from 12%. Acquisition rose to '
              '2.1M new users a month.'),
    kit.panel(kit.fig([
        (s('on-splash', 'Signup: the Mara splash screen'), 'Open the app.'),
        (s('on-email', 'Signup: enter your email'), '<b>1 Email.</b> The one identifier.'),
        (s('on-inbox', 'Signup: check your email, sign up with the magic link'), 'A magic link, no SMS code.'),
        (s('on-details', 'Signup: basic info, full name, date of birth and country of residence'),
         '<b>2 Details.</b> Name, birth date and country, on one screen.'),
        (s('on-created', 'Signup: your account has been created'), 'The account is open.'),
        (s('on-pin', 'Signup: create PIN'), '<b>3 PIN.</b> Set it,'),
        (s('on-pin2', 'Signup: confirm PIN'), 'and confirm it.'),
        (s('on-home', 'The Mara home screen: total balance, a price chart and the portfolio'),
         'Home. Biometrics wait for the first login.'),
    ], 'cs-4')))

# ---- 5. the turn
body += kit.section(
    kit.block('Signups were fixed. Most accounts still sat empty.',
              'The market ran to crypto: the naira lost 70% of its value, and Nigerians moved close to $60B into it as a '
              'store of value. Yet only 15% of the users the new signup delivered ever traded, and a wallet earns '
              'nothing while an account sits empty.',
              'The app was the blocker: a home screen split by secondary navigation, and a Send flow hiding its main '
              'action behind the keyboard.'),
    kit.panel(kit.fig([
        (s('audit-home', 'The old home screen: balance, an ID verification banner, then Portfolio, Referrals and Academy tabs'),
         '<b>Home.</b> Portfolio, Referrals and Academy split the screen under the balance.'),
        (s('audit-send', 'The old Send screen: recipient, description, source and amount, with Swipe to send under the keypad'),
         '<b>Send.</b> Swipe to send sits under the keypad.'),
    ], 'mr-pair')))

# ---- 6. the system
body += kit.section(
    kit.block('One rhythm for every flow: action, preview, commit, outcome.',
              'Fixing only transactions would move the leak to Deposits, then Withdrawals, then Send. So I mapped every '
              'action in the app to the same 4 steps.',
              'One pattern made every flow familiar on first use.'),
    kit.panel(kit.fig([
        (s('rhythm-1', 'Step 1 in 4 flows stacked: Send, Withdraw, Buy and one more, each asking who and how much'),
         '<b>Action.</b> Send, Withdraw or Buy: who, then how much.'),
        (s('rhythm-2', 'The same 4 flows with an amount entered and the Preview button on'),
         'An amount in, and Preview turns on.'),
        (s('rhythm-3', 'The same 4 flows on their Preview screen: recipient, amount, fee, total and one button'),
         '<b>Preview</b>, then <b>commit</b>: amount, fee and total above one button.'),
        (s('rhythm-4', 'The same 4 flows ending on the same Success sheet'),
         '<b>Outcome.</b> The same Success sheet, whatever moved.'),
    ], 'cs-4 cs-end')))

# ---- close
body += kit.section(
    kit.block('Each old step made sense on its own. Together they broke the product.',
              '$5.7M a year saved on KYC and $1.2M on SMS: $6.9M in total, at the new user volume. In 16 months, Mara '
              'added 20M users.',
              'Someone had to define that system and hold it, for signup and for every flow after it. That was me.'),
    cls='cs-last')

CSS = """
/* Mara (cxg trial) */
.mr-hero{padding:0;overflow:hidden}
.mr-hero .cs-shot{filter:none;width:100%}
.cs-row.cs-1 figcaption{max-width:60ch}
.mr-flows{gap:clamp(36px,5vw,64px)}
.mr-strip{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(8px,1.3vw,18px);align-items:start}
.mr-strip .cs-shot{filter:drop-shadow(0 6px 12px rgba(0,0,0,.10)) drop-shadow(0 1px 3px rgba(0,0,0,.05))}
.mr-gone{position:relative}
.mr-gone .cs-shot{opacity:.16;filter:none}
.mr-x{position:absolute;left:50%;top:42%;width:46%;transform:translate(-50%,-50%)}
.mr-x svg{display:block;width:100%;height:auto}
.mr-skip{grid-column:span 3;align-self:center;border-top:2px dashed var(--soft);opacity:.6;margin:0 6%}
.mr-funnel svg{display:block;width:100%;height:auto;overflow:visible;font-family:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif}
.mr-funnel .env{fill-opacity:.48;stroke-opacity:.4}
.mr-pair{grid-template-columns:repeat(2,minmax(0,300px));justify-content:center;gap:clamp(20px,3vw,40px) clamp(24px,5vw,72px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .mr-funnel .env{fill-opacity:.07;stroke-opacity:.25}}
:root[data-theme="dark"] .mr-funnel .env{fill-opacity:.07;stroke-opacity:.25}
@media (max-width:600px){
  .mr-strip{grid-template-columns:repeat(4,minmax(0,1fr))}
  .cs dl.cs-facts{grid-template-columns:1fr 1fr}
  .mr-funnel{overflow-x:auto;margin-inline:-8px;padding:0 8px 6px}
  .mr-funnel svg{width:600px;max-width:none}
}
"""
TINT = '#ff7500'   # Mara's orange: the buttons and accents on every screen (#FF7500 in the screens' code)
K.write_case('mara', 'Mara · Cesar Garcia', body, desc='Mara’s 27-step signup, cut to 3 actions: 88% got through, up from 12%.',
             tint=TINT, css_extra=CSS)
