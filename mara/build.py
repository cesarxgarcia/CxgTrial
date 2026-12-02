#!/usr/bin/env python3
"""Mara case, cxg v2 (Clarus design via kit_cxg). Run: python3 mara/build.py (from ~/Claude/CxgCases)

v2 is built from every source (TheRecord, the live cxd page, the 5 catalog versions, cxg v1); see _work/intake.md and the
screen ledger _work/screens.md. Pictures in img/ (webp, alpha corners):
  from cxg v1 (live cxd shadow roots, captured with _work/grab2.py):
    kyc-1..7      the 7 KYC screens of the old signup (live .kycflows)
    tx-*          KYC on the first transaction (live .hijack)
    on-*          the new signup (live .fixflow); on-home is no longer used (SETTLED 2026-10-09: it landed on the old Home)
    hero.webp     the live hero picture
  cut from the 2024 Figma page (FolioCatalog/versions/mara/2024-07-20/site/img, 2x renders) by _work/v2/cut.py:
    old-01..27    onb1: the old signup, all 27 screens (KYC = 20..26)
    home-1..6     home-row: the old Home in 6 states
    was-*         dress, top: the old Deposit, Withdrawal and Send
    vb-old-*, vb-new-*  essentials: the amount input before and after
    login-pin, login-bio  faceid: first login, then the biometrics offer
    send-1..4, wd-1..4    catch, nop: the new Send and Withdraw, 4 steps each
    app-*         grid: screens of the redesigned app
The funnel is the live page's own SVG, lifted and themed."""
import re, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
from PIL import Image
kit = K.kit
OUT = '/Users/cgair/Claude/CxgCases/mara'
TINT = '#ff7500'   # Mara's orange: the buttons and accents on every screen (#FF7500 in the screens' code)

def s(name, alt, maxw=None):
    w, h = Image.open(f'{OUT}/img/{name}.webp').size
    return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def grid(cls, cells):
    """screens in a grid of their own (column counts per class in CSS), no captions"""
    return f'<div class="{cls}">' + ''.join(cells) + '</div>'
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
H1 = '7x onboarding completion.<br>20M users added.'
body = K.top(
    H1,
    'Mara was a crypto and fiat wallet for African markets, mostly Nigeria, with Coinbase as lead investor. 50,000 people '
    'a day tried to open an account, with a $1M World Cup push about to double that. 12% got through its 27-screen signup. I moved KYC to the first transaction and '
    'cut the rest to email, details and PIN. Completion rose to 88%, and Mara added 20M users.',
    [('Role', 'Head of Design and Product Owner'), ('Years', '2022–24'),
     ('Product', 'Wallet'), ('Market', 'B2C, crypto and fiat'), ('Platform', 'iOS, Android')])
body += kit.panel(kit.shot('img/hero.webp', 'The Mara wallet home screen on an iPhone and an Android phone beside the Mara logo',
                           w=2400, h=1200), 'mr-hero') + '\n'

# ---- 1. the old signup and its funnel
OLD = ['splash', 'choose a language', 'intro: trade and invest', 'intro: transact money', 'intro: learn for free',
       'enter your email', 'check your email', 'verifying your email', 'email verified', 'country', 'phone number',
       'phone verification code', 'basic info', 'data sharing', 'account created', 'protect your account with a PIN',
       'create PIN', 'confirm PIN', 'enable biometrics', 'KYC: verify your identity', 'KYC: home address and BVN',
       'KYC: address verified', 'KYC: time to take a selfie', 'KYC: selfie scan', 'KYC: your selfie',
       'KYC: verifying your identity', 'Home']
wall = grid('mr-wall', [f'<div class="{"k" if 20 <= i + 1 <= 26 else ""}">{s(f"old-{i + 1:02d}", f"Old signup {i + 1} of 27: {t}")}</div>'
                        for i, t in enumerate(OLD)])
body += kit.section(
    kit.block('Signup was 27 screens long. 12% of people got through it.',
              'It asked for everything before anyone had seen the product: email and SMS verification, Country 3 times, '
              'personal details, a PIN, biometrics and a full KYC check with a selfie.',
              'I ran a funnel analysis on every step and found 7 leaks. Of 50,000 people who started on a day, 6,000 '
              'reached Home. KYC alone lost 23,800 of them, more than the other 6 combined: 700,000 people a month.'),
    kit.panel(kit.fig([
        (wall, '<b>The old signup, all 27 screens.</b> Underlined: the 7 screens of KYC.'),
        (f'<div class="mr-funnel">{funnel}</div>',
         'One day of signups. Above each step, the people who reached it. Below, the people it lost.'),
    ], 'cs-1 mr-flows')))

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
        (grid('mr-strip', [s(f'kyc-{i + 1}', kyc_alt[i]) for i in range(7)]),
         '<b>Through.</b> 7 screens: address and BVN, a selfie, then a wait. $0.35.'),
        (grid('mr-strip', [s('kyc-1', kyc_alt[0]), s('kyc-2', kyc_alt[1]), gone('kyc-3', 'Not reached: ' + kyc_alt[2], X)]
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
              'Only 15% of the people who finished signup ever transacted, so 85% of every KYC bill bought nothing. '
              'AML rules require verification before money moves, not at signup: the check could legally wait.',
              'So unverified people got into the app. They could browse prices and refer friends, and the check came with '
              'their first deposit, when they had a reason to finish it. KYC spend fell by $5.7M a year, at the new user volume.'),
    kit.panel(kit.fig([
        (grid('mr-strip', [s(k, v) for k, v in tx.items()]),
         '<b>First transaction.</b> Add Funds stops once for the check, then carries on to the deposit.'),
        (grid('mr-strip', [s('tx-amount', tx['tx-amount']), SKIP] + [s(k, tx[k]) for k in ('tx-preview', 'tx-sent', 'tx-notice')]),
         '<b>Every one after.</b> Amount, preview, done.'),
    ], 'cs-1 mr-flows')))

# ---- 4. the new signup
body += kit.section(
    kit.block('The rest of signup came down to 3 actions: email, details, PIN.',
              'Email became the one identifier and channel: a magic link replaced the SMS code, and the $100k a month SMS '
              'bill with it. Personal details became one screen, Country included. Biometrics moved to the first login, '
              'offered right after the first PIN.',
              '27 screens became 8, Home included. 88% of the people who started signup got through, up from 12%, and '
              'acquisition rose to 2.1M new users a month.'),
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

# ---- 5. the old Home and the old flows
home_alt = ['portfolio not available', 'portfolio tab with a price chart', 'verification not complete, portfolio locked',
            'referrals tab with the waitlist queue', 'ID verification in progress over the referrals tab', 'academy tab']
body += kit.section(
    kit.block('The new signup landed on the old Home. Most accounts stayed empty.',
              'The naira lost 70% of its value, and Nigerians moved close to $60B into crypto as a store of value. Yet only '
              '15% of the people the new signup let in ever traded, and a wallet earns nothing while an account sits empty.',
              'The app was in the way. Home was one view in 6 states, split by its own Portfolio, Referrals and Academy '
              'tabs. The money flows were each built a different way, and Send hid its main action under the keyboard.'),
    kit.panel(
        kit.fig([(grid('mr-s6', [s(f'home-{i + 1}', f'The old Home: {t}') for i, t in enumerate(home_alt)]),
                  '<b>The old Home: 6 states of one view.</b> Tabs and banners move the balance and the portfolio around.')],
                'cs-1')
        + kit.fig([
            (s('was-deposit', 'The old Peer to Peer deposit: currency and amount in one pill, Continue'),
             '<b>Deposit.</b> Currency and amount in one pill, the fee in small print.'),
            (s('was-withdraw', 'The old Withdrawal: a title block, the current balance, the amount in a box'),
             '<b>Withdraw.</b> A new header, the balance above, the amount in a box.'),
            (s('was-send', 'The old Send: recipient, description, source and amount, with Swipe to send under the keyboard'),
             '<b>Send.</b> A third layout, and Swipe to send under the keyboard.'),
        ], 'cs-3 mr-3s'), 'mr-stack'))

# ---- 6. the parts
body += kit.section(
    kit.block('Before the screens, I rebuilt the parts they were made of.',
              'The app ran on an inherited library: a full dark mode that never shipped, and many variants of each '
              'component. I audited what the app used and unified it. One drawer replaced 8 components, in the design and '
              'in the code.',
              'The amount input sat in all 6 main flows, built differently in each. I traced every use and made one '
              'component that covers them all: currency, amount, balance and fee, always in the same place.'),
    kit.panel(kit.fig([
        (grid('mr-vb', [s(f'vb-old-{i}', f'The old amount input in {f}') for i, f in ((1, 'Deposit'), (2, 'Withdraw'), (3, 'Send'))]),
         '<b>Before.</b> The amount input in Deposit, Withdraw and Send.'),
        (grid('mr-vb', [s(f'vb-new-{i}', f'The new amount input in {f}') for i, f in ((1, 'Deposit'), (2, 'Withdraw'), (3, 'Send'))]),
         '<b>After.</b> One component, the same information.'),
    ], 'cs-1 mr-flows')))

# ---- 7. the rhythm
body += kit.section(
    kit.block('Then every flow got the same 4 steps: action, preview, commit, outcome.',
              'Send was the most used flow, so its shape was the one people already knew. I improved it, then built every '
              'other main flow the same way: Buy and Sell, Deposit and Withdraw, and Receive.',
              'Every transaction became a Preview and Commit pair: there is always a preview tap before the commit tap, '
              'with the fee and total in view. Fixing one flow alone would only have moved the leak to the next.'),
    kit.panel(
        kit.fig([
            (s('send-1', 'Send, step 1: recipient chosen, amount empty, Preview off'),
             '<b>Action.</b> Who, then how much. Preview waits for an amount.'),
            (s('send-2', 'Send, step 1: amount entered, Preview on'), 'An amount in, and Preview turns on.'),
            (s('send-3', 'Send, preview: recipient, amount, fee, total and a note, with the Send button'),
             '<b>Preview</b>, then <b>commit</b>. The note moved here, off the first screen.'),
            (s('send-4', 'Send, success sheet: the transaction has been processed'), '<b>Outcome.</b> One Success sheet.'),
        ], 'cs-4')
        + kit.fig([
            (s('wd-1', 'Withdraw, step 1: bank chosen, amount empty'), '<b>Withdraw.</b> The same first screen, a bank in place of a person.'),
            (s('wd-2', 'Withdraw, step 1: amount entered, Preview on'), 'The same amount input.'),
            (s('wd-3', 'Withdraw, preview: bank, account, amount, fee and total, with the Withdraw button'),
             'The same preview, without the note.'),
            (s('wd-4', 'Withdraw, success sheet'), 'The same Success sheet.'),
        ], 'cs-4'), 'mr-stack'))

# ---- close
APP = [('01', 'Home'), ('03', 'Portfolio'), ('04', 'Transactions'), ('05', 'Notifications'), ('06', 'Market'),
       ('07', 'Bitcoin'), ('08', 'Trade: enter amount'), ('09', 'Trade: preview'), ('11', 'Academy'), ('13', 'Profile'),
       ('14', 'Send: contacts'), ('15', 'Bank accounts')]
body += kit.section(
    kit.block('Each old step made sense on its own. Together they broke the product.',
              'Moving KYC saved $5.7M a year, and dropping SMS verification $1.2M: $6.9M a year, at the new user volume. With '
              'acquisition at 2.1M a month, Mara added 20M users.',
              'I redesigned the whole product, its information architecture, flows and screens, in under a month, and it '
              'shipped to 24M users. I took over a team of 4 designers, later added engineering and customer support, and '
              'presented the roadmap and growth to investors, led by Coinbase.',
              'Someone had to define that system and hold it, for signup and for every flow after it. That was me.'),
    kit.panel(kit.fig([(grid('mr-s12', [s(f'app-{n}', f'The redesigned app: {t}') for n, t in APP]),
                        '<b>The redesigned app.</b> Home, Portfolio, Transactions, Notifications, Market, a Bitcoin trade, '
                        'Academy, Profile, contacts and bank accounts.')], 'cs-1')),
    cls='cs-last')

CSS = """
/* Mara (cxg v2) */
.mr-hero{padding:0;overflow:hidden}
.mr-hero .cs-shot{filter:none;width:100%}
.cs-row.cs-1 figcaption{max-width:60ch}
.mr-flows{gap:clamp(36px,5vw,64px)}
.mr-stack .cs-row+.cs-row{margin-top:clamp(40px,5vw,72px)}
/* the old signup: 27 screens in one row (9 a row on a phone); the KYC ones underlined in Mara's orange */
.mr-wall{display:grid;grid-template-columns:repeat(27,minmax(0,1fr));gap:clamp(3px,.45vw,6px);align-items:start}
.mr-wall .cs-shot{filter:drop-shadow(0 2px 4px rgba(0,0,0,.10))}
.mr-wall .k::after{content:"";display:block;height:3px;margin-top:6px;border-radius:2px;background:#ff7500}
/* flows in a row: 7 a row (4 on a phone), 6 (3), 12 (6, then 4), 3 cards */
.mr-strip{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(8px,1.3vw,18px);align-items:start}
.mr-s6{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(8px,1.3vw,18px);align-items:start}
.mr-s12{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(16px,2.4vw,32px) clamp(8px,1.3vw,18px);align-items:start}
.mr-vb{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,2vw,28px);align-items:start;max-width:1020px}
.mr-strip .cs-shot,.mr-s6 .cs-shot,.mr-s12 .cs-shot{filter:drop-shadow(0 6px 12px rgba(0,0,0,.10)) drop-shadow(0 1px 3px rgba(0,0,0,.05))}
.mr-vb .cs-shot{filter:drop-shadow(0 4px 10px rgba(0,0,0,.07))}
.mr-gone{position:relative}
.mr-gone .cs-shot{opacity:.16;filter:none}
.mr-x{position:absolute;left:50%;top:42%;width:46%;transform:translate(-50%,-50%)}
.mr-x svg{display:block;width:100%;height:auto}
.mr-skip{grid-column:span 3;align-self:center;border-top:2px dashed var(--soft);opacity:.6;margin:0 6%}
.mr-funnel svg{display:block;width:100%;height:auto;overflow:visible;font-family:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif}
.mr-funnel .env{fill-opacity:.48;stroke-opacity:.4}
.cs-row.mr-7{grid-template-columns:repeat(7,minmax(0,1fr));gap:clamp(20px,3vw,40px) clamp(10px,1.4vw,20px)}
.mr-7 figcaption{font-size:13px}
.cs-row.mr-3s{grid-template-columns:repeat(3,minmax(0,240px));justify-content:center}
.cs-row.mr-pair{grid-template-columns:repeat(2,minmax(0,150px));justify-content:center;gap:clamp(20px,3vw,40px) clamp(16px,3vw,40px)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .mr-funnel .env{fill-opacity:.07;stroke-opacity:.25}}
:root[data-theme="dark"] .mr-funnel .env{fill-opacity:.07;stroke-opacity:.25}
@media (max-width:860px){
  .cs-row.mr-7{grid-template-columns:repeat(4,minmax(0,1fr))}
  .mr-s12{grid-template-columns:repeat(4,minmax(0,1fr))}
}
@media (max-width:600px){
  .mr-wall{grid-template-columns:repeat(9,minmax(0,1fr));row-gap:10px}
  .mr-strip{grid-template-columns:repeat(4,minmax(0,1fr))}
  .mr-s6{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:14px}
  .mr-vb{grid-template-columns:minmax(0,300px);justify-content:center;row-gap:14px}
  .cs-row.mr-7{grid-template-columns:repeat(2,minmax(0,1fr))}
  .cs dl.cs-facts{grid-template-columns:1fr 1fr}
  .mr-funnel{overflow-x:auto;margin-inline:-8px;padding:0 8px 6px}
  .mr-funnel svg{width:600px;max-width:none}
}
"""
K.write_case('mara', 'Mara · Cesar Garcia', body, desc=H1.replace('<br>', ' '), tint=TINT, css_extra=CSS)
