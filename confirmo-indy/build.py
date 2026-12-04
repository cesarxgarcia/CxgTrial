#!/usr/bin/env python3
"""Confirmo, INDY (2026-12-04, his plan: 3p's structure, v7.13's tweaked lines, pf4's uptick material; spine: _work/spine.md). Forked from confirmo-3p 3p4, itself from confirmo-pf pf4. Before that: problems first, forked from cxg v7.3 (v5 opens Subscriptions: v5 + subs wallets + ready; wireframe + subs design system; prototype). v7.2 (v4 as 3 panels: button stack + screen, timers + desktop, white-label + design system; Subscriptions 2 + 2). v7: the back button as the thread, one release per section (spine: _work/spine.md). v6 working tree at _work/v6wt-build.py. Earlier: v5 at _work/v5-build.py (v4 + white-label in the craft step, v5 wallet first linking to Subscriptions; v4 kept at _work/v4/build-v4.py; v3 at _work/v3/build-v3.py) (Clarus case design, his "I" voice). v2 is kept at _work/v3/build-v2.py.
v3 brief: BRIEF-v3-confirmo.md. Titles + screens tell the story alone; every row of screens shares one height (a desktop
screen keeps it and is wider); source screens only, fresh 3x captures of the live cxd page's HTML screens
(_work/v3/make_img.py); the log section cut; the craft test (v3 vs v4) added; the page ends on a recap.
The Subscriptions prototype is lifted live from the cxd page (proto/, by _work/lift/lift.py) and stays interactive.
Run: python3 confirmo/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
K.VERSION = None   # indy4 (indy2 lede back, no crit run); indy3: stamp hidden on this page, his call 2-12-04 (16 crit flags)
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

# ---------------------------------------------------------------- top: the synopsis, v4 in all its glory
body = K.top(
    '4x payment success.<br>$135M recovered.',
    'Confirmo processes crypto payments for merchants. $750M a year reached its checkout, and 9 in 10 payments failed, '
    'on a backend nobody could touch. One tap locked buyers in, with no way back. I designed a layer in the front end that '
    'let them choose when to go on, and a checkout around one button. Payment success, the share of payments that '
    'reached the checkout and went through, rose 4x in key markets, from 11% to 43%, and 3x overall, from 9% to 27%: '
    'from $68M to $203M a year. The ideal order, wallet first, needed the backend, so it became the base of Confirmo’s '
    'next product, Subscriptions.',
    [('Role', 'Principal Product Designer'), ('Years', '2025–26'),
     ('Product', 'Checkout'), ('Market', 'B2B2C, crypto payments'), ('Platform', 'Web')])
hero = (eq([[('desktop', 'Final checkout on desktop: the payment screen, wider, with the details on a tinted panel',
              '<b>Desktop.</b> The payment, wider.')],
            [('v4-processing', 'Final checkout: processing, the payment history live under the button',
              '<b>Processing.</b> Every step in sight.'),
             ('v4-paid', 'Final checkout: Paid, with the payment history', '<b>Paid.</b> Safe to close.')]],
           hmax=560, cls='cf-hero2')
        + '<p class="cf-cap">The checkout as it shipped. <a href="https://confirmo.com/resources/demo">Live demo at '
          'confirmo.com</a></p>')
body += kit.panel(hero) + '\n'

# ---------------------------------------------------------------- 1. the 3 problems, v0
TRIO = ('<ol class="pf-trio">'
        '<li><b>The backend: off limits.</b><span>$750M a year ran through it. Rebuilding it mid-flight was a risk nobody '
        'would take.</span></li>'
        '<li><b>The order: backwards.</b><span>Buyers picked a token and a network first, and how to pay last. '
        'The last pick should have come first.</span></li>'
        '<li><b>The back button: missing.</b><span>By the payment screen, the invoice existed. Going back could break '
        'the payment.</span></li></ol>')
body += kit.section(
    kit.block('The checkout had 3 problems, and the backend was behind all of them.',
              'I was Confirmo’s first designer, reporting to the CPO. In week 1 I audited the checkout’s 20+ screens and its '
              'analytics. In week 2 I went through the support tickets with Sales, Engineering, Product and Support. That '
              'turned up 78 problems, and one request above all: a back button on the payment screen.',
              'The flow had 3 steps: pick a token and a network, pay, see the result. Of the payments that reached it, 9 in 10 '
              'failed: $682M of $750M a year. One network tap fired 6 events, and none could be undone: it saved the pair, '
              'locked the rate for 15 minutes, created the invoice, linked an address to it, pushed the buyer to pay, and '
              'showed the address.'),
    kit.panel(TRIO, cls='pf-triop'),
    kit.panel(kit.fig(zip([s('v0-token', 'Original checkout: Pay with, a list of tokens'),
                           s('v0-network', 'Original checkout: select network to send USD Coin'),
                           s('v0-payment', 'Original checkout: payment screen with the total, a QR code, the address and Pay from wallet, all on one screen')], [
        '<b>Token.</b> One tap moves on.',
        '<b>Network.</b> One tap fires all 6 events.',
        '<b>Payment.</b> No way back. Of the 9 in 10 payments lost, 8 were lost here.']), 'cs-3 cf-v0')))

# ---------------------------------------------------------------- 2. the answer: the layer, v4, before and after, the chart
def bar(v, cls): return f'<div class="b {cls}" style="--v:{v}"><span>{v}%</span></div>'
RUNGS = ((9, 11, 'base', 'v0 · When I arrived'), (12, 16, 'step', 'v2 · Breadcrumbs'), (15, 24, 'step', 'v3 · Next'),
         (27, 43, 'out', 'v4 · Final look'))
growth = ('<div class="cf-growth" role="img" aria-label="Payment success rate by release. v0, when I arrived: 9% globally, '
          '11% key markets. v2, breadcrumbs: 12% and 16%. v3, Next: 15% and 24%. v4, final look: 27% and 43%.">'
          + ''.join(f'<div class="g {c}"><div class="bars">{bar(a, "all")}{bar(k, "key")}</div><p>{t}</p></div>'
                    for a, k, c, t in RUNGS) + '</div>'
          '<p class="cf-key"><span><i class="all"></i>Globally</span><span><i class="key"></i>Key markets</span></p>')
body += kit.section(
    kit.block('I couldn’t touch the backend, so I designed a layer on top of it.',
              'The layer lives in the front end. It holds the buyer’s tap, and sends it on only when they choose to go on, so '
              'the backend sees the flow it always had. My concept, built by our 3 front-end engineers. Around it, one button '
              'came to carry the whole checkout.',
              'Every release climbed, on a backend that never changed.'),
    kit.panel(kit.fig(zip([s('v4-token', 'Final checkout: select token, the button asks for a token'),
                           s('v4-network', 'Final checkout: select network, the button shows the converted price'),
                           s('v4-payment', 'Final checkout: payment screen, the total held in the button')], [
        '<b>Token.</b> The button says what to pick.',
        '<b>Network.</b> A tap only selects. The button holds it, with the price.',
        '<b>Payment.</b> The total stays in the button, to the end.']), 'cs-3')),
    kit.panel(growth, cls='cf-bare'))

# ---------------------------------------------------------------- 3. the bets on a way back: v1 refused, v2 failed, v3 forward
body += kit.section(
    kit.block('I couldn’t give users a back button, so I gave them a forward button.',
              'v1 was a wireframe, painted yellow so it could never ship, with each of 59 fixes tied to a problem from the '
              'audit. Most passed. The ones that touched the backend failed, and the back button was one of them.',
              'v2 shipped everything that passed, to our 2 key markets first. At 9%, moving the needle mattered more than '
              'knowing what moved it. Success rose to 12%. In place of the back button, I tried breadcrumbs. They failed: '
              'users got a new target to rage click, and crumb 2 was the favourite. My mistake, and the clue: going back '
              'wasn’t the problem. Being pushed onto the payment screen was.',
              'So v3, the layer’s first release, dropped the way back and added Next. A network tap only selects, and the '
              'buyer moves on when ready. Success rose to 15%.'),
    kit.panel(eq([[('y-back', 'v1, the yellow wireframe: payment details, with a back arrow top left',
                    '<b>v1 · Refused.</b> A back arrow. By this screen, the invoice existed.'),
                   ('bc-wallet', 'v2, breadcrumbs: pay from wallet, steps 1 and 2 ticked',
                    '<b>v2 · Failed.</b> Breadcrumbs. Users kept tapping 2 to go back.'),
                   ('hold-next', 'v3: network picked, the token held in the button, Next lit',
                    '<b>v3 · Shipped.</b> No way back. Next waits until the buyer goes.')]], hmax=640)))

# ---------------------------------------------------------------- 4. v4: the button, the extra tap, the finished look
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
    kit.block('The forward button took on 3 jobs, and carried the whole checkout.',
              'In v4 the button took on 3 jobs. It guided the first picks, absorbed the push, and kept amount and token in '
              'sight to the end, because buyers had been sending wrong amounts and wrong tokens. It costs one more tap, and '
              'traps fewer. First-time buyers got stuck less, and repeat buyers learned the move.',
              'v3’s test results were good, but our CEO wanted more of the brand in it. I disagreed, and compromised: the brand '
              'came back, the new mechanics stayed. That split the mechanics from the look, so in v4 the look could change on '
              'its own. The purple and yellow frame gave way to a white ground, colour held back except for the timers, and '
              'the button became the core of Confirmo’s first design system. Working isn’t enough for a payment. It has to look '
              'like a solid business stands behind it. Within days of v4, success rose from 15% to 27%.'),
    kit.panel(stackrow()),
    kit.panel(eq([[('timers', 'Payment screen with a timer warning on top and a red timer under the button',
                    '<b>Timers.</b> The one place colour shouts. I traded restraint for assurance.')],
                  [('ds-states', 'Design system: the Confirmo button in its 8 states, from select token to done',
                    '<b>Design system.</b> The button’s 8 states, from the first pick to paid.')]],
                 hmax=560)))

# ---------------------------------------------------------------- 5. the wrap-up: wallet first, Subscriptions, AI, the prototype
body += kit.section(
    kit.block('The real answer to the order was wallet first. It gave Subscriptions a head start.',
              'v5 put the last pick first. Connect the wallet, and the most used token with enough to cover the price is '
              'already loaded, with its network. Nothing to pick, nothing to go back to. The checkout needed the '
              'backend for it, so it never shipped there.',
              'Subscriptions was Confirmo’s first new product in almost a decade, launched with Circle and Solana, and built '
              'wallet first from day one. I designed it in under a month, with Claude Code from the PRD to the first '
              'wireframes. Its first AI screens went straight to high fidelity and looked finished, but I couldn’t vouch for '
              'them, so I stepped back: AI laid the PRD’s pieces out as a wireframe, and I built the flow from there. I prompted '
              'the prototype too, and the time AI saved went into making it real enough that testers went off script: '
              'internal users and a merchant picked a token they had no balance in, and got stuck. Refresh balances came '
              'from that, before launch.',
              'The prototype below runs the whole flow, from choosing a wallet to activated.'),
    kit.panel(eq([[('wallet-2', 'v5, the wallet-first checkout: MetaMask connected, USDC on Ethereum preselected, Pay with MetaMask',
                    '<b>v5, the checkout.</b> Wallet connected, token and network already picked. Never shipped.')],
                  [('wf-1', 'Subscriptions wireframe from the PRD: select payment, balances per chain',
                    '<b>Wireframe.</b> AI laid out the PRD’s pieces. I built the flow from there.'),
                   ('subs-ready', 'Subscriptions: USDC on Ethereum set, Confirm in MetaMask',
                    '<b>Shipped.</b> Token and network set from the balances.')]],
                 hmax=560, spacer=0.2328)),
    kit.panel('<div class="protoband cf-proto">' + open(f'{D}/proto/proto.html').read() + '</div>', cls='cf-protopanel'),
    cls='cs-last')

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
/* the 3 problems: one line each, numbered in mono */
.pf-trio{list-style:none;margin:0 auto;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(24px,4vw,56px);max-width:1000px;counter-reset:p}
.pf-trio li{counter-increment:p;display:flex;flex-direction:column;gap:10px}
.pf-trio li::before{content:counter(p);font:600 13px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--tint,#6030d8)}
.pf-trio b{font-size:clamp(19px,1.8vw,22px);line-height:1.25;font-weight:600;color:var(--ink)}
.pf-trio span{font-size:15px;line-height:1.5;color:var(--body)}
@media (max-width:700px){.pf-trio{grid-template-columns:1fr;gap:28px}}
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
K.ORDER = [('confirmo-indy' if a == 'confirmo' else a, n) for a, n in K.ORDER]
K.write_case('confirmo-indy', 'Confirmo · Cesar Garcia', body, tint='#6030d8',
             desc='4x payment success. $135M recovered.',
             css_extra=open(f'{D}/proto/proto.css').read() + CSS, head_extra=HEAD,
             tail_extra=open(f'{D}/proto/proto.js.html').read())
