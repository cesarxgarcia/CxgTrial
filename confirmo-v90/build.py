#!/usr/bin/env python3
"""Confirmo, INDY (2026-12-04, his plan: 3p's structure, v7.13's tweaked lines, pf4's uptick material; spine: _work/spine.md). Forked from confirmo-3p 3p4, itself from confirmo-pf pf4. Before that: problems first, forked from cxg v7.3 (v5 opens Subscriptions: v5 + subs wallets + ready; wireframe + subs design system; prototype). v7.2 (v4 as 3 panels: button stack + screen, timers + desktop, white-label + design system; Subscriptions 2 + 2). v7: the back button as the thread, one release per section (spine: _work/spine.md). v6 working tree at _work/v6wt-build.py. Earlier: v5 at _work/v5-build.py (v4 + white-label in the craft step, v5 wallet first linking to Subscriptions; v4 kept at _work/v4/build-v4.py; v3 at _work/v3/build-v3.py) (Clarus case design, his "I" voice). v2 is kept at _work/v3/build-v2.py.
v3 brief: BRIEF-v3-confirmo.md. Titles + screens tell the story alone; every row of screens shares one height (a desktop
screen keeps it and is wider); source screens only, fresh 3x captures of the live cxd page's HTML screens
(_work/v3/make_img.py); the log section cut; the craft test (v3 vs v4) added; the page ends on a recap.
The Subscriptions prototype is lifted live from the cxd page (proto/, by _work/lift/lift.py) and stays interactive.
Run: python3 confirmo/build.py (from ~/Claude/CxgCases)"""
import os, re, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
K.VERSION = 'v9.0'   # the stamp stays until he ships to cxg live (his rule 2026-12-04)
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
        img = s(n, a)
        if n in RINGS:
            y0, y1 = (v / h for v in RINGS[n])
            img = (f'<div class="cf-rw">{img}<span class="cring" style="top:calc({y0 * 100:.2f}% - var(--rp));'
                   f'height:calc({(y1 - y0) * 100:.2f}% + 2 * var(--rp))"></span></div>')
        return f'<figure style="flex:{w / h:.4f} 1 0%">{img}<figcaption>{c}</figcaption></figure>'
    gn = len(items) - 1 + (len(groups) - 1 if spacer else 0)   # gaps, the spacer counts as one more item
    mw = (f';max-width:calc({match[1]}px * {ar(match[0]):.4f} + {sum(len(g) for g in match[0]) - 1} * var(--g))'
          if match else '')
    sp = f'<div class="cf-sp" style="flex:{spacer:.4f} 1 0%"></div>' if spacer else ''
    return (f'<div class="cf-eq {cls}" style="--sum:{total:.4f};--gn:{gn};--hm:{hmax}px{mw}">'
            + sp.join('<div class="cf-grp">' + ''.join(f(*i) for i in g) + '</div>' for g in groups) + '</div>')

# the live ring's stroke, edge to edge around the whole component: (top, bottom) of the component in source pixels,
# measured; one padding (--rp) out from the screen's sides and from the component's top and bottom
RINGS = {'v1-wf': (125, 230), 'bc-wallet': (1160, 1332), 'hold-next': (1017, 1241)}   # 2 and 3: 30 source px more air top and bottom (his call)

# ---------------------------------------------------------------- top: the synopsis, v4 in all its glory
body = K.top(
    '4x payment success.<br>$135M recovered.',
    'Confirmo processes crypto payments for merchants. $750M a year reached its checkout, on a backend nobody could touch. '
    'I redesigned the flow on top of it. Payment success rose 4x in key markets, from '
    '11% to 43%, and 3x overall, from 9% to 27%: successful payments grew from $68M to $203M a year.',
    [('Role', 'Principal Product Designer'), ('Years', '2025–26'),
     ('Product', 'Checkout'), ('Market', 'B2B2C, crypto payments'), ('Platform', 'Web')])
hero = (eq([[('hero-network', 'Final checkout: Select network, the token held in the button until the buyer goes on',
               '<b>Network.</b> The pick waits in the button.'),
              ('hero-wallet', 'Final checkout: Wallet Connect, Trust Wallet connected, the button ready to pay',
               '<b>Payment.</b> The wallet connected, one tap to pay.'),
              ('hero-paid', 'Final checkout: Paid, with the payment history', '<b>Paid.</b> Safe to close.')]],
           hmax=560, cls='cf-hero2')
        + '<p class="cf-cap">The checkout as it shipped. <a href="https://confirmo.com/resources/demo">Live demo at '
          'confirmo.com</a></p>')
body += kit.panel(hero) + '\n'

# ---------------------------------------------------------------- 1. the 3 problems, v0
TRIO = ('<div class="pf-trio">'
        '<div class="cs-panel"><b>The backend was off limits.</b><span>$750M a year ran through it.</span></div>'
        '<div class="cs-panel"><b>The order was backwards.</b><span>How to pay came last. It should come first.</span></div>'
        '<div class="cs-panel"><b>The back button was missing.</b><span>By the payment screen, the invoice already existed.'
        '</span></div></div>')
body += kit.section(
    kit.block('The checkout had 3 problems, and the backend was behind all of them.',
              'I was Confirmo’s first designer, reporting to the CPO. In week 1 I audited the checkout’s 20+ screens and its '
              'analytics. In week 2 I went through the support tickets with Sales, Engineering, Product and Support. That '
              'turned up 78 problems, and one request above all: a back button on the payment screen.',
              'It couldn’t go back because of one tap. One network tap fired 6 events, and none could be undone: it saved the '
              'pair, locked the rate for 15 minutes, created the invoice, linked an address to it, pushed the buyer to pay, and '
              'showed the address.'),
    TRIO,
    kit.panel(kit.fig(zip([s('v0-token', 'Original checkout: Pay with, a list of tokens'),
                           s('v0-network', 'Original checkout: select network to send USD Coin'),
                           s('v0-payment', 'Original checkout: payment screen with the total, a QR code, the address and Pay from wallet, all on one screen')], [
        '<b>Token.</b> One tap moves on.',
        '<b>Network.</b> A single tap triggers 6 events.',
        '<b>Payment.</b> No way back. Of the 9 in 10 payments lost, 8 were lost here.']), 'cs-3 cf-v0')))

# ---------------------------------------------------------------- the v4 button panel (shown with the layer, section 2)
def stackrow():
    """the cxd v4 layout: the button's 3 states stacked beside the screen it lives on, labels on leader lines"""
    st = (('dock-asleep', 'The button asleep: select token', 'Asleep', 'Says what to pick.'),
          ('dock-waking', 'The button waking: the converted price, select network', 'Waking', 'Shows the converted price.'),
          ('dock-live', 'The button live: amount, token and network', 'Live', 'Amount, token and network, in one line.'))
    lab = lambda h, c, cls='': f'<div class="cf-lab {cls}"><b>{h}</b><span>{c}</span></div>'
    left = ''.join('<div class="cf-lrow"></div>' for _ in st)   # one caption under the panel now, no leader labels
    mid = ''.join(f'<figure>{s(n, a)}</figure>' for n, a, h, c in st)
    return ('<div class="cf-btn"><div class="cf-lcol">' + left + '</div>'
            f'<div class="cf-stack">{mid}</div>'
            '<figure class="cf-scr">' + s('v4-breakdown', 'Payment screen with the full price breakdown open above the button')
            + '</figure><div class="cf-rcol"></div></div>')

# ---------------------------------------------------------------- 2. the answer, up front: the layer, and the v4 button it shows as
body += kit.section(
    kit.block('I left the backend alone, and designed a layer on top of it.',
              'The layer holds the buyer’s tap, and its 6 events, in the front end, and sends it on only when they choose to go '
              'on. The backend sees the flow it always had.',
              'In v4 the button took on 3 jobs. It guided the first picks, held the network tap until the buyer chose to go on, '
              'and kept amount and token in sight to the end, because buyers had been sending wrong amounts and wrong tokens.'),
    kit.panel(stackrow() + '<p class="cf-cap"><b>v4.</b> The button in its 3 states, and the breakdown it opens once the '
              'buyer has picked.</p>'))

# ---------------------------------------------------------------- 3. the bets on a way back: v1 refused, v2 failed, v3 forward
body += kit.section(
    kit.block('I couldn’t give users a back button, so I gave them a forward button.',
              'v1 was a wireframe of 59 fixes. Most were approved. The back button wasn’t: it needed the backend.',
              'v2 shipped the rest, and success rose from 9% to 12%. In place of the back button, I tried breadcrumbs. They '
              'failed: users got a new target to rage click, and crumb 2 was the favourite. My mistake, and the clue: going '
              'back wasn’t the problem. Being pushed was.',
              'So v3 added Next. A network tap only selects, and the buyer moves on when ready. It costs one more tap, and traps '
              'fewer. Success rose to 15%.'),
    kit.panel(eq([[('v1-wf', 'v1, the wireframe: payment details, with a back arrow top left',
                    '<b>v1 · Refused.</b> A back arrow, after the invoice existed.'),
                   ('bc-wallet', 'v2, breadcrumbs: pay from wallet, steps 1 and 2 ticked',
                    '<b>v2 · Failed.</b> Buyers kept tapping crumb 2 to go back.'),
                   ('hold-next', 'v3: network picked, the token held in the button, Next lit',
                    '<b>v3 · Shipped.</b> Next waits until the buyer goes.')]], hmax=640)))

body += kit.section(
    kit.block('v4 kept v3’s flow, and gave it a finished look.',
              'v3’s test results were good, but our CEO wanted more of the brand in it. I disagreed, and compromised: the brand '
              'came back, the new mechanics stayed. That split the mechanics from the look, so in v4 the look could change on '
              'its own. The purple and yellow frame gave way to a white ground, colour held back except for the timers, and '
              'the button became the core of Confirmo’s first design system.',
              'Working isn’t enough for a payment. It has to look like a solid business stands behind it.'),
    kit.panel(eq([[('mp-green', 'White-label checkout in green: Manual Payment, the amount, address and price breakdown',
                    '<b>White-label.</b> All hues derived from a single client primary input.')],
                  [('ds-live', 'Design system board: the Confirmo button in 8 states, buttons, line items, price breakdown and history, payment details, text, dialogs, controls',
                    '<b>Design system.</b> The button, its states, and the parts around it.')]],
                 hmax=640)))

# ---------------------------------------------------------------- 5. the result: v4's rise, and the climb on one chart
def bar(v, cls): return f'<div class="b {cls}" style="--v:{v}"><span>{v}%</span></div>'
RUNGS = ((9, 11, 'base', 'v0 · When I arrived'), (12, 16, 'step', 'v2 · Breadcrumbs'), (15, 24, 'step', 'v3 · Next'),
         (27, 43, 'out', 'v4 · Final look'))
growth = ('<div class="cf-growth" role="img" aria-label="Payment success rate by release. v0, when I arrived: 9% globally, '
          '11% key markets. v2, breadcrumbs: 12% and 16%. v3, Next: 15% and 24%. v4, final look: 27% and 43%.">'
          + ''.join(f'<div class="g {c}"><div class="bars">{bar(a, "all")}{bar(k, "key")}</div><p>{t}</p></div>'
                    for a, k, c, t in RUNGS) + '</div>'
          '<p class="cf-key"><span><i class="all"></i>Globally</span><span><i class="key"></i>Key markets</span></p>')
body += kit.section(
    kit.block('Every release climbed, on a backend that never changed.',
              'Success is the share of payments that reached the checkout and went through. Across all markets it went from 9% '
              'to 15% as v2 and v3 shipped the fixes and Next, then to 27% with v4, the finished release. In the 2 key markets, '
              'where every release went first, it went from 11% to 43%.'),
    kit.panel(growth, cls='cf-bare'))

# ---------------------------------------------------------------- 6. wallet first and Subscriptions, ONE section (v5 + 2 Subscriptions screens + the prototype)
body += kit.section(
    kit.block('The right order, wallet first, never shipped on the checkout. It gave Subscriptions a head start.',
              'Subscriptions was Confirmo’s first new product in almost a decade, launched with Circle and Solana. It started '
              'where the checkout couldn’t go: v5, wallet first. Connect the wallet, and the token with enough to cover the price '
              'is already picked, with its network. Nothing to pick, nothing to go back to. The checkout needed the backend for '
              'it. Subscriptions was built on it from day one.',
              'The head start bought time, and AI bought more. I designed it in under a month, with Claude Code from the PRD to '
              'the first wireframes. Its first AI screens went straight to high fidelity and looked finished, but I couldn’t '
              'vouch for them, so I stepped back: AI laid the PRD’s pieces out as a wireframe, and I built the flow from there.',
              'I prompted the prototype too. Testers went off script, picked a token they had no balance in, and got stuck. '
              'Refresh balances came from that, before launch.'),
    kit.panel(eq([[('wallet-2', 'v5, the wallet-first checkout: MetaMask connected, USDC on Ethereum preselected, Pay with MetaMask',
                    '<b>v5.</b> Token and network, already picked.')],
                  [('subs-wallets', 'Subscriptions: pay using a wallet, MetaMask detected in this browser',
                    '<b>Subscriptions.</b> The wallet comes first.'),
                   ('subs-ready', 'Subscriptions: USDC on Ethereum set, Confirm in MetaMask',
                    '<b>Ready.</b> Token and network set from the balances. One signature covers today and every month.')]],
                 hmax=560, spacer=0.2328)),   # the air between v5 and Subscriptions, as v7 had it
    kit.panel('<div class="protoband cf-proto">' + re.sub(r'<p class="hint">.*?</p>|<div class="ctl">.*?</div>', '', open(f'{D}/proto/proto.html').read(), flags=re.S) + '</div>', cls='cf-protopanel'))

# ---------------------------------------------------------------- 7. the close: a recap, type-led
body += kit.section(
    kit.block('The back button never shipped. The fix did.',
              'A layer the backend never saw. A button that waited for the buyer. A finished look that made it safe to pay. '
              'Each release built on the last, and Subscriptions started from v5, the one I couldn’t ship.',
              'Users never needed to go back. They needed not to be pushed.'), cls='cs-last')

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
/* the 3 problems: three panels of their own, no numbers */
.pf-trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.6vw,20px);margin-top:clamp(32px,5vw,64px)}
.pf-trio .cs-panel{margin:0;padding:clamp(24px,3vw,40px);display:flex;flex-direction:column;gap:12px}
.pf-trio b{font-size:clamp(21px,2vw,26px);line-height:1.2;font-weight:600;color:var(--ink);letter-spacing:-.01em}
.pf-trio span{font-size:15px;line-height:1.5;color:var(--body)}
@media (max-width:700px){.pf-trio{grid-template-columns:1fr}}
/* facts: columns as wide as their words, spread across the row */
@media (min-width:901px){.cs .cs-facts{grid-template-columns:repeat(var(--nf),auto);justify-content:space-between}}
/* the live page's annotation rings, on the bets row */
.cf-rw{position:relative}
.cf-rw{--rp:10px}@media (max-width:600px){.cf-rw{--rp:5px}}
.cring{position:absolute;left:calc(-1 * var(--rp));right:calc(-1 * var(--rp));box-sizing:border-box;border-radius:8px;z-index:6;pointer-events:none;
  /* a very thin glass slab over the component: clear (no frost), a slight purple tint, a hairline edge that catches the light */
  background:rgba(96,48,216,.07);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 1px 2px rgba(40,20,90,.06),0 8px 24px -12px rgba(96,48,216,.18)}
.cring::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;
  background:linear-gradient(115deg,rgba(96,48,216,.42) 0%,rgba(255,255,255,.9) 14%,rgba(96,48,216,.32) 30%,rgba(96,48,216,.28) 70%,rgba(255,255,255,.8) 86%,rgba(96,48,216,.42) 100%);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);mask-composite:exclude}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cring{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}}
:root[data-theme="dark"] .cring{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}
/* the recap */
.cf-close .cf-end{font-size:clamp(34px,5vw,68px);line-height:1.05;letter-spacing:-.022em;max-width:20ch}
.cf-close .cx-stats{--ns:4}
@media (max-width:860px){.cf-close .cx-stats{grid-template-columns:1fr 1fr}}
.cf-recap{margin-top:clamp(32px,4vw,56px);max-width:52ch;font-size:clamp(18px,1.6vw,20px);line-height:1.5;color:var(--ink)}

/* v8 prototype: the loop's states beside the one big screen (proto-loop.js), Failed and Support under a divider; no strip, no R and F */
@media (min-width:761px){
  .cf-proto .pr.stp .pinfo,.cf-proto .pr.stp .steps,.cf-proto .pr.stp .pbtns{display:none!important}
  .cf-proto .pr.stp{align-items:center}
  .cf-pl{grid-column:2;grid-row:1;align-self:center;justify-self:start;max-width:440px;display:flex;flex-direction:column;gap:32px}}
@media (max-width:760px){
  .cf-proto .pr.stp .pinfo,.cf-proto .pr.stp .steps{display:none!important}
  .cf-pl{display:flex;flex-direction:column;gap:24px;padding:32px var(--mb,22px) 0}}
.cf-pl-list{position:relative;display:flex;flex-direction:column}
/* the highlight: one soft block that travels to the state in play, as the selected step on Penfold */
.cf-pl-hl{position:absolute;left:16px;right:0;top:0;height:0;opacity:0;border-radius:14px;pointer-events:none;
  background:color-mix(in srgb,var(--accent) 7%,transparent);
  transition:top .5s cubic-bezier(.2,.7,.2,1),height .5s cubic-bezier(.2,.7,.2,1),opacity .3s}
:root[data-theme="dark"] .cf-pl-hl{background:color-mix(in srgb,var(--accent) 12%,transparent)}
.cf-pl-row{position:relative;z-index:1}
.cf-pl-row:not(.br)+.cf-pl-row.br{margin-top:33px}   /* the air the divider had, without the divider */
.cf-pl-row{all:unset;box-sizing:border-box;display:flex;flex-direction:column;gap:4px;padding:16px 22px 16px 40px;cursor:pointer;
  border-left:2px solid var(--rule);transition:border-color .36s cubic-bezier(.2,.7,.2,1)}
.cf-pl-row:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cf-pl-t{font:600 18px/1.3 Inter,sans-serif;letter-spacing:-.01em;color:var(--soft);transition:color .36s cubic-bezier(.2,.7,.2,1)}
.cf-pl-b{font:400 15px/1.45 Inter,sans-serif;color:var(--soft);opacity:.8;transition:opacity .36s cubic-bezier(.2,.7,.2,1)}
.cf-pl-row:hover .cf-pl-t{color:var(--ink)}
.cf-pl-row.on{border-left-color:var(--accent)}.cf-pl-row.on .cf-pl-t{color:var(--ink)}.cf-pl-row.on .cf-pl-b{opacity:1}
.cf-pl-div{border:0;border-top:1px solid var(--rule);margin:16px 0 16px 16px}
.cf-proto .stage{position:relative}
.cf-proto .pr.stp{position:relative}
.cf-pl-sb{all:unset;box-sizing:border-box;position:absolute;top:0;right:0;z-index:5;display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:9px 16px;
  border-radius:999px;font:500 13px/1 Inter,sans-serif;color:var(--ink);cursor:pointer;
  /* purple glass: a see-through accent tint, blurred behind, a light rim */
  border:1px solid rgba(96,48,216,.22);background:rgba(96,48,216,.08);color:#4a22b8;
  -webkit-backdrop-filter:blur(8px) saturate(1.3);backdrop-filter:blur(8px) saturate(1.3);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.55);transition:background .3s,border-color .3s}
:root[data-theme="dark"] .cf-pl-sb{background:rgba(192,171,245,.1);border-color:rgba(192,171,245,.28);color:#d6c9fa;box-shadow:inset 0 1px 0 rgba(255,255,255,.1)}
.cf-pl-sb:hover{background:rgba(96,48,216,.13);border-color:rgba(96,48,216,.32)}
.cf-pl-sb svg{fill:currentColor;flex:none}.cf-pl-sb svg[fill="none"]{fill:none}
.cf-pl-sb:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cf-sb-dot{width:7px;height:7px;border-radius:50%;background:var(--accent);animation:cfsb 1.6s ease-in-out infinite}
@keyframes cfsb{50%{opacity:.35}}
@media (max-width:760px){.cf-pl-sb{position:static;align-self:flex-start}}
@media (hover:hover){.cf-proto .stage{cursor:none}}
.cf-idle{position:absolute;z-index:59;width:46px;height:46px;margin:-23px 0 0 -23px;pointer-events:none;opacity:0;transition:opacity .5s}
.cf-idle.on{opacity:1}
/* ripples on a pond: a ring leaves the centre, widens and fades; the next follows */
.cf-idle::before,.cf-idle::after{content:"";position:absolute;inset:0;border-radius:50%;opacity:0;transform:scale(.3);
  border:1.5px solid rgba(96,48,216,.26);background:rgba(96,48,216,.06)}
.cf-idle.on::before{animation:cfrip 4.7s infinite,cfripo 4.7s infinite}   /* one ring at a time: 3.6s out, then a 1.1s beat of nothing */
@keyframes cfrip{0%{transform:scale(.35);animation-timing-function:cubic-bezier(.33,0,.25,1)}75.86%,100%{transform:scale(1.35)}}
@keyframes cfripo{0%{opacity:0;animation-timing-function:cubic-bezier(.33,0,.25,1)}22.76%{opacity:.5;animation-timing-function:cubic-bezier(.33,0,.25,1)}75.86%,100%{opacity:0}}
.cf-cur{position:absolute;left:0;top:0;z-index:61;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;pointer-events:none;opacity:0;
  background:rgba(96,48,216,.15);box-shadow:0 0 0 1.5px rgba(96,48,216,.26);transition:opacity .2s}
.cf-cur.on{opacity:1}
.cf-cur.press::after{content:"";position:absolute;inset:0;border-radius:50%;background:rgba(96,48,216,.3);animation:cfpress .5s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes cfpress{0%{transform:scale(.6);opacity:1}100%{transform:scale(1.6);opacity:0}}
.cf-tap{position:absolute;left:0;top:0;z-index:60;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;pointer-events:none;opacity:0;
  background:rgba(96,48,216,.15);box-shadow:0 0 0 1.5px rgba(96,48,216,.26);will-change:transform,opacity}
/* the live prototype: the variables its lifted rules read, on the case's palette */
.cf-proto{--accent:#6030d8;--line:var(--rule);--mut:var(--soft);--h-sans:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;--h-mono:"IBM Plex Mono",ui-monospace,monospace;--h-key:12px;--h-textW:820px;--paper:#fff}
:root[data-theme="dark"] .cf-proto{--accent:#c0abf5}
.cf-proto.protoband .protobox{padding:0!important}
.cf-protopanel{padding:clamp(24px,6vw,88px) clamp(24px,6vw,88px) clamp(32px,5vw,72px);--sad:#fff;--stp:48%;
  background:var(--panel)}
.cf-proto .tryrow,:root[data-theme="dark"] .cf-proto .tryrow{background:transparent}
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
K.ORDER = [('confirmo-v90' if a == 'confirmo' else a, n) for a, n in K.ORDER]
K.write_case('confirmo-v90', 'Confirmo · Cesar Garcia', body, tint='#6030d8',
             desc='4x payment success. $135M recovered.',
             css_extra=open(f'{D}/proto/proto.css').read() + CSS, head_extra=HEAD,
             tail_extra=open(f'{D}/proto/proto.js.html').read() + '<script>' + open(f'{D}/proto-loop.js').read() + '</script>')
