#!/usr/bin/env python3
"""Confirmo, cxg v7.3 (v5 opens Subscriptions: v5 + subs wallets + ready; wireframe + subs design system; prototype). v7.2 (v4 as 3 panels: button stack + screen, timers + desktop, white-label + design system; Subscriptions 2 + 2). v7: the back button as the thread, one release per section (spine: _work/spine.md). v6 working tree at _work/v6wt-build.py. Earlier: v5 at _work/v5-build.py (v4 + white-label in the craft step, v5 wallet first linking to Subscriptions; v4 kept at _work/v4/build-v4.py; v3 at _work/v3/build-v3.py) (Clarus case design, his "I" voice). v2 is kept at _work/v3/build-v2.py.
v3 brief: BRIEF-v3-confirmo.md. Titles + screens tell the story alone; every row of screens shares one height (a desktop
screen keeps it and is wider); source screens only, fresh 3x captures of the live cxd page's HTML screens
(_work/v3/make_img.py); the log section cut; the craft test (v3 vs v4) added; the page ends on a recap.
The Subscriptions prototype is lifted live from the cxd page (proto/, by _work/lift/lift.py) and stays interactive.
Run: python3 confirmo/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
K.VERSION = 'v7.12'
D = os.path.dirname(os.path.abspath(__file__))
SZ = {}   # intrinsic sizes, read from the files
from PIL import Image   # noqa: E402

def size(name):
    if name not in SZ: SZ[name] = Image.open(f'{D}/img/{name}.webp').size
    return SZ[name]

def s(name, alt, maxw=None):
    w, h = size(name)
    return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)

def eq(groups, hmax, cls='', spacer=0, match=None):
    """a row of screens of different widths at ONE height: each figure grows in proportion to its aspect ratio, so the
    heights match exactly; hmax caps that height on wide screens. groups = [[(name, alt, caption), ...], ...]: on a
    phone each group becomes its own line (still one height per line); on wider screens the groups join in one row.
    spacer: an empty gap between the groups, in units of height (0.25 = a quarter of the row's height), wider than the
    gap between screens. match = (groups, hmax) of another row: this row's outer edges line up with that row's."""
    items = [i for g in groups for i in g]
    ar = lambda gs: sum(size(n)[0] / size(n)[1] for g in gs for n, _, _ in g)
    total = ar(groups) + spacer
    def f(n, a, c):
        w, h = size(n)
        return f'<figure style="flex:{w / h:.4f} 1 0%">{s(n, a)}<figcaption>{c}</figcaption></figure>'
    gn = len(items) - 1 + (len(groups) - 1 if spacer else 0)   # gaps, the spacer counts as one more item
    mw = (f';max-width:calc({match[1]}px * {ar(match[0]):.4f} + {sum(len(g) for g in match[0]) - 1} * var(--g))'
          if match else '')
    sp = f'<div class="cf-sp" style="flex:{spacer:.4f} 1 0%"></div>' if spacer else ''
    return (f'<div class="cf-eq {cls}" style="--sum:{total:.4f};--gn:{gn};--hm:{hmax}px{mw}">'
            + sp.join('<div class="cf-grp">' + ''.join(f(*i) for i in g) + '</div>' for g in groups) + '</div>')

# ---------------------------------------------------------------- top
body = K.top(
    '4x payment success.<br>$135M recovered.',
    'Confirmo processes crypto payments for merchants. $750M a year reached its checkout, on a backend nobody could touch. '
    'I redesigned the flow on top of it. Payment success rose 4x in key markets, from 11% to 43%, and 3x overall, '
    'from 9% to 27%: successful payments grew from $68M to $203M a year.',
    [('Role', 'Principal Product Designer'), ('Years', '2025–26'),
     ('Product', 'Checkout'), ('Market', 'B2B2C, crypto payments'), ('Platform', 'Web')])

hero = ('<div class="cs-row cs-4 cf-hero">' + ''.join(f'<figure>{s(n, a)}</figure>' for n, a in (
    ('v4-token', 'Final checkout: select token, the button asks for a token'),
    ('v4-network', 'Final checkout: select network, the button shows the converted price'),
    ('v4-payment', 'Final checkout: payment screen, the total held in the button'),
    ('v4-paid', 'Final checkout: Paid, with the payment history'))) + '</div>'
    '<p class="cf-cap">The checkout as it shipped: token, network, payment, paid. '
    '<a href="https://confirmo.com/resources/demo">Live demo at confirmo.com</a></p>')
body += kit.panel(hero) + '\n'

# ---------------------------------------------------------------- 1. v0: 9%, the audit
body += kit.section(
    kit.block('9 in 10 payments were unsuccessful, 8 of which on one screen.',
              'I was Confirmo’s first designer, reporting to the CPO. In week 1 I audited the checkout’s 20+ screens and its '
              'analytics. In week 2 I went through the support tickets with Sales, Engineering, Product and Support. That '
              'turned up 78 problems, and one request above all: a back button on the payment screen.',
              'It couldn’t go back because of one tap. One network tap fired 6 events, and none could be undone: it saved the '
              'pair, locked the rate for 15 minutes, created the invoice, linked an address to it, pushed the buyer to pay, and '
              'showed the address.'),
    kit.panel(kit.fig(zip([s('v0-token', 'Original checkout: Pay with, a list of tokens'),
                           s('v0-network', 'Original checkout: select network to send USD Coin'),
                           s('v0-payment', 'Original checkout: payment screen with the total, a QR code, the address and Pay from wallet, all on one screen')], [
        '<b>Token.</b> One tap moves on.',
        '<b>Network.</b> One tap fires all 6 events. Back to tokens still works.',
        '<b>Payment.</b> No way back. 8 in 10 payments were lost here. Wallet and address shared the screen: some paid '
        'twice, some not at all.']), 'cs-3 cf-v0')))

# ---------------------------------------------------------------- 2. v1: pass / fail
body += kit.section(
    kit.block('I pitched 59 fixes. The backend refused the one users wanted most.',
              'v1 was a wireframe, painted yellow so it could never ship, with each of the 59 fixes tied to a problem from the '
              'audit. Most passed. The ones that touched the backend failed, and the back button was one of them.',
              'By the payment screen, an invoice already existed, and changing the pick could break the payment. $750M a year '
              'ran through that backend. Rebuilding it mid-flight was a risk nobody would take, so every fix had to live in the '
              'front end.'),
    kit.panel(kit.fig(zip([s('y-tabs', 'Yellow wireframe: select payment method, Pay from Wallet and Manual as tabs'),
                           s('y-back', 'Yellow wireframe: payment details, with a back arrow top left'),
                           s('y-paid', 'Yellow wireframe: payment received, with Continue to merchant’s store')], [
        '<b>Pass.</b> Wallet and address get a tab each.',
        '<b>Fail.</b> The back arrow on this screen: by now, the invoice existed.',
        '<b>Pass.</b> A Paid screen. The old flow never showed that a payment had worked.']), 'cs-3')))

# ---------------------------------------------------------------- 3. v2: 12%, the breadcrumbs fail
body += kit.section(
    kit.block('Breadcrumbs stood in for the back button. They failed, and showed me why.',
              'v2 shipped everything that passed: wallet and address in tabs of their own, and the details nobody needed moved '
              'to a support screen. At 9%, moving the needle mattered more than knowing what moved it. Every release went to our '
              '2 key markets first. Success rose from 9% to 12% across all markets, and from 11% to 16% in key markets.',
              'In place of the back button, I tried breadcrumbs. They failed: users got a new target to rage click, and crumb 2 '
              'was the favourite. My mistake, and the clue: going back wasn’t the problem. Being pushed onto the payment '
              'screen was.'),
    kit.panel(kit.fig(zip([s('bc-token', 'Breadcrumbs version: select token, steps 1 to 3 at the bottom'),
                           s('bc-network', 'Breadcrumbs version: select network, step 1 ticked'),
                           s('bc-wallet', 'Breadcrumbs version: pay from wallet, steps 1 and 2 ticked')], [
        '<b>Token.</b> The crumbs at the bottom: 3 steps to go.',
        '<b>Network.</b> Crumb 1 ticked.',
        '<b>Pay.</b> Crumbs 1 and 2 ticked. Users kept tapping 2 to go back.']), 'cs-3')))

# ---------------------------------------------------------------- 4. v3: 15%, the forward button
body += kit.section(
    kit.block('I couldn’t give users a back button, so I gave them a forward button.',
              'So in v3 a network tap only selects. The front end holds it, the price shows, nothing is locked, and the buyer moves '
              'on with Next. Only then does the held tap reach the backend, which sees the flow it always had. The 3 front-end '
              'engineers built it. It costs one more tap, and traps fewer.',
              'The test results were good, but our CEO wanted more of the brand in it. I disagreed, and compromised: the brand '
              'came back, the new mechanics stayed. Rolled out to all markets, success rose from 12% to 15%, and from 16% to 24% '
              'in key markets. And the mechanics now stood apart from the look, so the look could change on its own.'),
    kit.panel(kit.fig(zip([s('hold-token', 'v3: token list, Next switched off'),
                           s('hold-network', 'v3: network list, token held in the button'),
                           s('hold-next', 'v3: network picked, Next lit')], [
        '<b>Token.</b> A tap moves on to networks.', '<b>Network.</b> The token waits in the button.',
        '<b>Next.</b> A network tap only selects. The buyer goes when ready.']), 'cs-3')))

# ---------------------------------------------------------------- 5. v4: 27%, the deep dive: 3 panels, no text between
def stackrow():
    """the cxd v4 layout: the button's 3 states stacked beside the screen it lives on, labels on leader lines"""
    st = (('dock-asleep', 'The button asleep: select token', 'Asleep', 'Says what to pick.'),
          ('dock-waking', 'The button waking: the converted price, select network', 'Waking', 'Shows the converted price.'),
          ('dock-live', 'The button live: amount, token and network', 'Live', 'Amount, token and network, in one line.'))
    lab = lambda h, c, cls='': f'<div class="cf-lab {cls}"><b>{h}</b><span>{c}</span></div>'
    left = ''.join(f'<div class="cf-lrow">{lab(h, c)}</div>' for _, _, h, c in st)
    mid = ''.join(f'<figure>{s(n, a)}<figcaption><b>{h}.</b> {c}</figcaption></figure>' for n, a, h, c in st)
    return ('<div class="cf-btn"><div class="cf-lcol">' + left + '</div>'
            f'<div class="cf-stack">{mid}</div>'
            '<figure class="cf-scr">' + s('v4-breakdown', 'Payment screen with the full price breakdown open above the button')
            + '<figcaption><b>Drawer control.</b> Opens the full breakdown.</figcaption></figure>'
            '<div class="cf-rcol">' + lab('Drawer control', 'Opens the full breakdown.', 'r') + '</div></div>')

body += kit.section(
    kit.block('The forward button grew to carry the whole checkout, in a finished look.',
              'v4 kept every step and tap of v3, and built the flow around one button. It changes as the buyer picks, and '
              'keeps the total in sight to the end, against wrong payments. It became the core of Confirmo’s first design '
              'system: 20+ screens, kept small by reusing first.',
              'Around it, the brand’s purple and yellow frame gave way to a white ground. Within days, success rose from 15% to '
              '27% across all markets, and from 24% to 43% in key markets. Working isn’t enough for a payment. It has to look '
              'like a solid business stands behind it.'),
    kit.panel(stackrow()),
    kit.panel(eq([[('timers', 'Payment screen with a timer warning on top and a red timer under the button',
                    '<b>Timers.</b> The one place colour shouts: a warning on top, red under the button. I traded '
                    'restraint for assurance.'),
                   ('desktop', 'Desktop payment screen, wider, with the details on a tinted panel',
                    '<b>Desktop.</b> The same payment, wider. The details sit on a tinted panel, easy to copy to a phone.')]],
                 hmax=620)),
    kit.panel(eq([[('brand-token', 'Green branded checkout: select token',
                    '<b>White-label.</b> With the brand toned down, clients could finally have what they’d long asked for.'),
                   ('brand-payment', 'Green branded checkout: payment',
                    '<b>One colour in.</b> A client gives a primary colour; colour maths derives the rest.')],
                  [('ds-board2', 'Design system board: the Confirmo button in 8 states, buttons, line items and payment details',
                    '<b>Design system.</b> The button’s 8 states, from first tap to paid, and the parts around it.')]],
                 hmax=560)))

# ---------------------------------------------------------------- 6. Subscriptions, opening on v5: the head start, + the live prototype
P = open(f'{D}/proto/proto.html').read()
SUBS2 = [[('wf-1', 'Subscriptions wireframe: select payment, balances per chain',
                    '<b>Wireframe.</b> Select payment.')],
                  [('subs-ds', 'Subscriptions design system: buttons, status, rows, controls, header and spec cells',
                    '<b>Design system.</b> Its own set, white-label from the start: buttons, status, rows, controls.')]]
body += kit.section(
    kit.block('Subscriptions had a head start: the ideal checkout, wallet first.',
              'Subscriptions was Confirmo’s first new product in almost a decade, launched with Circle and Solana, and it had a '
              'head start: v5, the checkout I couldn’t ship. Connect the wallet first, and the most used token with enough to '
              'cover the price is already loaded. 4 steps become 2, with nothing to go back to. The checkout needed the backend '
              'for it. Subscriptions was built on it from day one.',
              'I designed it in under a month. AI helped me iterate faster, so more of the time went into transitions and '
              'animations. Testing with internal users and a merchant added Refresh balances before launch. The prototype '
              'below runs the whole flow, from choosing a wallet to activated, with the branches for a declined signature and '
              'for support.'),
    kit.panel(eq([[('wallet-2', 'v5, the wallet-first checkout: MetaMask connected, USDC on Ethereum preselected, Pay with MetaMask',
                    '<b>v5, the checkout.</b> Wallet connected, token and network already picked. One tap.')],
                  [('subs-wallets', 'Subscriptions: pay using a wallet, MetaMask detected in this browser',
                    '<b>Subscriptions.</b> The wallet comes first.'),
                   ('subs-ready', 'Subscriptions: USDC on Ethereum set, Confirm in MetaMask',
                    '<b>Ready.</b> Token and network set from the balances. One signature covers today and every month.')]],
                 hmax=560, spacer=0.2328, match=(SUBS2, 520))),
    kit.panel('<div class="protoband cf-proto">' + P + '</div>', cls='cf-protopanel'))

# ---------------------------------------------------------------- 8. the close: the climb, on one chart
def bar(v, cls): return f'<div class="b {cls}" style="--v:{v}"><span>{v}%</span></div>'
RUNGS = ((9, 11, 'base', 'v0 · When I arrived'), (12, 16, 'step', 'v2 · Breadcrumbs'), (15, 24, 'step', 'v3 · Next'),
         (27, 43, 'out', 'v4 · Final look'))
growth = ('<div class="cf-growth" role="img" aria-label="Payment success rate by release. v0, when I arrived: 9% globally, '
          '11% key markets. v2, breadcrumbs: 12% and 16%. v3, Next: 15% and 24%. v4, final look: 27% and 43%.">'
          + ''.join(f'<div class="g {c}"><div class="bars">{bar(a, "all")}{bar(k, "key")}</div><p>{t}</p></div>'
                    for a, k, c, t in RUNGS) + '</div>'
          '<p class="cf-key"><span><i class="all"></i>Globally</span><span><i class="key"></i>Key markets</span></p>')
body += kit.section(
    kit.block('The back button never shipped. The fix did.',
              'Success is the share of payments that reached the checkout and went through. Release by release, it rose from 9% '
              'to 27% across all markets, past the 24% crypto industry average, and from 11% to 43% in key markets.',
              'On the same $750M a year, those 18 points are $135M more in successful payments.',
              'Users never needed to go back. They needed not to be pushed. Every release gave them more of that, in the front '
              'end, on a backend that never changed. Support tickets about getting stuck fell, mirroring the rise.'),
    kit.panel(growth, cls='cf-bare'), cls='cs-last')

# ---------------------------------------------------------------- styles and scripts
CSS = """
.cf-hero{max-width:1100px;margin-inline:auto}
.cs-3 figcaption b{margin-right:0}
.cf-cap{margin-top:clamp(20px,3vw,32px);text-align:center;font-size:14px;color:var(--body)}
.cf-cap a,.cs-text a{color:var(--ink);text-underline-offset:3px}
.cf-gap{height:clamp(32px,5vw,64px)}.cf-gap2{height:clamp(48px,8vw,112px)}
/* the 3 button crops are wide: on a phone, one per line so the button reads */
@media (max-width:600px){.cs-3.cf-dock{grid-template-columns:1fr;max-width:320px;gap:24px}.cs-3.cf-dock figcaption{font-size:14px;margin-top:10px}}
/* v4 button panel: labels | the 3 states stacked | the screen they live on | label (the cxd layout) */
.cf-btn{--w:min(300px,24vw);display:grid;grid-template-columns:1fr var(--w) var(--w) 1fr;gap:0 clamp(16px,2.4vw,32px);max-width:1100px;margin-inline:auto;align-items:stretch}
.cf-stack{display:flex;flex-direction:column;justify-content:space-between}
.cf-stack figure,.cf-scr{margin:0}.cf-stack figcaption,.cf-scr figcaption{display:none}
.cf-lcol{display:flex;flex-direction:column;justify-content:space-between}
.cf-lrow{position:relative;height:calc(var(--w) / 1.5056)}
.cf-lab{position:absolute;right:0;left:0;top:35%;transform:translateY(-1.1em);display:flex;flex-direction:column;gap:6px;padding-right:28px;text-align:right}
.cf-lab::after{content:"";position:absolute;right:-12px;top:.65em;width:32px;height:1px;background:var(--tint,#6030d8)}
.cf-lab::before{content:"";position:absolute;right:16px;top:calc(.65em - 3px);width:7px;height:7px;border-radius:50%;background:var(--tint,#6030d8)}
.cf-lab b{font-weight:600;color:var(--ink);font-size:16px}.cf-lab span{font-size:14px;color:var(--body)}
.cf-rcol{position:relative}.cf-lab.r{top:80%;text-align:left;padding:0 0 0 28px}
.cf-lab.r::after{left:-12px;right:auto}.cf-lab.r::before{left:16px;right:auto}
@media (max-width:760px){.cf-btn{--w:calc((100vw - 76px) / 2);grid-template-columns:var(--w) var(--w);gap:0 12px}.cf-lcol,.cf-rcol{display:none}
  .cf-stack figcaption,.cf-scr figcaption{display:block;margin-top:6px;font-size:12px;line-height:1.4;color:var(--body)}.cf-stack figcaption b,.cf-scr figcaption b{color:var(--ink);font-weight:600}
  .cf-stack{gap:14px;justify-content:flex-start}}
/* one height per row: figures grow in proportion to their aspect ratio (flex set inline), capped at --hm tall */
.cf-eq{--g:clamp(16px,2.4vw,32px);display:flex;gap:clamp(24px,3vw,40px) var(--g);margin-inline:auto;
  max-width:calc(var(--hm) * var(--sum) + var(--gn) * var(--g))}
.cf-eq .cf-grp{display:contents}
.cf-eq figure{display:flex;flex-direction:column;min-width:0}
.cf-eq figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-eq figcaption b{font-weight:600;color:var(--ink)}
@media (max-width:600px){.cf-eq .cf-sp{display:none}.cf-eq{flex-direction:column}.cf-eq .cf-grp{display:flex;gap:12px}.cf-eq figcaption{font-size:12px}}
/* the craft test: 3 x 2, v3 on top, v4 below, same order; v4 is narrower at the same height (--k4 of v3's width) */
.cf-craft{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(32px,4vw,56px) clamp(16px,2.4vw,32px);max-width:1020px;margin-inline:auto}
.cf-craft figure{display:flex;flex-direction:column;min-width:0;justify-self:center;width:100%}
.cf-craft figure.v4{width:var(--k4)}
.cf-craft figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-craft figcaption b{font-weight:600;color:var(--ink)}
@media (max-width:600px){.cf-craft{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 12px}.cf-craft figcaption{font-size:12px}
  .cf-craft .o1{order:1}.cf-craft .o2{order:2}.cf-craft .o3{order:3}.cf-craft .o4{order:4}.cf-craft .o5{order:5}.cf-craft .o6{order:6}}
/* the 8 button states, a crop of the design system board: a card of its own, wide enough to read */
.cf-ds{max-width:680px;margin-inline:auto}
.cf-ds img{border-radius:clamp(8px,1.2vw,14px)}
.cf-ds figcaption{max-width:60ch}
/* the growth chart: gradient bars on a baseline, faint gridlines every 10 points that fade at the edges, mono labels */
.cf-growth{--acc:#6030d8;--H:clamp(170px,24vw,300px);--step:calc((var(--H) - 28px) * 10 / 43);position:relative;display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(16px,4.5vw,64px);max-width:900px;margin:0 auto}
.cf-growth::before{content:"";position:absolute;left:-4%;right:-4%;top:28px;height:calc(var(--H) - 28px);box-sizing:border-box;pointer-events:none;
  background:repeating-linear-gradient(to top,transparent 0 calc(var(--step) - 1px),color-mix(in srgb,var(--ink) 9%,transparent) calc(var(--step) - 1px) var(--step));
  -webkit-mask-image:linear-gradient(to right,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(to right,transparent,#000 7%,#000 93%,transparent)}
.cf-growth .g{position:relative;z-index:1;min-width:0}
/* the baseline, drawn over the bars so they stand on it */
.cf-growth::after{content:"";position:absolute;z-index:2;left:-9%;right:-9%;top:calc(var(--H) - 1px);height:1px;pointer-events:none;
  background:color-mix(in srgb,var(--ink) 45%,transparent);
  -webkit-mask-image:linear-gradient(to right,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(to right,transparent,#000 7%,#000 93%,transparent)}
.cf-growth .bars{display:flex;align-items:flex-end;gap:clamp(4px,.7vw,8px);height:var(--H);padding-top:28px}
.cf-growth .b{position:relative;flex:1;height:calc(var(--v) / 43 * 100%);border-radius:7px 7px 0 0;box-sizing:border-box;border-top:2px solid var(--c);
  background:linear-gradient(to bottom,color-mix(in srgb,var(--c) var(--a1),transparent),color-mix(in srgb,var(--c) var(--a2),transparent)),var(--bg)}   /* the page colour underneath: the bar keeps its fade, the gridlines stop at its edges */
.cf-growth .b span{position:absolute;left:-8px;right:-8px;bottom:100%;padding-bottom:8px;text-align:center;font:600 clamp(12px,1.3vw,15px)/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink)}
.cf-growth .base .b{--c:var(--soft)}.cf-growth .step .b,.cf-growth .out .b{--c:var(--acc)}
.cf-growth .all{--a1:55%;--a2:4%}.cf-growth .key{--a1:100%;--a2:22%}.cf-growth .base .key{--a1:80%;--a2:12%}
.cf-growth p{margin-top:10px;text-align:center;font:600 12px/1.35 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink)}
@media (max-width:600px){.cf-growth p{font-size:10px}.cf-growth::after{left:-18px;right:-18px}}   /* inside the 20px gutter */
.cf-growth p{margin-top:14px}
.cf-key{display:flex;justify-content:center;gap:24px;margin-top:clamp(28px,3.5vw,44px);font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--body)}
.cf-key i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:8px;vertical-align:-1px;--acc:#6030d8}
.cf-key .all{background:linear-gradient(to bottom,color-mix(in srgb,var(--acc) 55%,transparent),color-mix(in srgb,var(--acc) 20%,transparent));box-shadow:inset 0 2px 0 var(--acc)}
.cf-key .key{background:var(--acc)}
/* the chart sits on the page, like the text: no panel */
.cs-panel.cf-bare{background:transparent;padding:clamp(8px,2vw,24px) 0 0}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cf-growth,:root:not([data-theme="light"]) .cf-key i{--acc:#a58cf5}}
:root[data-theme="dark"] .cf-growth,:root[data-theme="dark"] .cf-key i{--acc:#a58cf5}
/* facts: one per line on a phone, where 3 narrow columns broke the Role line into 7 */
@media (max-width:600px){.cs .cs-facts{grid-template-columns:1fr}.cs .cs-facts div{padding-bottom:0}}
/* the recap */
.cf-close .cf-end{font-size:clamp(34px,5vw,68px);line-height:1.05;letter-spacing:-.022em;max-width:20ch}
.cf-close .cx-stats{--ns:4}
@media (max-width:860px){.cf-close .cx-stats{grid-template-columns:1fr 1fr}}
.cf-recap{margin-top:clamp(32px,4vw,56px);max-width:52ch;font-size:clamp(18px,1.6vw,20px);line-height:1.5;color:var(--ink)}
/* the live prototype: the variables its lifted rules read, on the case's palette */
.cf-proto{--accent:#6030d8;--line:var(--rule);--mut:var(--soft);--h-sans:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;--h-mono:"IBM Plex Mono",ui-monospace,monospace;--h-key:12px;--h-textW:820px;--paper:#fff}
:root[data-theme="dark"] .cf-proto{--accent:#c0abf5}
.cf-proto.protoband .protobox{padding:0!important}
.cf-protopanel{padding:clamp(24px,6vw,88px) clamp(24px,6vw,88px) clamp(32px,5vw,72px);--sad:#fff;--stp:48%;
  background:repeating-linear-gradient(-45deg,color-mix(in srgb,var(--sad) var(--stp),transparent) 0 2.5px,transparent 2.5px 10px),var(--panel)}
:root[data-theme="dark"] .cf-protopanel{--sad:#7C8188;--stp:10%}
.cf-proto .tryrow{margin-top:0}
@media (max-width:760px){.cf-protopanel{padding:24px 0 32px}.cf-proto .protobox{padding:0}
  /* the lifted rules skip rendering screens off view (content-visibility:auto); here the prototype is one screen, keep it drawn */
  .cf-proto .ph{content-visibility:visible}}
"""
HEAD = """<script>/* the lifted prototype keys its dark rules to data-theme on the root, as on the live page: follow the system */
(function(){var m=matchMedia('(prefers-color-scheme: dark)');function s(){document.documentElement.setAttribute('data-theme',m.matches?'dark':'light')}s();if(m.addEventListener)m.addEventListener('change',s)})();</script>
<style>@font-face{font-family:'Inter Proto';font-style:normal;font-weight:100 900;font-display:block;src:url(fonts/Inter-var.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:400;font-display:swap;src:url(fonts/IBMPlexMono-400.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:500;font-display:swap;src:url(fonts/IBMPlexMono-500.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:600;font-display:swap;src:url(fonts/IBMPlexMono-600.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:700;font-display:swap;src:url(fonts/IBMPlexMono-700.woff2) format('woff2')}</style>
"""
K.write_case('confirmo', 'Confirmo · Cesar Garcia', body, tint='#6030d8',
             desc='4x payment success. $135M recovered.',
             css_extra=open(f'{D}/proto/proto.css').read() + CSS, head_extra=HEAD,
             tail_extra=open(f'{D}/proto/proto.js.html').read())
