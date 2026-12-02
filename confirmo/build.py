#!/usr/bin/env python3
"""Confirmo, cxg v2 (Clarus case design, his "I" voice), built from every source: TheRecord, the live cxd page, all 7 catalog
versions and cxg v1 (see _work/intake.md, _work/screens.md). Screens are 3x captures saved as webp in img/ (new v2 ones by
_work/v2/tools/make_img.py). The Subscriptions prototype is lifted live from the live cxd
page by _work/lift/lift.py into proto/ (markup, scripts, the CSS rules it uses) and stays interactive.
Run: python3 confirmo/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
D = os.path.dirname(os.path.abspath(__file__))
SZ = {}   # intrinsic sizes, read from the files
from PIL import Image   # noqa: E402

def s(name, alt, maxw=None):
    if name not in SZ: SZ[name] = Image.open(f'{D}/img/{name}.webp').size
    w, h = SZ[name]
    return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)

# ---------------------------------------------------------------- top
body = K.top(
    '4x payment success.<br>$135M recovered.',
    'Confirmo processes crypto payments for merchants. $750M a year reached its checkout, on a backend nobody could touch. '
    'I redesigned the flow on top of it. Payment success rose from 9% to 27% overall, and from 11% to 43% in key markets: '
    'successful payments grew from $68M to $203M a year.',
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

# ---------------------------------------------------------------- the fault: where 9 in 10 were lost, and the trigger behind it
body += kit.section(
    kit.block('9 in 10 payments were unsuccessful, 8 of which on one screen.',
              'I was Confirmo’s first designer, reporting to the CPO. The checkout had been built to an engineering spec and '
              'named after its technical outcome: Invoices. In week 1 I audited its 20+ screens and its analytics. In week 2 '
              'I went through support tickets and user feedback with Sales, Engineering, Product and Support. That turned up '
              'almost 80 problems.',
              'Most of the loss sat on the payment screen. One tap on a network locked the exchange rate, created the invoice '
              'and pushed the buyer there, before they had seen a total. Wallet and address shared that screen, so some paid '
              'twice, and some didn’t pay at all, afraid of losing their funds.'),
    kit.panel('<div class="cf-diag">' + kit.fig([(s('trigger', 'The original checkout as a diagram: token list, one tap, network list, '
                                                   'one tap that saves the pair, locks the rate, creates the invoice and pushes to the '
                                                   'payment screen. Back from networks to tokens works; back from payment does not.'),
        '<b>The old flow.</b> One tap on a network saved the pair, locked the rate, created the invoice and pushed the buyer to '
        'pay. Back to tokens worked. Back from payment didn’t.')], 'cs-1') + '</div>'))

# ---------------------------------------------------------------- the yellow wireframe: what the backend refused
body += kit.section(
    kit.block('The most requested fix couldn’t be built.',
              'Users asked most for a back button on the payment screen. I pitched 59 changes on a painted wireframe, yellow on '
              'purpose so it could never ship, each tied to an issue from the audit. Most were approved. The ones that touched '
              'the backend were not, and the back button was one of them.',
              'Once the payment details were on screen, an invoice had to exist to match them, and changing the pick could '
              'break the payment. $750M a year reached that checkout. Rebuilding its backend mid-flight was a risk nobody would '
              'take, so whatever I fixed had to live in the front end.'),
    kit.panel(kit.fig(zip([s('y-back', 'Yellow wireframe: payment details with a back arrow, top left'),
                           s('y-cancel', 'Yellow wireframe: processing, with Cancel the payment'),
                           s('y-retry', 'Yellow wireframe: expired, with Renew rate and retry payment'),
                           s('y-paid', 'Yellow wireframe: payment received, with Continue to merchant’s store')], [
        '<b>Back.</b> Refused: by now the invoice existed.',
        '<b>Cancel.</b> Refused: processing could idle with no way out.',
        '<b>Retry.</b> Refused: it hit a backend limit.',
        '<b>Paid.</b> Approved: the old flow never showed that a payment had worked.']), 'cs-4')))

# ---------------------------------------------------------------- breadcrumbs
body += kit.section(
    kit.block('The breadcrumbs failed, and showed me the real problem.',
              'At 9%, moving the needle mattered more than knowing what moved it. So I loaded the next version with every fix it '
              'could carry, and shipped it as a live test in our 2 key markets, our best, where every release went first. '
              'Success there rose from 11% to 16%. Wallet and address now had a tab each, and what a buyer didn’t need moved '
              'to a support screen.',
              'In place of a warning that users could not go back, I tried breadcrumbs. They failed: users got a new target to '
              'rage click, and crumb 2 was the favourite. My mistake, and the clue: going back wasn’t the problem. Being pushed '
              'onto the payment screen was.'),
    kit.panel(kit.fig(zip([s('bc-token', 'Breadcrumbs version: select token, steps 1 to 3 at the bottom'),
                           s('bc-network', 'Breadcrumbs version: select network, step 1 done'),
                           s('bc-wallet', 'Breadcrumbs version: pay from wallet, steps 1 and 2 done'),
                           s('bc-manual', 'Breadcrumbs version: manual payment with address and total')], [
        '<b>Token.</b> The steps to go, as crumbs.',
        '<b>Network.</b> Crumb 1 done.',
        '<b>Wallet.</b> A tab of its own, apart from the address. Crumb 2, the one users tapped.',
        '<b>Manual.</b> The address in its own tab, with the exact values to copy.']), 'cs-4')))

# ---------------------------------------------------------------- Next, and the layer behind it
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

# ---------------------------------------------------------------- the button and the system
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
        '<b>Asleep.</b> Adds guidance.', '<b>Waking.</b> Previews the converted price.', '<b>Live.</b> Full summary.']), 'cs-3')
              + '<div class="cf-gap"></div><div class="cf-ds">' + kit.fig([(s('ds-board', 'Design system board: the Confirmo button in 8 states, buttons, line items, price breakdown and '
                          'history, payment details, dialogs and controls'),
                        '<b>Design system.</b> The Confirmo button in 8 states, then buttons, line items, price breakdown and '
                        'history, payment details, dialogs and controls.')], 'cs-1') + '</div>'))

# ---------------------------------------------------------------- the log: every outcome on one screen
body += kit.section(
    kit.block('Every outcome became an entry in one log.',
              'Past the payment screen, each way a payment could end had a screen of its own, and no two were designed alike. '
              'Processing was a popup that could idle without failing. Expired got a warning colour, though the buyer only had '
              'to start again.',
              'I made the processing screen a log. Processing, paid, expired, overpaid and underpaid all arrive as entries in '
              'the same list, each with what to do next inside it, such as requesting a refund or paying the rest. The buyer '
              'stays on a screen they already know.'),
    kit.panel(kit.fig(zip([s('v0-processing', 'Original checkout: a Processing popup over the payment screen'),
                           s('v0-expired', 'Original checkout: an Expired screen with an orange clock'),
                           s('v4-processing', 'Final checkout: processing, with the payment history log'),
                           s('v4-expired', 'Final checkout: expired without payment, as an entry in the log')], [
        '<b>Before: processing.</b> A popup that says to wait.',
        '<b>Before: expired.</b> A screen of its own.',
        '<b>After: processing.</b> Each step lands in the log as it happens.',
        '<b>After: expired.</b> The same log, with what to do next.']), 'cs-4 cs-end')))

# ---------------------------------------------------------------- colour
body += kit.section(
    kit.block('I held colour back, except for the timers.',
              'Colour is what guides the eye. The exception is the timers: two of them, shouting from both ends of the screen. '
              'It still feels like overkill. But in crypto a lost payment costs adoption, and nothing else stopped a user from '
              'paying an expired invoice. I traded restraint for assurance.',
              'Toning the brand down also answered a long-standing client need: a white-label option. A client gives one '
              'primary colour and an optional accent, and colour maths derives the rest.'),
    kit.panel(kit.fig(zip([s('timers', 'Payment screen with a timer warning on top and a red timer under the button'),
                           s('desktop', 'Desktop payment screen with the details on a tinted panel'),
                           s('brand-token', 'Green branded checkout: select token'),
                           s('brand-payment', 'Green branded checkout: payment')], [
        '<b>1-2 punch.</b> The bottom timer turns red at 2:59. The top warning comes in at 1:29.',
        '<b>Desktop.</b> A tinted panel keeps the details easy to track when copying them to a phone. The single-use '
        'warning is always on, so it is set in accent, not red.',
        '<b>Branded.</b> One colour in from the client.',
        '<b>Branded.</b> The rest derived by colour maths.']), 'cs-4 cs-end')))

# ---------------------------------------------------------------- results
def bar(v, cls): return f'<div class="b {cls}" style="--v:{v}"><span>{v}%</span></div>'
growth = ('<div class="cf-growth" role="img" aria-label="Payment success rate. When I arrived: 9% all markets, 11% key markets. '
          'With Next: 15% and 24%. Final release: 27% and 43%.">'
          + ''.join(f'<div class="g"><div class="bars">{bar(a, c + " all")}{bar(k, c + " key")}</div><p>{t}</p></div>'
                    for a, k, c, t in ((9, 11, 'base', 'When I arrived'), (15, 24, 'ver', 'With Next'), (27, 43, 'out', 'Final release')))
          + '</div><p class="cf-key"><span><i class="all"></i>All markets</span><span><i class="key"></i>Key markets</span></p>')
body += kit.section(
    kit.block('The payment success rate tripled, on the same $750M a year.',
              'The final release kept the flow of the one before and finished its look, and within days the success rate rose '
              'again: from 15% to 27% across all markets, past the 24% crypto industry average, and to 43% in the 2 key '
              'markets. With volume unchanged, the 18 points gained since I arrived meant $135M a year more in successful '
              'payments.',
              'Users still got stuck once they moved forward, and that step stayed our biggest drop-off. But choosing when to '
              'move took away the helplessness, and the fear of engaging with the product. Support tickets about it fell sharply.'),
    kit.panel(growth))

# ---------------------------------------------------------------- wallet first
steps = ('<div class="cs-lists cf-steps">'
         + kit.ul('Shipped: 4 user steps', ['<b>1</b>Pick token.', '<b>2</b>Pick network.', '<b>3</b>Connect wallet, or paste.', '<b>4</b>Tap pay.'])
         + kit.ul('Wallet first: 2 user steps', ['<b>1</b>Connect wallet.',
                                                  '<span class="sys">The checkout reads balances, preselects the most used pair, '
                                                  'creates the invoice on confirm and matches the payment.</span>',
                                                  '<b>2</b>Tap pay.'])
         + '</div>')
body += kit.section(
    kit.block('Wallet first wouldn’t have needed a back button.',
              'I had worked out a one-click version of the checkout, for when backend resources became available. The trick was '
              'to start with the wallet, rather than leave it to the end. Connect first, and the checkout offers only the tokens '
              'the wallet holds, on the right network.',
              '4 user steps become 2. In the checkout it stayed my concept.'),
    kit.panel(kit.fig(zip([s('wallet-first-1', 'Wallet-first concept: select wallet, 2 wallets detected'),
                           s('wallet-first-2', 'Wallet-first concept: MetaMask connected, USDC on Ethereum preselected, Pay with MetaMask')], [
        '<b>Select wallet.</b> Connect, and it reads the balances.', '<b>Pay.</b> Done.']), 'cs-2 cf-wf')
              + '<div class="cf-gap"></div>' + steps))

# ---------------------------------------------------------------- Subscriptions + the live prototype
P = open(f'{D}/proto/proto.html').read()
body += kit.section(
    kit.block('Subscriptions launched on that idea, designed in under a month.',
              'Subscriptions was Confirmo’s first new product in almost a decade, launched in partnership with Circle and Solana. '
              'It starts with the wallet, and it was built on the insights that made the checkout work.',
              'I used Claude Code to go from the PRD to the first wireframes, then from wireframe to high fidelity in days. The '
              'time it saved went into a prototype real enough that testers went off script: internal users and a merchant '
              'picked a token they had no balance in, and got stuck. Refresh balances came from that, before launch.'),
    kit.panel(kit.fig(zip([s('wf-1', 'Subscriptions wireframe: select payment'),
                           s('wf-2', 'Subscriptions wireframe: confirm spending limit'),
                           s('wf-3', 'Subscriptions wireframe: subscription activated'),
                           s('subs-hifi', 'Subscriptions, high fidelity: choose a token, with Refresh balances')], [
        '<b>Wireframe.</b> Select payment.', '<b>Wireframe.</b> Confirm spending limit.', '<b>Wireframe.</b> Activated.',
        '<b>High fidelity.</b> Refresh balances shows when a pick falls short.']), 'cs-4 cs-end')),
    kit.panel('<div class="protoband cf-proto">' + P + '</div>', cls='cf-protopanel'))

body += kit.section('<h2 class="cf-end">It couldn’t be done.<br>That’s no reason<br>not to fix it.</h2>', cls='cs-last cf-close')

# ---------------------------------------------------------------- styles and scripts
CSS = """
.cf-hero{max-width:1100px;margin-inline:auto}
.cs-3 figcaption b{margin-right:0}
.cf-ds figcaption{max-width:60ch}
.cf-cap{margin-top:clamp(20px,3vw,32px);text-align:center;font-size:14px;color:var(--body)}
.cf-cap a,.cs-text a{color:var(--ink);text-underline-offset:3px}
.cf-gap{height:clamp(32px,5vw,64px)}
.cf-wf{max-width:760px;margin-inline:auto}
/* the trigger diagram (2026-07-29 page): its labels are dark ink, so in dark mode it sits on a light card */
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cf-diag .cs-shot{background:#ecebf1;border-radius:8px;padding:clamp(8px,2vw,24px)}}
:root[data-theme="dark"] .cf-diag .cs-shot{background:#ecebf1;border-radius:8px;padding:clamp(8px,2vw,24px)}
.cf-diag figcaption{max-width:60ch}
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
/* the two step lists under the wallet-first screens */
.cf-steps{max-width:760px;margin-inline:auto}
.cf-steps li b{display:inline-block;width:2em;font:500 13px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.cf-steps li .sys{display:block;padding-left:2em;font-size:14px;color:var(--soft)}
/* facts: one per line on a phone, where 3 narrow columns broke the Role line into 7 */
@media (max-width:600px){.cs .cs-facts{grid-template-columns:1fr}.cs .cs-facts div{padding-bottom:0}}
/* the closing line */
.cf-close .cf-end{font-size:clamp(36px,5.6vw,76px);line-height:1.05;letter-spacing:-.022em;max-width:18ch}
/* the live prototype: the variables its lifted rules read, on the case's palette */
.cf-proto{--accent:#6030d8;--line:var(--rule);--mut:var(--soft);--h-sans:Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;--h-mono:"IBM Plex Mono",ui-monospace,monospace;--h-key:12px;--h-textW:820px;--paper:#fff}
:root[data-theme="dark"] .cf-proto{--accent:#c0abf5}
.cf-proto.protoband .protobox{padding:0!important}
.cf-protopanel{padding:clamp(24px,6vw,88px) clamp(24px,6vw,88px) clamp(32px,5vw,72px)}
.cf-proto .tryrow{margin-top:0}
@media (max-width:760px){.cf-protopanel{padding:24px 0 32px;background:transparent}.cf-proto .protobox{padding:0}}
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
