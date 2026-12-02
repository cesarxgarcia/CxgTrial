#!/usr/bin/env python3
"""Confirmo, cxg v3 (Clarus case design, his "I" voice). v2 is kept at _work/v3/build-v2.py.
v3 brief: BRIEF-v3-confirmo.md. Titles + screens tell the story alone; every row of screens shares one height (a desktop
screen keeps it and is wider); source screens only, fresh 3x captures of the live cxd page's HTML screens
(_work/v3/make_img.py); the log section cut; the craft test (v3 vs v4) added; the page ends on a recap.
The Subscriptions prototype is lifted live from the cxd page (proto/, by _work/lift/lift.py) and stays interactive.
Run: python3 confirmo/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
D = os.path.dirname(os.path.abspath(__file__))
SZ = {}   # intrinsic sizes, read from the files
from PIL import Image   # noqa: E402

def size(name):
    if name not in SZ: SZ[name] = Image.open(f'{D}/img/{name}.webp').size
    return SZ[name]

def s(name, alt, maxw=None):
    w, h = size(name)
    return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)

def eq(groups, hmax, cls=''):
    """a row of screens of different widths at ONE height: each figure grows in proportion to its aspect ratio, so the
    heights match exactly; hmax caps that height on wide screens. groups = [[(name, alt, caption), ...], ...]: on a
    phone each group becomes its own line (still one height per line); on wider screens the groups join in one row."""
    items = [i for g in groups for i in g]
    total = sum(size(n)[0] / size(n)[1] for n, _, _ in items)
    def f(n, a, c):
        w, h = size(n)
        return f'<figure style="flex:{w / h:.4f} 1 0%">{s(n, a)}<figcaption>{c}</figcaption></figure>'
    return (f'<div class="cf-eq {cls}" style="--sum:{total:.4f};--gn:{len(items) - 1};--hm:{hmax}px">'
            + ''.join('<div class="cf-grp">' + ''.join(f(*i) for i in g) + '</div>' for g in groups) + '</div>')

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

# ---------------------------------------------------------------- 1. where 9 in 10 were lost
body += kit.section(
    kit.block('9 in 10 payments were unsuccessful, 8 of which on one screen.',
              'I was Confirmo’s first designer, reporting to the CPO. The checkout had been built to an engineering spec and '
              'named after its technical outcome: Invoices. In week 1 I audited its 20+ screens and its analytics. In week 2 '
              'I went through support tickets and user feedback with Sales, Engineering, Product and Support.',
              'That turned up almost 80 problems. The fix users asked for most was a back button on the payment screen.'),
    kit.panel(kit.fig(zip([s('v0-token', 'Original checkout: Pay with, a list of tokens'),
                           s('v0-network', 'Original checkout: select network to send USD Coin'),
                           s('v0-payment', 'Original checkout: payment screen with the total, a QR code, the address and Pay from wallet, all on one screen')], [
        '<b>Token.</b> One tap moves on.',
        '<b>Network.</b> One tap locks the rate and creates the invoice.',
        '<b>Payment.</b> No way back. 8 in 10 payments were lost here. Wallet and address shared the screen: some paid '
        'twice, some not at all.']), 'cs-3 cf-v0')))

# ---------------------------------------------------------------- 2. the yellow wireframe: approved and refused
body += kit.section(
    kit.block('I pitched 59 changes. The backend refused the one users wanted most.',
              'I drew all 59 on a painted wireframe, yellow on purpose so it could never ship, each tied to an issue from the '
              'audit. Most were approved. The ones that touched the backend were not, and the back button was one of them.',
              'Once the payment details were on screen, an invoice had to exist to match them, and changing the pick could '
              'break the payment. $750M a year reached that checkout. Rebuilding its backend mid-flight was a risk nobody would '
              'take, so every fix had to live in the front end.'),
    kit.panel(kit.fig(zip([s('y-token', 'Yellow wireframe: select token, each token with its number of networks, the total pinned below'),
                           s('y-tabs', 'Yellow wireframe: select payment method, Pay from Wallet and Manual as tabs'),
                           s('y-back', 'Yellow wireframe: payment details, with a back arrow top left'),
                           s('y-paid', 'Yellow wireframe: payment received, with Continue to merchant’s store')], [
        '<b>Token.</b> Approved: each token shows its networks, and the total stays in view.',
        '<b>Payment method.</b> Approved: wallet and address get a tab each.',
        '<b>Back arrow.</b> Refused: by this screen, the invoice existed.',
        '<b>Paid.</b> Approved: the old flow never showed that a payment had worked.']), 'cs-4')))

# ---------------------------------------------------------------- 3. breadcrumbs
body += kit.section(
    kit.block('The breadcrumbs failed, and showed me the real problem.',
              'At 9%, moving the needle mattered more than knowing what moved it. So I loaded the next version with every fix it '
              'could carry, and shipped it as a live test in our 2 key markets, our best, where every release went first. '
              'Success there rose from 11% to 16%. The approved fixes went with it: wallet and address in tabs of their own, '
              'and what a buyer didn’t need moved to a support screen.',
              'In place of a warning that users couldn’t go back, I tried breadcrumbs. They failed: users got a new target to '
              'rage click, and crumb 2 was the favourite. My mistake, and the clue: going back wasn’t the problem. Being pushed '
              'onto the payment screen was.'),
    kit.panel(kit.fig(zip([s('bc-token', 'Breadcrumbs version: select token, steps 1 to 3 at the bottom'),
                           s('bc-network', 'Breadcrumbs version: select network, step 1 ticked'),
                           s('bc-wallet', 'Breadcrumbs version: pay from wallet, steps 1 and 2 ticked')], [
        '<b>Token.</b> The crumbs at the bottom: 3 steps to go.',
        '<b>Network.</b> Crumb 1 ticked.',
        '<b>Pay.</b> Crumbs 1 and 2 ticked. Users kept tapping 2 to go back.']), 'cs-3')))

# ---------------------------------------------------------------- 4. Next, and the layer behind it
body += kit.section(
    kit.block('I couldn’t give users a back button, so I gave them a forward button.',
              'The old flow moved on the moment a network was tapped. Now a tap only selects. The front end holds it, the price '
              'shows, nothing is locked, and the buyer moves on with Next. Only then does the held tap reach the backend, which '
              'sees the flow it always had. The 3 front-end engineers built it. It costs one more tap, and traps fewer.',
              'The test results were good, but our CEO wanted more of the brand in it. I disagreed, and compromised: the brand '
              'came back, the new mechanics stayed. That separated the mechanics from the look. Rolled out to all markets, '
              'success rose from 9% to 15%, and to 24% in key markets.'),
    kit.panel(kit.fig(zip([s('hold-token', 'New flow: token list, Next switched off'),
                           s('hold-network', 'New flow: network list, token held in the button'),
                           s('hold-next', 'New flow: network picked, Next lit')], [
        '<b>Token.</b> A tap moves on to networks.', '<b>Network.</b> The token waits in the button.',
        '<b>Next.</b> A network tap only selects. The buyer goes when ready.']), 'cs-3')))

# ---------------------------------------------------------------- 5. the craft test: same flow, v3 against v4
PAIRS = [('payment', 'v3-payment', 'v4-payment'), ('processing', 'v3-processing', 'v4-processing'), ('paid', 'v3-paid', 'v4-paid')]
V3 = ['<b>v3 · Payment.</b> Brand purple on top, brand yellow below.',
      '<b>v3 · Processing.</b> Confirmations counted, 3 of 10.',
      '<b>v3 · Paid.</b> The payment history, step by step.']
V4 = ['<b>v4 · Payment.</b> Same step, on white. One price line and the button.',
      '<b>v4 · Processing.</b> Same step. Progress in percent, every figure in the history.',
      '<b>v4 · Paid.</b> Same step. One line per event, then a rating.']
w3, h3 = size('v3-payment'); w4, h4 = size('v4-payment'); K4 = (w4 / h4) / (w3 / h3) * 100   # v4 width that matches v3's height
craft = '<div class="cf-craft" style="--k4:{:.3f}%">'.format(K4)
for i, (step, a, _) in enumerate(PAIRS):
    craft += f'<figure class="v3 o{2 * i + 1}">{s(a, f"v3, the first full rollout: {step}")}<figcaption>{V3[i]}</figcaption></figure>'
for i, (step, _, b) in enumerate(PAIRS):
    craft += f'<figure class="v4 o{2 * i + 2}">{s(b, f"v4, the final release: {step}, same step as v3")}<figcaption>{V4[i]}</figcaption></figure>'
craft += '</div>'
body += kit.section(
    kit.block('Same flow, a finished look. Success rose from 15% to 27%.',
              'The final release kept every step and tap of the one before. The UX stayed the same; the craft changed. The '
              'brand’s purple and yellow frame gave way to a white ground, and every element on every screen was refined.',
              'Within days, success rose from 15% to 27% across all markets, and to 43% in key markets. Nothing else changed: '
              'same volume, same merchants, no marketing. On payments, trust is the product. Working isn’t enough: a checkout '
              'has to look solid, with a professional business behind it.'),
    kit.panel(craft))

# ---------------------------------------------------------------- 6. the button and the system
body += kit.section(
    kit.block('One button took on three jobs.',
              'In the final release, one button guided the first steps, absorbed the push forward, and kept the price in sight '
              'to the end, with more detail as it became available: users had been sending wrong amounts and wrong tokens. '
              'Amounts sit in a true monospace, so 1111 never looks smaller than 888.',
              'It also let me mature Confirmo’s first design system. It covers the full checkout, 20+ screens, and stayed small '
              'by reusing first and creating new only when needed.'),
    kit.panel(kit.fig(zip([s('dock-asleep', 'The button asleep: select token'),
                           s('dock-waking', 'The button waking: converted price, select network'),
                           s('dock-live', 'The button live: amount, token and network')], [
        '<b>Asleep.</b> Adds guidance.', '<b>Waking.</b> Previews the converted price.', '<b>Live.</b> Full summary.']), 'cs-3 cf-dock')
              + '<div class="cf-gap"></div><div class="cf-ds">'
              + kit.fig([(s('ds-states', 'Design system board, Confirmo button in 8 states: select token, select network, ready '
                            'with Next, payment, processing, verify, paid, and done'),
                          '<b>8 states.</b> The same button from first tap to paid, in Confirmo’s first design system.')], 'cs-1')
              + '</div>'))

# ---------------------------------------------------------------- 7. colour
body += kit.section(
    kit.block('I held colour back, except for the timers.',
              'Colour is what guides the eye. The exception is the timers: two of them, shouting from both ends of the screen. '
              'It still feels like overkill. But in crypto a lost payment costs adoption, and nothing else stopped a user from '
              'paying an expired invoice. I traded restraint for assurance.',
              'With a more toned-down brand, we could finally address a long-standing client need: a white-label option. A '
              'client gives one primary colour and an optional accent, and colour maths derives the rest.'),
    kit.panel(eq([[('timers', 'Payment screen with a timer warning on top and a red timer under the button',
                    '<b>1-2 punch.</b> The bottom timer turns red at 2:59. The top warning comes in at 1:29.'),
                   ('desktop', 'Desktop payment screen, wider, with the details on a tinted panel',
                    '<b>Desktop.</b> The same payment, wider. A tinted panel keeps the details easy to track when copying them to a '
                    'phone. The single-use warning is always on, so it is set in accent, not red.')],
                  [('brand-token', 'Green branded checkout: select token', '<b>Branded.</b> One colour in from the client.'),
                   ('brand-payment', 'Green branded checkout: payment', '<b>Branded.</b> The rest derived by colour maths.')]],
                 hmax=520)))

# ---------------------------------------------------------------- 8. results
def bar(v, cls): return f'<div class="b {cls}" style="--v:{v}"><span>{v}%</span></div>'
growth = ('<div class="cf-growth" role="img" aria-label="Payment success rate. When I arrived: 9% all markets, 11% key markets. '
          'With Next: 15% and 24%. Final release: 27% and 43%.">'
          + ''.join(f'<div class="g"><div class="bars">{bar(a, c + " all")}{bar(k, c + " key")}</div><p>{t}</p></div>'
                    for a, k, c, t in ((9, 11, 'base', 'When I arrived'), (15, 24, 'ver', 'With Next'), (27, 43, 'out', 'Final release')))
          + '</div><p class="cf-key"><span><i class="all"></i>All markets</span><span><i class="key"></i>Key markets</span></p>')
body += kit.section(
    kit.block('4x in key markets, 3x overall, on the same $750M a year.',
              'Key markets went from 11% to 43%, and all markets from 9% to 27%, past the 24% crypto industry average. The '
              'volume didn’t change. On the same $750M a year, those 18 points meant $135M a year more in successful payments.',
              'Support tickets about getting stuck fell, mirroring the rise in success.'),
    kit.panel(growth))

# ---------------------------------------------------------------- 9. Subscriptions + the live prototype
P = open(f'{D}/proto/proto.html').read()
body += kit.section(
    kit.block('The checkout’s best idea became a new product: Subscriptions.',
              'In the checkout, I had worked out a one-click version for when backend resources came free: start with the '
              'wallet, not the token. Connect first, and it offers only the tokens the wallet holds, on the right network. In '
              'the checkout, it stayed a concept.',
              'Subscriptions was built on it: Confirmo’s first new product in almost a decade, launched with Circle and Solana, '
              'and designed in under a month. I used Claude Code to go from the PRD to the first wireframes, then from '
              'wireframe to high fidelity in days.',
              'The time it saved went into a prototype real enough that testers went off script: internal users and a merchant '
              'picked a token they had no balance in, and got stuck. Refresh balances came from that, before launch.'),
    kit.panel(kit.fig(zip([s('wf-1', 'Subscriptions wireframe: select payment'),
                           s('wf-2', 'Subscriptions wireframe: confirm spending limit'),
                           s('wf-3', 'Subscriptions wireframe: subscription activated'),
                           s('subs-hifi', 'Subscriptions, high fidelity: choose a token, with Refresh balances')], [
        '<b>Wireframe.</b> Select payment.', '<b>Wireframe.</b> Confirm spending limit.', '<b>Wireframe.</b> Activated.',
        '<b>High fidelity.</b> Refresh balances shows when a pick falls short.']), 'cs-4')),
    kit.panel('<div class="protoband cf-proto">' + P + '</div>', cls='cf-protopanel'))

# ---------------------------------------------------------------- 10. recap
body += kit.section(
    '<h2 class="cf-end">The back button never shipped.<br>The fix did.</h2>'
    + K.stats([('4x', 'Key markets, from 11% to 43%'), ('3x', 'All markets, from 9% to 27%, past the 24% average'),
               ('$135M', 'A year recovered, on the same $750M'), ('0', 'Backend changes')])
    + '<p class="cf-recap">I was Confirmo’s first designer. I fixed its checkout in a layer on the front end, built its first '
      'design system, and designed Subscriptions, launched with Circle and Solana.</p>',
    cls='cs-last cf-close')

# ---------------------------------------------------------------- styles and scripts
CSS = """
.cf-hero{max-width:1100px;margin-inline:auto}
.cs-3 figcaption b{margin-right:0}
.cf-cap{margin-top:clamp(20px,3vw,32px);text-align:center;font-size:14px;color:var(--body)}
.cf-cap a,.cs-text a{color:var(--ink);text-underline-offset:3px}
.cf-gap{height:clamp(32px,5vw,64px)}
/* the 3 button crops are wide: on a phone, one per line so the button reads */
@media (max-width:600px){.cs-3.cf-dock{grid-template-columns:1fr;max-width:320px;gap:24px}.cs-3.cf-dock figcaption{font-size:14px;margin-top:10px}}
/* one height per row: figures grow in proportion to their aspect ratio (flex set inline), capped at --hm tall */
.cf-eq{--g:clamp(16px,2.4vw,32px);display:flex;gap:clamp(24px,3vw,40px) var(--g);margin-inline:auto;
  max-width:calc(var(--hm) * var(--sum) + var(--gn) * var(--g))}
.cf-eq .cf-grp{display:contents}
.cf-eq figure{display:flex;flex-direction:column;min-width:0}
.cf-eq figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-eq figcaption b{font-weight:600;color:var(--ink)}
@media (max-width:600px){.cf-eq{flex-direction:column}.cf-eq .cf-grp{display:flex;gap:12px}.cf-eq figcaption{font-size:12px}}
/* the craft test: 3 x 2, v3 on top, v4 below, same order; v4 is narrower at the same height (--k4 of v3's width) */
.cf-craft{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(32px,4vw,56px) clamp(16px,2.4vw,32px);max-width:1020px;margin-inline:auto}
.cf-craft figure{display:flex;flex-direction:column;min-width:0;justify-self:center;width:100%}
.cf-craft figure.v4{width:var(--k4)}
.cf-craft figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:30ch}
.cf-craft figcaption b{font-weight:600;color:var(--ink)}
@media (max-width:600px){.cf-craft{grid-template-columns:repeat(2,minmax(0,1fr));gap:28px 12px}.cf-craft figcaption{font-size:12px}
  .cf-craft .o1{order:1}.cf-craft .o2{order:2}.cf-craft .o3{order:3}.cf-craft .o4{order:4}.cf-craft .o5{order:5}.cf-craft .o6{order:6}}
/* the 8 button states, a crop of the design system board: a card of its own, wide enough to read */
.cf-ds{max-width:880px;margin-inline:auto}
.cf-ds img{border-radius:clamp(8px,1.2vw,14px)}
.cf-ds figcaption{max-width:60ch}
/* the growth chart, as on the live page: pairs of bars on a baseline, numbers in a mono */
.cf-growth{--acc:#6030d8;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,6vw,88px);max-width:820px;margin:0 auto}
.cf-growth .bars{display:flex;align-items:flex-end;gap:clamp(4px,1vw,10px);height:clamp(170px,24vw,300px);border-bottom:1px solid var(--ink);padding-top:28px}
.cf-growth .b{position:relative;flex:1;height:calc(var(--v) / 43 * 100%);border-radius:5px 5px 0 0}
.cf-growth .b span{position:absolute;left:-8px;right:-8px;bottom:100%;padding-bottom:6px;text-align:center;font:500 clamp(12px,1.4vw,16px)/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--ink)}
.cf-growth .base.all{background:color-mix(in srgb,var(--soft) 45%,transparent)}
.cf-growth .base.key{background:color-mix(in srgb,var(--soft) 80%,transparent)}
.cf-growth .all{background:color-mix(in srgb,var(--acc) 45%,transparent)}
.cf-growth .key{background:var(--acc)}
.cf-growth .out.key span{color:var(--acc);font-weight:600}
.cf-growth p{margin-top:12px;text-align:center;font-size:14px;color:var(--ink)}
.cf-key{display:flex;justify-content:center;gap:24px;margin-top:clamp(24px,3vw,40px);font-size:14px;color:var(--body)}
.cf-key i{display:inline-block;width:10px;height:10px;border-radius:2px;margin-right:8px;vertical-align:-1px}
.cf-key .all{background:color-mix(in srgb,#6030d8 45%,transparent)}.cf-key .key{background:#6030d8}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cf-growth{--acc:#a58cf5}:root:not([data-theme="light"]) .cf-key .all{background:color-mix(in srgb,#a58cf5 45%,transparent)}:root:not([data-theme="light"]) .cf-key .key{background:#a58cf5}}
:root[data-theme="dark"] .cf-growth{--acc:#a58cf5}:root[data-theme="dark"] .cf-key .all{background:color-mix(in srgb,#a58cf5 45%,transparent)}:root[data-theme="dark"] .cf-key .key{background:#a58cf5}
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
.cf-protopanel{padding:clamp(24px,6vw,88px) clamp(24px,6vw,88px) clamp(32px,5vw,72px)}
.cf-proto .tryrow{margin-top:0}
@media (max-width:760px){.cf-protopanel{padding:24px 0 32px;background:transparent}.cf-proto .protobox{padding:0}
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
