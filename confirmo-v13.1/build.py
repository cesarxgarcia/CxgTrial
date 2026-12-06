#!/usr/bin/env python3
"""Confirmo v10 (2026-12-05): HIS puzzle of v8.2 (28 strong) and v9.1 (20), plus v7.2's Subscriptions slice (v7.2 = 30, the boss).
Order, his words: v9 hero; v8 v0 section; v8's layer + forward button merged into one; the evos to the button (v9's ringed
row); the v4 button (v8); v4 overall and its look (v9); the metrics (v9 chart); Subscriptions via v5 (v8); 2 wireframes +
2 finals (v7.2: select and activated); the prototype (v9); the close (v9). Visually this is it; the copy is fine-tuned next
by MakeCS (no rebuild). Parts list: _work/parts.md.
Run: python3 confirmo-v13.1/build.py (from ~/Claude/CxgCases)"""
import os, re, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
K.VERSION = 'v13.1'
POSTITS = False   # v13 word review: numbered post-its on every copy block (his call 2026-12-06); False removes them   # the stamp stays until he ships to cxg live (his rule 2026-12-04)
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
        if n == 'ds-board':   # the board on the rings' glass (his call 2026-12-05); on dark its own dark capture, type on the plate made light
            dk = s('ds-board-dark', '').replace('class="cs-shot"', 'class="cs-shot cf-dk" aria-hidden="true"', 1)
            img = f'<div class="cf-glass">{img}{dk}</div>'
        return f'<figure style="flex:{w / h:.4f} 1 0%">{img}' + (f'<figcaption>{c}</figcaption>' if c else '') + '</figure>'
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
    '3x payment success.<br><em>$135M recovered.</em>',   # v12: the second line in the live page's purple gradient
    'I redesigned the checkout of Confirmo, a $750M-a-year crypto payments processor, iterating release after release '
    'on a backend that couldn’t be changed.',
    [('Role', 'Principal Product Designer'), ('Years', '2025–26'),
     ('Product', 'Checkout'), ('Market', 'B2B2C, crypto payments'), ('Platform', 'Web')])
hero = (eq([[('hero-network', 'Final checkout: Select network, the token held in the button until the buyer goes on',
               ''),
              ('hero-wallet', 'Final checkout: Wallet Connect, Trust Wallet connected, the button ready to pay',
               ''),
              ('hero-paid', 'Final checkout: Paid, with the payment history', '')]],
           hmax=798, cls='cf-hero2')   # as large as the panel allows, same gaps and padding; capped at the proto's 367px (his call 2026-12-05)
        + '<p class="cf-cap cf-demo"><a class="cf-tag" href="https://confirmo.com/resources/demo" target="_blank" rel="noopener">'
          'Live demo at confirmo.com'
          '<svg width="15" height="15" viewBox="0 0 15 15" fill="none" aria-hidden="true"><path d="M4 11L11 4M5.5 4H11v5.5" '
          'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a></p>')
body += kit.panel(hero) + '\n'

# ---------------------------------------------------------------- 1. the 3 problems, v0 (v8.2)
TRIO = ('<div class="pf-trio">'
        '<div class="cs-panel"><b>The backend was off limits.</b><span>The whole company ran on it.</span></div>'
        '<div class="cs-panel"><b>The order was backwards.</b><span>How to pay came last. It should come first.</span></div>'
        '<div class="cs-panel"><b>Buyers got stuck.</b><span>Pushed to payment on network selection. There was a mismatch, and no recourse.'
        '</span></div></div>')
body += kit.section(
    kit.block('The checkout had 3 problems, and the backend was behind all of them.',
              'I was Confirmo’s first designer, working directly with the CPO and the front-end team. I started by auditing the'
              ' product myself: one flow, 3 key steps, and on those alone I noted 60+ issues. Workshops with every team '
              'confirmed them, turned up other areas that needed help, and lined the work up with the business. A deep dive '
              'into the support tickets added another layer of validation, and a few more issues to take on. 78 issues in all, '
              'and one clear priority, by far the biggest: buyers pushed and stuck at payment, with no way back and no way to '
              'change their pick.',
              'The checkout couldn’t go back because of one tap. The buyer asked for one thing, a network, and that tap fired 6'
              ' events, none of which could be undone: it saved the pair, locked the rate for 15 minutes, created the invoice, '
              'linked an address to it, pushed the buyer to pay, and showed the address.'),
    TRIO,
    kit.panel(kit.fig(zip([s('v0-token', 'Original checkout: Pay with, a list of tokens'),
                           s('v0-network', 'Original checkout: select network to send USD Coin'),
                           s('v0-payment', 'Original checkout: payment screen with the total, a QR code, the address and Pay from wallet, all on one screen')], [
        '<b>Token.</b> One tap moves on.',
        '<b>Network.</b> One tap fires all 6 events.',
        '<b>Payment.</b> No way back. 80% of all payments were lost here.']), 'cs-3 cf-v0')))

# ---------------------------------------------------------------- 2. the layer IS the forward button: v1 refused, v2 failed, v3 Next (v8.2's 2 sections in one; v9's ringed row)
body += kit.section(
    kit.block('I couldn’t give users a back button, so I gave them a forward button.',
              'Only 9% of payments went through, so v1 had to climb out of that hole fast. I wireframed 59 solutions for review'
              ' and approval. A more thorough redesign needed more time with the product. The biggest fix would have been a '
              'back button to free stuck users. But unlike most of v1, it clashed with the backend, and rebuilding that '
              'mid-flight was a risk nobody would take. Whatever I changed had to keep the flow’s sequence.',
              'v1 defined what could and couldn’t be done, and I started v2 right away to address all feedback and constraints.'
              ' When it shipped, success rose from 9% to 12%. In place of the back button, I tried a breadcrumb trail. It kept '
              'the sequence and showed every step, but failed: past a step, buyers could see its crumb and couldn’t tap it, a '
              'new target to rage click. Crumb 2 was the favourite. My mistake, and the clue: going back wasn’t the problem. '
              'Being pushed was.',
              'v3 built on v2, refined the flow and added the Forward button. It stopped users from being pushed, and success '
              'rose to 18%.'),
    kit.panel(eq([[('v1-wf', 'v1, the wireframe: payment details, with a back arrow top left',
                    '<b>v1 · Refused.</b> A back arrow, after the invoice existed.'),
                   ('bc-wallet', 'v2, breadcrumbs: pay from wallet, steps 1 and 2 ticked',
                    '<b>v2 · Failed.</b> Buyers kept tapping crumb 2 to go back.'),
                   ('hold-next', 'v3: network picked, the token held in the button, Next lit',
                    '<b>v3 · Shipped.</b> Next waits until the buyer goes on.')]], hmax=640)))

# ---------------------------------------------------------------- 3. the v4 button (v8.2: the 3 states on leader lines, the drawer)
def stackrow():
    """the cxd v4 layout: the button's 3 states stacked beside the screen it lives on, labels on leader lines (one set of
    labels at every width: no hidden copies)"""
    st = (('dock-asleep', 'The button asleep: select token', 'Asleep', 'Says what to pick.'),
          ('dock-waking', 'The button awake: the converted price, select network', 'Awake', 'Shows the converted price.'),
          ('dock-live', 'The button live: amount, token and network', 'Live', 'Amount, token and network, in one line.'))
    lab = lambda h, c, cls='': f'<div class="cf-lab {cls}"><b>{h}</b><span>{c}</span></div>'
    left = ''.join(f'<div class="cf-lrow">{lab(h, c)}</div>' for _, _, h, c in st)
    mid = ''.join(f'<figure>{s(n, a)}</figure>' for n, a, h, c in st)
    return ('<div class="cf-btn"><div class="cf-lcol">' + left + '</div>'
            f'<div class="cf-stack">{mid}</div>'
            '<figure class="cf-scr">' + s('v4-breakdown', 'Payment screen with the full price breakdown open above the button')
            + '</figure>'
            '<div class="cf-rcol">' + lab('Drawer control', 'Opens the full breakdown.', 'r') + '</div></div>')

def btn_proto():
    """v11.1: the v4 checkout as a live loop (proto4/, built by _work/v4loop/build_loop.py), laid out like the
    Subscriptions prototype: the screen on the left; on the right the glass tag and the button's 4 states as stubs
    (razor-cut top, round bottom, no Safari bar), each with its line; the one in play is lit, a click jumps to it"""
    st = (('asleep', 'The button asleep: select token', 'Asleep', 'Says what to pick.'),
          ('waking', 'The button awake: the converted price, select network', 'Awake', 'Shows the converted price.'),
          ('live', 'The button live: amount, token and Solana network', 'Live', 'Amount, token and network, in one line.'),
          ('drawer', 'The button on the payment screen: amount, token and network, with the (i) that opens the breakdown', 'Drawer control', 'Opens the full breakdown.'))
    rows = ''.join(f'<button type="button" class="cfb-row{" on" if i == 0 else ""}" data-n="{i + 1}">'
                   f'<span class="cfb-cut"><img class="cfb-stub" src="img/stub-{k}.webp" alt="{a}" width="1206" height="492" loading="lazy"></span>'
                   f'<span class="cfb-tx"><span class="cfb-t">{h}</span><span class="cfb-b">{c}</span></span></button>'
                   for i, (k, a, h, c) in enumerate(st))
    return ('<div class="cfb"><div class="cfb-stage"><div class="cfb-phone"><iframe class="cfb-if" src="proto4/index.html" '
            'title="The v4 checkout, a live prototype: tap the screen to try it" loading="lazy"></iframe></div>'
            '<p class="cfb-warn" role="status">Action disabled</p></div>'
            '<div class="cfb-side"><button type="button" class="cfb-sb"><i class="cfb-dot"></i><span>Playing</span></button>'
            f'<div class="cfb-list">{rows}</div></div></div>')

body += kit.section(
    kit.block('The forward button took on 3 jobs, and carried the whole checkout.',
              'For the Forward button, I built an abstraction layer in the front end. It saved the buyer’s actions without '
              'triggering the backend, and kept them on the selection screen. Buyers now had time to see a preview of the '
              'cost and change their pick if they needed to, without being pushed to payment, which gave them agency over '
              'that move. On tap, the layer released the captive data and triggered the same 6 events as before, so the '
              'backend was blind to any changes.',
              'So the button had 3 jobs. It kept the amount to pay in sight, built step by step from the buyer’s token and '
              'network, because buyers had been sending wrong amounts and wrong tokens. It held their pick. And pressing it '
              'confirmed they were ready to go on. Once on payment, the backend took over and buyers were still stuck: no '
              'design could free them. But they only got there when they meant to, and significantly fewer felt the need to '
              'abort. On key markets, we were now, for the first time, above industry average with 29% completions.'),
    kit.panel(btn_proto(), cls='cf-protopanel'))

# ---------------------------------------------------------------- 4. v4 overall: the finished look (v9)
body += kit.section(
    kit.block('v4 kept v3’s mechanics and made the checkout feel safe to pay. Success rose from 18% to 27%.',
              'Live traffic proved v3 worked, but not its aesthetics. Our CEO wanted more of the brand in it. I disagreed, '
              'but compromised: the brand colours returned. That split the mechanics from the look. But for new users, looks '
              'are a key factor in trusting a payment, and v3 was dated and too colourful. Buyers arrived from the merchant’s'
              ' site, in the merchant’s own colours, and landing in v3 made some feel like they might have been hijacked.',
              'On v4, I polished and tuned every component with the goal to give it a finished, more secure look, something I'
              ' learned developing brands for traditional banks as a graphic designer. The purple and yellow frame gave way '
              'to a white ground, with only a hint of the accent. The jump from the merchant’s site felt smaller. The button '
              'became the core of Confirmo’s design system, built for reuse and efficiency: a few components doing the '
              'job of many. In key markets, success reached 43%.'),
    kit.panel(eq([[('mp-green', 'White-label checkout in green: Manual Payment, the amount, address and price breakdown',
                    '<b>White-label.</b> Every colour comes from one client colour.')],
                  [('ds-board', 'Design system board: the Confirmo button in 8 states, buttons, line items and controls',
                    '<b>Design system.</b> The button, its states, and the parts around it.')]],
                 hmax=640)))

# ---------------------------------------------------------------- 5. the metrics: every release climbed (v9)
def bar(v, cls): return f'<div class="b {cls}" style="--v:{v}"><span>{v}%</span></div>'
RUNGS = ((9, 11, 'base', 'v0'), (12, 16, 'step', 'v2'), (18, 29, 'step', 'v3'),
         (27, 43, 'out', 'v4'))
growth = ('<div class="cf-growth" role="img" aria-label="Payment success rate by release. v0, when I arrived: 9% globally, 11% key markets. v2, breadcrumbs: 12% and 16%. v3, Next: 18% and 29%. v4, finished: 27% and 43%.">'
          + ''.join(f'<div class="g {c}"><div class="bars">{bar(a, "all")}{bar(k, "key")}</div><p>{t}</p></div>'
                    for a, k, c, t in RUNGS) + '</div><p class="cf-key"><span><i class="joined"></i>When I joined</span><span><i class="all"></i>All markets</span><span><i class="key"></i>Key markets</span></p>')
body += kit.section(
    kit.block('Every release climbed, on a backend that never changed.',
              'Success is the share of successfully completed payments. Every release raised it: 3x across all markets, from '
              '9% to 27%, and 4x in the 2 key markets, where every release went first, from 11% to 43%. Same $750M a year, '
              'same mix of merchants, and what went through grew from $68M to $203M: $135M a year recovered.'),
    kit.panel(growth, cls='cf-bare'))

# ---------------------------------------------------------------- 6. Subscriptions, via v5 (v8.2)
body += kit.section(
    kit.block('Subscriptions started with what the checkout couldn’t have.',
              'After many iterations, the product team and I realized that the checkout was essentially working backwards. If'
              ' we ask the user to connect the wallet first, so many of the user complaints have no way of happening, like '
              'selecting a token they don’t hold at payment. With the wallet connected, we simply display held funds '
              'exclusively. So I worked on a v5, in hopes the backend team would budge after the success of v4.',
              'It didn’t, but Subscriptions came along: Confirmo’s first new product in almost a decade, launched with Circle'
              ' and Solana, and built from scratch, with no legacy backend in the way. I proposed v5 as its foundation, with '
              'v4’s button, design system and white-label. A good idea the checkout couldn’t use got a home, which gave that '
              'impossible flow the opportunity to “ship”, and Subscriptions a significant head start: we knew how its UX '
              'should work before it began.'),
    kit.panel(eq([[('wallet-1', 'v5, the wallet-first checkout: select a wallet first, MetaMask and Trust Wallet detected',
                    '<b>v5.</b> The wallet comes first.'),
                   ('wallet-2', 'v5, the wallet-first checkout: MetaMask connected, USDC on Solana preselected, Pay with MetaMask',
                    '<b>v5.</b> Token and network, already picked.')]],
                 hmax=560)))

def proto_html():
    """the prototype panel (proto2/): only what it shows, the phone, the states, the control and Try it. Its screens are
    strings in proto2/screens.js, built by proto2.js when they come on stage (the old proto/ and proto-loop.js are unused)"""
    return open(f'{D}/proto2/panel.html').read()

# ---------------------------------------------------------------- 7. AI: 2 wireframes + 2 finals (v7.2's slice, select and activated), then the prototype (v9)
body += kit.section(
    kit.block('The head start bought time. AI bought more.',
              'Subscriptions started at the same time Confirmo went all in on AI, and every team was looking to improve its '
              'workflow and output with it. I designed it in under a month, with Claude Code. The first real gain for me was '
              'turning the PRD into a wireframe I could use as the starting point for my own. The screen already had all the '
              'essentials, a huge time saver, and running my work by AI to confirm it met the requirements kept me moving '
              'swiftly, with high confidence. Once I’d tuned my wireframes, I challenged AI to find holes, so I could tackle '
              'any blind spots. From there, high fidelity came quickly: one of the key lessons from the checkout was that '
              'less branding fared better on this type of product, so neutral was an easy target for Claude.',
              'I was happy with the look within a couple of iterations, so I could own the transitions from its first version, something '
              'commonly pushed back in favour of more pressing details. A full prototype, with mock data that looked real, '
              'animations that felt solid and a final fit and finish, allowed for record levels of trust during user testing.'
              ' Instead of a flaky happy path and a list of specific steps akin to performing a spell, testers got what '
              'looked like the live product, and instead of asking them to complete actions, I asked them to try and break '
              'it. They couldn’t, and the basic actions all had perfect scores.'),
    kit.panel(eq([[('wf-1', 'Subscriptions wireframe: select payment, balances per chain',
                    '<b>Wireframe.</b> Select payment.'),
                   ('wf-3', 'Subscriptions wireframe: subscription activated', '<b>Wireframe.</b> Activated.')],
                  [('subs-hifi', 'Subscriptions, high fidelity: choose a token, with Refresh balances',
                    '<b>Shipped.</b> Pick a token.'),
                   ('subs-done', 'Subscriptions, high fidelity: Pro Monthly activated, charged in USDC on Solana',
                    '<b>Shipped.</b> Activated, €29 a month.')]], hmax=520)),
    kit.panel(proto_html(), cls='cf-protopanel'))

# ---------------------------------------------------------------- 8. the close: a recap, type-led (v9)
body += kit.section(
    kit.block('The back button never shipped. The fix did.',
              'I audited the checkout, found the biggest issue, and fixed it on a backend I never touched: a layer in the '
              'front end held every buyer until they chose to go on. Release by release, more payments went through, and in '
              'key markets success passed the industry average. Along the way, I gave Confirmo its design system and '
              'white-label, and the wallet-first flow the checkout couldn’t have became the foundation for Subscriptions, my '
              'last project there. I designed it with AI, and in testing, nobody could break it.',
              'Users never needed to go back. They needed not to be pushed.'), cls='cs-last')

# ---------------------------------------------------------------- styles and scripts
CSS = """
/* v12 (his call 2026-12-05): a bit of lush from the live cxd page, the spartan look kept. The live page's colour and its
   soft glow at the top; the hero's second line in its purple gradient (edge-to-edge panels tried and removed, his call) */
html:root{--bg:#f5f3fa;--glow:rgba(111,69,224,.05)}
@media (prefers-color-scheme:dark){html:root:not([data-theme="light"]){--bg:#12101a;--glow:rgba(192,171,245,.07)}}
html:root[data-theme="dark"]{--bg:#12101a;--glow:rgba(192,171,245,.07)}
html{overflow-x:clip}
.cs{position:relative}
.cs::before{content:"";position:absolute;left:-180px;right:-180px;top:-30px;height:780px;z-index:-1;pointer-events:none;
  background:radial-gradient(720px 460px at 50% 110px,var(--glow),transparent 72%)}
.cs h1 em{font-style:normal;background:linear-gradient(115deg,#9a6ff0 10%,#6f45e0 78%);-webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:#6f45e0}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cs h1 em{background-image:linear-gradient(115deg,#e8e0ff 10%,#c0abf5 78%)}}
:root[data-theme="dark"] .cs h1 em{background-image:linear-gradient(115deg,#e8e0ff 10%,#c0abf5 78%)}

.cs-top .cs-lede{max-width:none}
.cs section{margin-top:clamp(64px,9vw,128px)}
.cs-3 figcaption b{margin-right:0}
.cf-cap{margin-top:clamp(20px,3vw,32px);text-align:center;font-size:14px;color:var(--body)}
.cf-cap a,.cs-text a{color:var(--ink);text-underline-offset:3px}
/* the live demo: a purple glass tag, like the prototype's control */
.cf-cap.cf-demo{margin-top:clamp(36px,4.5vw,64px)}
.cf-cap a.cf-tag{display:inline-flex;align-items:center;gap:8px;padding:9px 16px;border-radius:999px;font:500 13px/1 Inter,sans-serif;text-decoration:none;
  border:1px solid rgba(96,48,216,.22);background:rgba(96,48,216,.08);color:#4a22b8;-webkit-backdrop-filter:blur(8px) saturate(1.3);backdrop-filter:blur(8px) saturate(1.3);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.55);transition:background .3s,border-color .3s}
.cf-cap a.cf-tag:hover{background:rgba(96,48,216,.13);border-color:rgba(96,48,216,.32)}
.cf-cap a.cf-tag:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cf-cap a.cf-tag svg{flex:none}
:root[data-theme="dark"] .cf-cap a.cf-tag{background:rgba(192,171,245,.1);border-color:rgba(192,171,245,.28);color:#d6c9fa;box-shadow:inset 0 1px 0 rgba(255,255,255,.1)}
/* v12 (his calls 2026-12-05): the Live demo tag on the rings' glass, with the DS plate's softer, still shimmer edge */
.cf-cap a.cf-tag{position:relative;border-color:transparent;background:rgba(96,48,216,.07);-webkit-backdrop-filter:none;backdrop-filter:none;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 1px 2px rgba(40,20,90,.06),0 8px 24px -12px rgba(96,48,216,.18);will-change:transform}
.cf-cap a.cf-tag:hover{background:rgba(96,48,216,.12);border-color:transparent}
.cf-cap a.cf-tag::before{inset:-1px;pointer-events:none}
.cs .cf-cap a.cf-tag::before{background:conic-gradient(from 290deg,rgba(255,255,255,.2) 0deg,rgba(96,48,216,.096) 30deg,rgba(96,48,216,.08) 150deg,rgba(255,255,255,.17) 180deg,rgba(96,48,216,.088) 210deg,rgba(96,48,216,.1) 330deg,rgba(255,255,255,.2) 360deg)}   /* his call: the edge at 40% of the DS plate's */
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cf-cap a.cf-tag{border-color:transparent;background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}}
:root[data-theme="dark"] .cf-cap a.cf-tag{border-color:transparent;background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}
:root[data-theme="dark"] .cf-cap a.cf-tag:hover{background:rgba(192,171,245,.13)}
/* the 3 button crops are wide: on a phone, one per line so the button reads */
/* v4 button panel: labels | the 3 states stacked | the screen they live on | label (the cxd layout) */
.cf-btn{--w:min(300px,24vw);display:grid;grid-template-columns:1fr var(--w) var(--w) 1fr;gap:0 clamp(16px,2.4vw,32px);max-width:1100px;margin-inline:auto;align-items:stretch}
.cf-stack{display:flex;flex-direction:column;justify-content:space-between}
.cf-stack figure,.cf-scr{margin:0}
.cf-lcol{display:flex;flex-direction:column;justify-content:space-between}
.cf-lrow{position:relative;height:calc(var(--w) / 1.5056)}
.cf-lab{position:absolute;right:0;left:0;top:35%;transform:translateY(-1.1em);display:flex;flex-direction:column;gap:6px;padding-right:28px;text-align:right}
.cf-lab::after{content:"";position:absolute;right:-12px;top:.65em;width:32px;height:1px;background:var(--tint,#6030d8)}
.cf-lab::before{content:"";position:absolute;right:16px;top:calc(.65em - 3px);width:7px;height:7px;border-radius:50%;background:var(--tint,#6030d8)}
.cf-lab b{font-weight:600;color:var(--ink);font-size:16px}.cf-lab span{font-size:14px;color:var(--body)}
.cf-rcol{position:relative}.cf-lab.r{top:80%;text-align:left;padding:0 0 0 28px}
.cf-lab.r::after{left:-12px;right:auto}.cf-lab.r::before{left:16px;right:auto}
/* phone: the same labels, in two columns: labels | the states, then the screen | its label */
@media (max-width:760px){.cf-btn{--w:calc((100vw - 76px) / 2);grid-template-columns:var(--w) var(--w);gap:24px 12px}
  .cf-stack,.cf-lcol{gap:14px;justify-content:flex-start}.cf-lab b{font-size:14px}.cf-lab span{font-size:12px}}
/* one height per row: figures grow in proportion to their aspect ratio (flex set inline), capped at --hm tall */
.cf-eq{--g:clamp(16px,2.4vw,32px);display:flex;gap:clamp(24px,3vw,40px) var(--g);margin-inline:auto;
  max-width:calc(var(--hm) * var(--sum) + var(--gn) * var(--g))}
.cf-eq .cf-grp{display:contents}
.cf-eq figure{display:flex;flex-direction:column;min-width:0}
.cf-eq figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-eq figcaption b{font-weight:600;color:var(--ink)}
@media (max-width:600px){.cf-eq .cf-sp{display:none}.cf-eq{flex-direction:column}.cf-eq .cf-grp{display:flex;gap:12px}.cf-eq figcaption{font-size:12px}}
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
.cf-key .joined{background:linear-gradient(to bottom,color-mix(in srgb,var(--soft) 80%,transparent),color-mix(in srgb,var(--soft) 25%,transparent));box-shadow:inset 0 2px 0 var(--soft)}   /* grey = v0, when I joined (his call 12-06) */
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
.cring::before,.cf-glass::before,.cfp .cfp-hl::before,.cfb-pl::before,.cf-cap a.cf-tag::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:1px;
  /* the light runs around the rect with the scroll (his calls 2026-12-05): a conic edge with two glints, opposite; --ca turns
     it from where the ring sits in the window, so scrolling down sends the glints round and scrolling back runs them back */
  background:conic-gradient(from calc(290deg + var(--ca,0deg)),rgba(255,255,255,.9) 0deg,rgba(96,48,216,.32) 30deg,rgba(96,48,216,.28) 150deg,rgba(255,255,255,.8) 180deg,rgba(96,48,216,.3) 210deg,rgba(96,48,216,.34) 330deg,rgba(255,255,255,.9) 360deg);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);mask-composite:exclude}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cring{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}}
:root[data-theme="dark"] .cring{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}
/* the design system board on the same glass, in place of its white frame (his call 2026-12-05); the board itself is captured
   on a clear ground (_work/ds/cap-1205b.js, frame background cleared), corners as before (37 of 2285 x 1586) */
.cf-glass{position:relative;border-radius:1.62% / 2.33%;background:rgba(96,48,216,.07);
  box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 1px 2px rgba(40,20,90,.06),0 8px 24px -12px rgba(96,48,216,.18)}
/* a plate under the components (his words 2026-12-05): the rings' glass, glow and edge, but the edge stays still (no scroll) */
.cf-glass .cs-shot{filter:none;position:relative;z-index:1}
.cf-glass::before{z-index:2;pointer-events:none}
/* the plates' edge is quieter than the rings' (his call 2026-12-05): softer glints, the rim a touch lighter */
.cf-glass::before,.cfp .cfp-hl::before,.cfb-pl::before,.cf-cap a.cf-tag::before{background:conic-gradient(from 290deg,rgba(255,255,255,.5) 0deg,rgba(96,48,216,.24) 30deg,rgba(96,48,216,.2) 150deg,rgba(255,255,255,.42) 180deg,rgba(96,48,216,.22) 210deg,rgba(96,48,216,.25) 330deg,rgba(255,255,255,.5) 360deg)}
.cf-glass .cf-dk{position:absolute;inset:0;display:none}
/* each glass edge on its own layer: drawn once, not repainted by the animations around it */
.cring,.cf-glass::before,.cfp .cfp-hl{will-change:transform}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cf-glass .cf-dk{display:block}:root:not([data-theme="light"]) .cf-glass .cs-shot:not(.cf-dk){visibility:hidden}}
:root[data-theme="dark"] .cf-glass .cf-dk{display:block}:root[data-theme="dark"] .cf-glass .cs-shot:not(.cf-dk){visibility:hidden}
/* dark: as clear as the rings on the 3 v's (his call 2026-12-05) */
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cf-glass{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}}
:root[data-theme="dark"] .cf-glass{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}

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
/* the selected step sits on the DS plate (his call 2026-12-05): the rings' glass, glow and a still shimmer edge */
.cfp .cfp-hl{background:rgba(96,48,216,.07);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 1px 2px rgba(40,20,90,.06),0 8px 24px -12px rgba(96,48,216,.18)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cfp .cfp-hl{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}}
:root[data-theme="dark"] .cfp .cfp-hl{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}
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
/* v11.1: the v4 loop panel (section 3), the Subscriptions prototype's layout with the button's states as stubs; each stub
   is as wide as the phone, so it reads as a true slice of it */
.cfb{--accent:#6030d8;position:relative;display:grid;grid-template-columns:367px minmax(0,1fr);column-gap:38px;align-items:start}
:root[data-theme="dark"] .cfb{--accent:#c0abf5}
.cfb-stage{grid-column:1;grid-row:1;width:367px}
.cfb-phone{position:relative;width:100%;aspect-ratio:402/874;overflow:hidden;border-radius:20.19px;background:#fff;
  box-shadow:0 0 0 1px rgba(0,0,0,.06),0 18px 40px -22px rgba(0,0,0,.35)}
:root[data-theme="dark"] .cfb-phone{box-shadow:0 0 0 1px rgba(255,255,255,.08),0 18px 40px -22px rgba(0,0,0,.8)}
.cfb-if{position:absolute;inset:0;width:100%;height:100%;border:0;display:block;background:#fff}
/* what the prototype can't do (connect, copy, support) says so under the phone; its room is kept */
.cfb-warn{margin:16px auto 0;width:max-content;font:500 13px/1 Inter,sans-serif;color:var(--soft);padding:8px 14px;border-radius:999px;border:1px solid color-mix(in srgb,var(--accent) 26%,transparent);background:color-mix(in srgb,var(--accent) 8%,transparent);opacity:0;transition:opacity .2s}
.cfb-warn.on{opacity:1}
.cfb-side{grid-column:2;grid-row:1;align-self:stretch;display:flex;flex-direction:column;justify-content:center;position:relative}
.cfb-list{position:relative;display:flex;flex-direction:column;max-width:720px}
.cfb-hl{position:absolute;left:16px;right:0;top:0;height:120px;border-radius:14px;pointer-events:none;
  background:color-mix(in srgb,var(--accent) 7%,transparent);transition:top .5s cubic-bezier(.2,.7,.2,1),height .5s cubic-bezier(.2,.7,.2,1)}
:root[data-theme="dark"] .cfb-hl{background:color-mix(in srgb,var(--accent) 12%,transparent)}
.cfb-hl{display:none}   /* his call 2026-12-05: no block on the state in play, the rail is enough */
/* the lit stretch of the rail is one piece that slides to the next state (his call 2026-12-05), never a fade */
.cfb-hl{display:block;z-index:2;left:0;right:auto;width:2px;border-radius:0;background:var(--accent)!important;
  transition:top .45s cubic-bezier(.2,.7,.2,1),height .45s cubic-bezier(.2,.7,.2,1)}
.cfb-list .cfb-row.on{border-left-color:var(--rule)}
/* the buttons dim like their text when not in play (his call 2026-12-05); at the end of the run all dim and the bar goes, until Play */
.cfb-stub{opacity:.5;transition:opacity .36s cubic-bezier(.2,.7,.2,1)}
.cfb-row.on .cfb-stub,.cfb-row:hover .cfb-stub{opacity:1}
.cfb-hl{opacity:1}.cfb-end .cfb-hl{opacity:0}
.cfb .cfb-hl{transition:top .45s cubic-bezier(.2,.7,.2,1),height .45s cubic-bezier(.2,.7,.2,1),opacity .36s cubic-bezier(.2,.7,.2,1)}
@media (max-width:760px){.cfb-hl{left:-16px}}
/* the state in play sits on the Subscriptions plate (his call 2026-12-05): same glass, glow and still edge; it slides with the bar and goes with it at the run's end */
.cfb-pl{position:absolute;left:16px;right:0;top:0;height:0;border-radius:14px;pointer-events:none;z-index:0;will-change:transform;
  background:rgba(96,48,216,.07);box-shadow:inset 0 1px 0 rgba(255,255,255,.55),0 1px 2px rgba(40,20,90,.06),0 8px 24px -12px rgba(96,48,216,.18);
  transition:transform .45s cubic-bezier(.2,.7,.2,1),height .45s cubic-bezier(.2,.7,.2,1),opacity .36s cubic-bezier(.2,.7,.2,1)}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cfb-pl{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}}
:root[data-theme="dark"] .cfb-pl{background:rgba(192,171,245,.08);box-shadow:inset 0 1px 0 rgba(255,255,255,.14),0 8px 24px -12px rgba(0,0,0,.5)}
.cfb-end .cfb-pl{opacity:0}
@media (max-width:760px){.cfb-pl{left:-6px}}
.cfb-row{all:unset;position:relative;z-index:1;box-sizing:border-box;display:grid;grid-template-columns:367px minmax(0,1fr);column-gap:28px;align-items:center;
  padding:16px 16px 16px 28px;cursor:pointer;border-left:2px solid var(--rule);transition:border-color .36s cubic-bezier(.2,.7,.2,1)}
.cfb-row:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
.cfb-cut{position:relative;display:block}
/* the razor cut: a hairline across the top that runs a little past both edges and fades, like the chart's baseline */
.cfb-cut::before{content:"";position:absolute;z-index:2;left:-16px;right:-16px;top:0;height:1px;pointer-events:none;
  background:color-mix(in srgb,var(--ink) 45%,transparent);
  -webkit-mask-image:linear-gradient(to right,transparent,#000 4%,#000 96%,transparent);mask-image:linear-gradient(to right,transparent,#000 4%,#000 96%,transparent)}
/* the stubs are the button alone (his call 2026-12-05), at the phone's scale: each image is the 370px button plus 24px of
   its own glow all round, 418px of the phone's 402, so it sits centred and as wide as the button on the screen */
.cfb-stub{display:block;width:calc(100% * 418 / 402);max-width:none;height:auto;margin-left:calc(100% * -8 / 402)}
.cfb-cut::before{display:none}
/* on desktop the list is placed by script so the last stub's button sits level with the button on the screen */
@media (min-width:761px){.cfb-side{justify-content:flex-start}}
.cfb-tx{display:flex;flex-direction:column;gap:4px}
.cfb-t{font:600 18px/1.3 Inter,sans-serif;letter-spacing:-.01em;color:var(--soft);transition:color .36s cubic-bezier(.2,.7,.2,1)}
.cfb-b{font:400 15px/1.45 Inter,sans-serif;color:var(--soft);opacity:.8;transition:opacity .36s cubic-bezier(.2,.7,.2,1)}
.cfb-row:hover .cfb-t,.cfb-row.on .cfb-t{color:var(--ink)}
.cfb-row.on{border-left-color:var(--accent)}.cfb-row.on .cfb-b{opacity:1}
.cfb-sb{all:unset;box-sizing:border-box;position:absolute;top:0;right:0;z-index:5;display:inline-flex;align-items:center;justify-content:center;gap:8px;padding:9px 16px;
  border-radius:999px;font:500 13px/1 Inter,sans-serif;cursor:pointer;border:1px solid rgba(96,48,216,.22);background:rgba(96,48,216,.08);color:#4a22b8;
  -webkit-backdrop-filter:blur(8px) saturate(1.3);backdrop-filter:blur(8px) saturate(1.3);box-shadow:inset 0 1px 0 rgba(255,255,255,.55);transition:background .3s,border-color .3s}
:root[data-theme="dark"] .cfb-sb{background:rgba(192,171,245,.1);border-color:rgba(192,171,245,.28);color:#d6c9fa;box-shadow:inset 0 1px 0 rgba(255,255,255,.1)}
.cfb-sb:hover{background:rgba(96,48,216,.13);border-color:rgba(96,48,216,.32)}
.cfb-sb svg{fill:currentColor;flex:none}
.cfb-dot{width:7px;height:7px;border-radius:50%;background:var(--accent);animation:cfpdot 1.6s ease-in-out infinite}
@media (max-width:760px){
  .cfb{display:flex;flex-direction:column;align-items:stretch;padding:0 var(--mb,22px)}
  .cfb-stage{align-self:center;width:min(367px,100%)}
  .cfb-side{display:flex;flex-direction:column;gap:24px;padding-top:32px}
  .cfb-sb{position:static;align-self:flex-start}
  .cfb-row{grid-template-columns:minmax(0,1fr);row-gap:12px;padding:14px 0 14px 14px;margin-left:-16px;justify-items:start}
  .cfb-cut,.cfb-tx{width:min(367px,100%)}
  .cfb-t{font-size:16px}.cfb-b{font-size:14px}}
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
RING_JS = r"""
/* the rings' glints run around each rect with the scroll: a quarter turn across the window, gently (his word) */
(function(){ var rs=[].slice.call(document.querySelectorAll('.cring')); if(!rs.length) return; var on=false;
  function f(){ on=false; var H=innerHeight; rs.forEach(function(r){ var b=r.getBoundingClientRect(); if(b.bottom<-200||b.top>H+200) return;
    var t=Math.max(-1,Math.min(1,((b.top+b.height/2)/H-.5)*2)); r.style.setProperty('--ca',(t*-45).toFixed(2)+'deg'); }); }
  addEventListener('scroll',function(){ if(!on){ on=true; requestAnimationFrame(f); } },{passive:true}); addEventListener('resize',f); f(); })();
"""
CFB_JS = r"""
/* v11.1, section 3: the v4 loop in its frame; the frame says which state is on and whether it plays; the page lights the
   state, and plays, pauses or jumps the loop */
(function(){ var b=document.querySelector('.cfb'); if(!b) return;
  var f=b.querySelector('.cfb-if'), sb=b.querySelector('.cfb-sb'), list=b.querySelector('.cfb-list'),
      rows=[].slice.call(b.querySelectorAll('.cfb-row')), hl=document.createElement('i'), wt=0, ended=false, n=1, auto=false, started=false, away=false, loaded=false, inView=false, touched=false;
  hl.className='cfb-hl'; list.insertBefore(hl,list.firstChild);
  var pl=document.createElement('i'); pl.className='cfb-pl'; list.insertBefore(pl,list.firstChild);   /* the glass plate under the state in play, as on Subscriptions */
  function light(){ if(ended) return; rows.forEach(function(r){ r.classList.toggle('on',+r.getAttribute('data-n')===n); }); var c=rows[n-1]; hl.style.top=c.offsetTop+'px'; hl.style.height=c.offsetHeight+'px';
    pl.style.transform='translateY('+c.offsetTop+'px)'; pl.style.height=c.offsetHeight+'px'; }
  function label(){ sb.innerHTML=auto?'<i class="cfb-dot"></i><span>Playing</span>':'<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.8v8.4a.6.6 0 0 0 .9.5l6.6-4.2a.6.6 0 0 0 0-1L3.9 1.3A.6.6 0 0 0 3 1.8z"/></svg><span>Play</span>'; }
  function send(m){ if(f.contentWindow) f.contentWindow.postMessage(m,'*'); }
  addEventListener('message',function(e){ if(e.source!==f.contentWindow) return; var d=e.data||{};
    if(d.cfb==='done'){ ended=true; b.classList.add('cfb-end'); rows.forEach(function(r){ r.classList.remove('on'); }); return; }
    if(d.cfb==='state'){ n=d.n; light(); } else if(d.cfb==='mode'){ auto=d.auto; label(); }
    else if(d.cfb==='warn'){ var wn=b.querySelector('.cfb-warn'); wn.classList.add('on'); clearTimeout(wt); wt=setTimeout(function(){ wn.classList.remove('on'); },1800); } });
  /* the last stub's button level with the button on the screen: its centre is at 701 of the frame's 874 */
  function align(){ var L=b.querySelector('.cfb-list'), ph=b.querySelector('.cfb-phone'), st=rows[rows.length-1].querySelector('.cfb-stub');
    if(matchMedia('(max-width:760px)').matches){ L.style.marginTop=''; return; }
    L.style.marginTop='0px'; var y=ph.getBoundingClientRect().top+ph.offsetHeight*701/874, r=st.getBoundingClientRect();
    L.style.marginTop=Math.round(y-(r.top+r.height/2))+'px'; }
  addEventListener('resize',align); rows.forEach(function(r){ var i=r.querySelector('img'); if(!i.complete) i.addEventListener('load',align); });
  if(document.fonts&&document.fonts.ready) document.fonts.ready.then(align); align();
  function wake(){ ended=false; b.classList.remove('cfb-end'); }
  /* a click on a row or on Play before the first run starts cancels that run: what he picks is what plays */
  rows.forEach(function(r){ r.addEventListener('click',function(){ started=true; touched=true; away=false; wake(); send({cfb:'go',n:+r.getAttribute('data-n')}); }); });
  sb.addEventListener('click',function(){ started=true; touched=true; away=false; if(!auto) wake(); send(auto?{cfb:'stop'}:{cfb:'play'}); });
  function start(){ if(started||!loaded||!inView) return; started=true; setTimeout(function(){ if(!touched) send({cfb:'play'}); },600); }
  f.addEventListener('load',function(){ loaded=true; start(); });
  new IntersectionObserver(function(es){ inView=es[0].isIntersecting;
    if(inView){ if(!started) start(); else if(away){ away=false; send({cfb:'play'}); } }
    else if(auto){ away=true; send({cfb:'stop'}); } },{threshold:0.5}).observe(b.querySelector('.cfb-stage'));
  window.addEventListener('resize',light); if(document.fonts&&document.fonts.ready) document.fonts.ready.then(light); light(); })();
"""
HEAD = """<script>/* the lifted prototype keys its dark rules to data-theme on the root, as on the live page: follow the system */
(function(){var m=matchMedia('(prefers-color-scheme: dark)');function s(){document.documentElement.setAttribute('data-theme',m.matches?'dark':'light')}s();if(m.addEventListener)m.addEventListener('change',s)})();</script>
<style>@font-face{font-family:'Inter Proto';font-style:normal;font-weight:100 900;font-display:block;src:url(fonts/Inter-var.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:400;font-display:swap;src:url(fonts/IBMPlexMono-400.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:500;font-display:swap;src:url(fonts/IBMPlexMono-500.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:600;font-display:swap;src:url(fonts/IBMPlexMono-600.woff2) format('woff2')}
@font-face{font-family:'IBM Plex Mono';font-weight:700;font-display:swap;src:url(fonts/IBMPlexMono-700.woff2) format('woff2')}</style>
"""
# v13 (his call 2026-12-06): the site's own type in Geist, numbers and labels in Geist Mono, as on live cesarxgarcia.com
# (Portfolio/geist.css). Product screens and prototypes keep their own fonts ('Inter Proto', the proto4 iframe).
GEIST = """
@font-face{font-family:'Geist';font-style:normal;font-weight:100 900;font-display:block;src:url(fonts/Geist-Variable.woff2) format('woff2')}
@font-face{font-family:'Geist';font-style:italic;font-weight:100 900;font-display:block;src:url(fonts/Geist-Italic-Variable.woff2) format('woff2')}
@font-face{font-family:'Geist Mono';font-style:normal;font-weight:100 900;font-display:block;src:url(fonts/GeistMono-Variable.woff2) format('woff2')}
body,.cs h1,.cs h2,.cfp-t,.cfp-b,.cfp-sb,.cfp-tt,.cfp-tl,.cfb-side,.cfb-side *,.cx-mark,.cx-links a,.cx-stats b{font-family:'Geist',system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}
.cx-id .cx-mark{font-family:'Geist',system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}
.cfp-stage,.cfb-stage{font-family:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif}   /* the prototypes keep their own type */
.cs figcaption,.cs figcaption *,.cf-growth .b span,.cf-growth p,.cf-key,.pi{font-family:'Geist Mono',ui-monospace,monospace}
"""
CSS += GEIST
K.ORDER = [('confirmo-v13.1' if a == 'confirmo' else a, n) for a, n in K.ORDER]
K.write_case('confirmo-v13.1', 'Confirmo · Cesar Garcia', body, tint='#6030d8',
             desc='3x payment success. $135M recovered.',
             css_extra=open(f'{D}/proto2/proto2.css').read() + CSS, head_extra=HEAD,
             tail_extra='<script>' + open(f'{D}/proto2/screens.js').read() + open(f'{D}/proto2/proto2.js').read() + CFB_JS + RING_JS + '</script>'
             + (('<style>' + open(f'{D}/postits/postits.css').read() + '</style><script>' + open(f'{D}/postits/postits.js').read() + '</script>') if POSTITS else ''))

# v11.1: the v4 loop's embed build goes beside the page as proto4/ (built by _work/v4loop/build_loop.py)
import shutil as _sh
os.makedirs(f'{D}/proto4/fonts', exist_ok=True)
_sh.copy(f'{D}/_work/v4loop/embed.html', f'{D}/proto4/index.html')
_sh.copy(f'{D}/_work/v4loop/fonts/Inter-var.woff2', f'{D}/proto4/fonts/Inter-var.woff2')
