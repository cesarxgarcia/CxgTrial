#!/usr/bin/env python3
"""Penfold case, cxg v2 (Clarus design via kit_cxg). Sources and conflicts: _work/intake.md; every screen and its verdict:
_work/screens.md. Screens: v1's 3x captures of the live page (_work/cap.py + _work/prep.py) and, new in v2, the 2024 Figma
page's 33-step map, component map and transaction screens (_work/v2/prep2.py). The 2 ID diagrams and the App Store reviews
carousel are live HTML.
Run: python3 penfold/build.py"""
import json, sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit
SZ = json.load(open('/Users/cgair/Claude/CxgCases/penfold/_work/sizes.json'))

def s(name, alt, maxw=None):
    w, h = SZ[name]; return kit.shot(f'img/{name}.webp', alt, maxw=maxw, w=w, h=h)
def duo(name, alt, cls='', small=None):
    """a picture with a light and a dark version (white paper in light, black paper in dark); small = a detail of it for phones"""
    w, h = SZ[name + '-lt']; src = ''
    if small:
        sw, sh = SZ[small + '-lt']
        src = (f'<source media="(max-width:600px) and (prefers-color-scheme: dark)" srcset="img/{small}-dk.webp" width="{sw}" height="{sh}">'
               f'<source media="(max-width:600px)" srcset="img/{small}-lt.webp" width="{sw}" height="{sh}">')
    return (f'<picture>{src}<source media="(prefers-color-scheme: dark)" srcset="img/{name}-dk.webp" width="{w}" height="{h}">'
            f'<img class="cs-shot pf-flat {cls}" src="img/{name}-lt.webp" alt="{kit.esc(alt)}" loading="lazy" width="{w}" height="{h}"></picture>')
def pic(name, alt, small):
    """a wide picture that becomes a readable detail on a phone"""
    sw, sh = SZ[small]
    return f'<picture><source media="(max-width:600px)" srcset="img/{small}.webp" width="{sw}" height="{sh}">' + s(name, alt) + '</picture>'
def row(names, cls, alts):
    """screens with no captions (the hero)"""
    return f'<div class="cs-row {cls}">' + ''.join(f'<figure>{s(n, a)}</figure>' for n, a in zip(names, alts)) + '</div>'

# ---- top
body = K.top(
    'Pensions took days.<br>I made ours instant.',
    'Penfold is a UK pension you open and manage on your phone or computer. Creating one took 3 partners, each waiting on the '
    'one before: up to 6 days. I came up with provisional IDs that created it the moment signup ended. They took an afternoon '
    'to build and launch. As first hire, I spent the year making Penfold fast, then finding who it was for.',
    [('Role', 'Founding Designer'), ('Years', '2019–20'), ('Product', 'Pension app'),
     ('Market', 'B2C, private pensions'), ('Platform', 'Responsive web')])
body += kit.panel(row(['hero-1', 'hero-2', 'hero-3'], 'cs-3 pf-hero', [
    'Penfold dashboard: the yearly goal ring, with contributions paused',
    'Penfold saving: monthly amount, payment day, growth chart and debit details',
    'Penfold Combine: request submitted for a pension with Aviva'])) + '\n'

# ---- Jun: live in 7 days
body += kit.section(
    kit.block('The first version went live in 7 days. Signing up took over 15 minutes.',
              'I joined 7 days before a funding deadline that needed a live product with real customers, and I knew nothing about pensions. '
              'Day 1, I read the proof of concept’s code and sketched. Day 2, I checked every required step was covered. '
              'Day 3, it was ready. Day 4, it went to our developer, with 3 days to ship.',
              'With more time, I’d have made it shorter. But engineering was building on the same code as me, so I kept the flow '
              'as close to the proof of concept as I could, to stay off their own tight deadline. Our first customers signed up that week, '
              'and funding was secured. The flow was 10 pages and 33 steps long.'),
    kit.panel(kit.fig([
        (duo('sketches', 'Day-one sketches: notes, a 3D pot, dashboard layouts, the donut and the transaction rows'),
         'Day 1: notes and sketches for the pot, the donut and the transaction view.'),
        (s('first-onboarding', 'The first onboarding, all 10 pages: the 3 things to know, sign-up, savings path and calculator, '
           'plan selection, the full sign-up form, documents, monthly payment, standing order and confirmation'),
         'The first onboarding, all 10 pages. Personal details were split over 2 of them, far apart: the 2nd and the 6th.'),
    ], 'cs-1 pf-wide')))

# ---- Jul: modules
body += kit.section(
    kit.block('Around 80% dropped off. I&nbsp;broke onboarding into modules.',
              'Nothing was saved until the very end, so anyone who stopped halfway had to start again, and most never came back. '
              'Our investors watched acquisition closely, and I had seen it coming.',
              'I grouped the 33 steps into modules, each one finished on its own, whenever it suited you. That meant changing our data model: '
              'accounts assumed one or more pensions, so an account with none didn’t work. The new onboarding had half the screens, '
              'in a logical order: how much to save, then how to invest it, and only once you’d committed, your personal details.'),
    kit.panel(kit.fig([
        (s('steps-33', 'The first onboarding’s 33 steps, page by page, in coloured groups: the 3 things to know, sign-up, '
           'the savings calculator, monthly payment, choosing a fund, documents, the sign-up form, and the standing order'),
         'The 33 steps of the first flow, in the groups that became modules.'),
        (s('modular-onboarding', 'The modular onboarding: contribution, investment risk level, personal info, Direct Debit, and done'),
         'The modular onboarding: how much to save, how to invest it, then personal details and the Direct Debit.'),
    ], 'cs-1 pf-wide')))

# ---- mobile feeds desktop
body += kit.section(
    kit.block('I argued for desktop. The live data disagreed.',
              'One developer meant one platform. I favoured desktop, because a mobile-only pension would look less serious. '
              'The live data quickly disagreed: not having mobile was our biggest cause of drop-off.',
              'Building the mobile views from the desktop ones, I found most components only needed new spacing, a new size, or a part '
              'shown or hidden. So I made mobile the source that fed desktop: one set of components, built once. It halved the engineering '
              'load and let us ship daily, at the cost of a few desktop screens that didn’t look or work as well as they could. '
              'Mobile and modules together tripled signups, from about 30 to 100 a month.'),
    kit.panel(kit.fig([
        (pic('components', 'The dashboard on mobile, desktop and mobile, every component outlined by the change it needed: '
             'green for none, blue for spacing, yellow for size, red for shown or hidden and size', 'components-sm'),
         'The dashboard from one set of components. Green: no change. Blue: spacing. Yellow: size. Red: shown or hidden, and size.'),
        (s('duo-fund', 'Choosing a fund, on desktop and on mobile', maxw=820), 'Choosing a fund, built once, on desktop and on mobile.'),
    ], 'cs-1 pf-wide')))

# ---- Sep: instant pension
def relay(title, steps, cls=''):
    li = ''.join(f'<li><span class="pf-n">{i + 1:02d}</span><span class="pf-t">{t}</span>{f"<span class=pf-h>{h}</span>" if h else ""}</li>'
                 for i, (t, h) in enumerate(steps))
    return f'<div class="pf-relay {cls}"><h3>{title}</h3><ol>{li}</ol></div>'
C = lambda t, k='': f'<code class="{k}">{t}</code>'
before = relay('6 days to a pension', [
    (f'Once the user finishes onboarding, Penfold creates a request for a pension and a {C("userID")}', ''),
    (f'Penfold passes it on to the <b>Custodian</b>, to create {C("custodianID")}', 'up to 24 hours'),
    (f'Penfold receives the new ID and passes it on to the <b>Operator</b>, to create {C("operatorID")}', 'up to 72 hours'),
    (f'Penfold receives the new ID and passes it on to the <b>Bank</b>, to create {C("bankID")}', 'up to 48 hours'),
    (f'With all 4 IDs, Penfold creates the {C("pension", "pf-key")}', 'up to 144 hours in all'),
])
after = relay('Instant pension', [
    (f'Once the user finishes onboarding, Penfold creates a {C("userID")}, 2 {C("provisionalIDs")}, and the {C("pension", "pf-key")}', 'instant'),
    (f'The <b>Custodian</b>, <b>Operator</b>, and <b>Bank</b> receive the {C("userID")} and the {C("provisionalIDs")}', ''),
    (f'The <b>Custodian</b>, <b>Operator</b>, and <b>Bank</b> take up to 72h to create {C("custodianID")}, {C("operatorID")}, and {C("bankID")}', ''),
    ('Penfold receives the new IDs, updates the ID ledger, the <b>Operator</b>, and the <b>Bank</b>', ''),
    ('With all 4 IDs, Penfold creates… no wait, we’ve done this part instantly, in the first step', ''),
], 'pf-after')
body += kit.section(
    kit.block('Signup took minutes. The pension took up to 6&nbsp;days.',
              'Penfold had no licence of its own, so every pension went through 3 partners and needed 4 IDs, made one after another: ours, then the Custodian’s, '
              'the Operator’s and the Bank’s. Up to 24 hours, then 72, then 48: bad, then much worse, then no relief. A wait that bad gets '
              'tolerated, where an unbearable one gets fixed. That’s the region-beta paradox, and I had to crack it.',
              'I offered our partners help to speed up their side. They declined, and in explaining why, told me their ID checks were manual, '
              'and a wrong ID was simply replaced, with no penalty. So we sent 2 provisional IDs at once, tracked every one, and swapped in each '
              'real ID as it arrived. The pension existed the moment signup ended, a first in our industry. Built, tested and launched that afternoon.',
              'It almost didn’t work: money paid in couldn’t be received until all the IDs were real. But the investment fund took '
              'a few days to accept its first sum, so it acted as an unofficial escrow, covering every edge case.'),
    kit.panel(f'<div class="pf-relays">{before}{after}</div>'),
    kit.panel(kit.fig(zip([s(f'shipped-{i}', a) for i, a in enumerate([
        'Sign up for free: email and password', 'Welcome: 3 steps, investment fund first, 25% complete',
        'Invest: select risk level, Level 1 selected', 'Welcome: personal information complete, payment details left, 75% complete',
        'Dashboard: investment fund, next payment and the yearly goal'], 1)], [
        '<b>Sign up.</b> Email and password.', '<b>Welcome.</b> 3 steps, 25% done.', '<b>Invest.</b> Pick a risk level.',
        '<b>Welcome.</b> 1 step left, 75% done.', '<b>Dashboard.</b> The pension, there at once.']), 'cs-5'), 'pf-tight'))

# ---- Oct: tuning
body += kit.section(
    kit.block('With the big leaks patched, I went after single-digit gains.',
              'We checked the funnel daily, and every drop was discussed at the morning stand-up. I followed up with FullStory, '
              'rage clicks and coffee. Every Friday, Support and I, and sometimes a guest user, went through the week’s top complaints and requests.',
              'I started a voluntary beta programme for users keen to try new things and give feedback. When we shipped what a user '
              'had asked for, I thanked them personally, and every fix on a reported bug or feature got an auto-reply.'),
    kit.panel(kit.fig([
        (duo('montage', 'The savings estimate prototype: 12 screens, wireframe to high fidelity, wired up with interaction lines and '
             'annotated in handwriting: review copy, more contrast, check touch targets, not helpful for small values, '
             'allows inconsistent state, spacing', small='montage-sm'),
         'The Estimate screen in 12 states, wireframe to final, wired as a prototype, with review notes: copy, contrast, '
         'touch targets, an inconsistent state.'),
    ], 'cs-1 pf-wide')))

body += kit.section(
    kit.block('“But what if I die?” Asked in the morning, shipped that afternoon.',
              'That’s how Joe T. wrapped up a Friday guest session. After the meeting, I asked Support to call our partners: '
              'nominating a beneficiary was a manual process, and all we needed were a few inputs.',
              'I put up a single screen, built entirely from existing components, and challenged the engineers to ship it before drinks. '
              'We thanked Joe from the pub.'),
    kit.panel(kit.fig(zip([s(f'beneficiary-{i}', a) for i, a in enumerate([
        'Nominate beneficiary: empty form, Nominate switched off', 'Nominate beneficiary: filled, declaration accepted',
        'Nominate beneficiary: success'], 1)], [
        '<b>Empty.</b> Nominate stays off.', '<b>Filled.</b> Declaration accepted.', '<b>Done.</b> Records being updated.']), 'cs-3')))

# ---- Dec: targeting
body += kit.section(
    kit.block('Signups stalled at 100 a month, so I&nbsp;proposed a new target: people with a pension.',
              'For months we tried to educate people without a pension, the self-employed in particular. They simply didn’t seem to care. '
              'With no clear holes left in the product, I proposed we target those who’d proven they cared, by already having one.',
              'Combine, which moves a pension from another provider into Penfold, had been in the product from the start. On our website '
              'it sat 9th, dead last. The site was already a bit stiff, so we redesigned all of it, and Combine moved up to 3rd.'),
    kit.panel(kit.fig([
        (pic('web-before', 'The Penfold website before: hero “Create a new pension in minutes”, the page as a minimap with '
           'Find and combine marked 9th from the top, and the Find and combine section', 'web-before-sm'),
         '<b>Before.</b> “Create a new pension in minutes.” Find and combine, 9th from the top.'),
        (pic('web-after', 'The Penfold website redesigned: hero “Create a new pension, or Combine existing ones”, the page as a '
           'minimap with Combine old pensions marked 3rd from the top, and the Combine section', 'web-after-sm'),
         '<b>After.</b> “Create a new pension, or Combine existing ones.” Combine, 3rd from the top.'),
    ], 'cs-1 pf-wide')))

body += kit.section(
    kit.block('Combine became the flagship, and signups grew 6x.',
              'The new target made Combine the product’s flagship overnight, and put it at the top of my list. Any small improvement now had '
              'an outsized effect on growth, so we shipped every refinement as soon as it was ready.',
              'Signups grew from about 100 to 600 a month, and each one arrived with a pot.'),
    kit.panel(kit.fig(zip([s(f'combine-{i}', a) for i, a in enumerate([
        'Combine, first version: employer, provider, policy number and amount, all optional',
        'Combine: amount, scheme number, provider and the provider’s address, all required',
        'Combine: provider picked from a dropdown, no address',
        'Combine: a pop-up explaining the pension amount',
        'Combine: employer back, filled in for an Aviva pension',
        'Combine: success, with Combine another'], 1)], [
        '<b>01</b> Bare minimum. There from the start, not a priority for months.',
        '<b>02</b> Provider’s address required. With low usage we had filled it in ourselves; now we couldn’t.',
        '<b>03</b> Address gone: an exhaustive list of providers, picked from a dropdown.',
        '<b>04</b> Our first pop-up, easier to dismiss than a full page and a Back button.',
        '<b>05</b> Employer back, so users could name their pensions as they combined more pots.',
        '<b>06</b> Combine another, without starting from scratch.']), 'cs-3 pf-combine')))

# ---- transaction history, designed backwards
body += kit.section(
    kit.block('Transaction history waited for months. Then I&nbsp;designed it backwards.',
              'For months there was no way to see your transactions: without the features that created them, there would be none to show. '
              'When its turn came, I designed it as far ahead as I could, then dialled it back to a first version: a list with 3 properties, '
              'opened from the menu.',
              'Every version after it stood on its own and set up the next: types before filters, filters before totals, and the most complex, '
              'least essential part last, so engineering had room for other priorities in between. By the last one, combined pots showed up '
              'in the list as they moved, and a request that needed action said so.'),
    kit.panel(kit.fig(zip([s(f'tx-{i}', a) for i, a in enumerate([
        'Transactions, first version: a page with Paid in, Tax bonus, Combine and Referral rows, each with a date and an amount',
        'Transactions on the dashboard: rows with type icons, a tax bonus expected in 8 days and a referral processing',
        'Transactions with a type filter bar and notifications: a payment expected, a Funding Circle pension processing, and a yearly total of £23,392',
        'Transactions filtered to Combine: Funding Circle processing, Catapult and Aviva combined, and a McDonalds request that needs action'], 1)], [
        '<b>v0.</b> A page off the menu: what, when, how much.',
        '<b>Types and states.</b> On the dashboard, with expected and processing rows.',
        '<b>Filters and totals.</b> Filter by type, notifications, a yearly total.',
        '<b>Final.</b> Combine only: pots on their way, and one request that needs action.']), 'cs-4')))

# ---- Year 1: outcome
QUOTES = [('“Setting up my pension with Penfold took me 5mins.”', 'Bobby, 14 May 2020'),
          ('“I’ve put off sorting out my pension for AGES as I always assumed it would be annoying and complicated.”', 'Kim, 13 May 2020'),
          ('“I’m a self-employed wedding photographer so I didn’t feel like I fit in properly with other providers.”', 'Cara, 14 May 2020'),
          ('“…customer service was not patronising just helpful”', 'Michelle, 18 May 2020'),
          ('“Having been trying to set up a pension for ages. This was really easy!”', 'Bennew05, 22 April 2020'),
          ('“Super simple and easy to set up”', 'Caroline, 22 April 2020'),
          ('“Great App!”', 'Daniela, 24 April 2020'),
          ('“Great app, simple, clean and no jargon, easy to understand and says what it does on the tin!”', 'LMKeys, 24 April 2020'),
          ('“Super helpful with deciding the right amount to submit monthly”', 'Kanisha, 1 May 2020'),
          ('“Great easy to use app, fantastic service”', 'Ed, 19 May 2020'),
          ('“So simple”', 'BPHollins, 4 June 2020'),
          ('“I’ve never set up a pension before, and this made it a breeze I had my account set up in 5 mins.”', 'TamIyn, 25 June 2020')]
reviews = ('<div class="pf-voices"><div class="pf-qhead"><span>App Store, April to June 2020 · 12 reviews, all five stars</span>'
           '<div class="pf-dots" id="pf-dots" aria-label="Reviews"></div></div>'
           '<div class="pf-qs" id="pf-qs" role="region" aria-roledescription="carousel" aria-label="App Store reviews" tabindex="0">'
           '<div class="pf-quote" aria-live="off">'
           + ''.join(f'<blockquote role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(QUOTES)}"{" hidden" if i else ""}>'
                     f'<p class="pf-q">{q}</p><p class="pf-who">{w}</p></blockquote>' for i, (q, w) in enumerate(QUOTES))
           + '</div><div class="pf-nav">'
           '<button type="button" data-d="-1" aria-label="Previous review"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg></button>'
           '<button type="button" data-d="1" aria-label="Next review"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg></button>'
           '</div></div></div>')
body += kit.section(
    kit.block('From 0 to 3,000 savers, and £4M under management, in year one.',
              'For months the market challenged us, and we challenged everything else: how fast our partners moved, and how much our '
              'audience actually cared. We kept failing until we didn’t. The one thing never up for debate was how well we served our users.',
              'To this day, Penfold is the best working experience I’ve had, and a true 0 → 1.'),
    reviews)

body += '<section class="pf-close"><p>Ship often.<br>Make it fast.<br>Target accordingly.</p></section>\n'

TINT = '#ff5081'      # Penfold's pink: its buttons (Sign up, Save, Combine, Create account) and the yearly-goal ring
CSS = """
.pf-hero{max-width:900px}
.cs-5{grid-template-columns:repeat(5,1fr)}
.cs-row figcaption b,.cs-3 figcaption b{margin-right:0}
.pf-wide figcaption{max-width:60ch}
.pf-wide figure+figure{margin-top:clamp(24px,4vw,56px)}
.pf-tight{margin-top:16px}
/* paper pictures (sketches, the Estimate montage): no shadow; white paper sinks into the panel in light, black in dark */
.cs-shot.pf-flat{filter:none;mix-blend-mode:multiply}
@media (prefers-color-scheme:dark){.cs-shot.pf-flat{mix-blend-mode:screen}}
/* the 2 fixed diagrams: 6 days to a pension, and the instant pension */
.pf-relays{display:grid;grid-template-columns:1fr 1fr;gap:40px clamp(32px,5vw,72px)}
.pf-relay h3{font-size:14px;font-weight:400;color:var(--soft);padding-bottom:10px;border-bottom:1px solid var(--rule)}
.pf-relay ol{list-style:none}
.pf-relay li{display:grid;grid-template-columns:32px minmax(0,1fr);gap:2px 12px;padding:12px 0;border-bottom:1px solid var(--rule);font-size:15px;line-height:1.5;color:var(--ink)}
.pf-relay b{font-weight:600}
.pf-n{font-size:13px;color:var(--soft);font-variant-numeric:tabular-nums;padding-top:2px}
.pf-h{grid-column:2;font-size:13px;color:var(--soft)}
.pf-relay li:last-child .pf-h{color:var(--ink);font-weight:600}
.pf-after li:first-child .pf-h{color:var(--ink);font-weight:600}
.pf-after li:not(:first-child) .pf-t{color:var(--soft)}
.pf-after li:not(:first-child) b{font-weight:400}
.pf-relay code{font:500 12.5px/1 ui-monospace,"SF Mono",Menlo,monospace;padding:3px 6px;border-radius:4px;background:var(--bg);color:var(--ink);white-space:nowrap}
.pf-relay code.pf-key{background:var(--ink);color:var(--bg)}
.pf-after li:not(:first-child) code{color:var(--soft)}
/* App Store reviews, live: they cycle every 6s while on screen; hover or focus holds one; arrows and dots step */
.pf-voices{margin-top:clamp(48px,6vw,88px);border-top:1px solid var(--rule);padding-top:20px}
.pf-qhead{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;font-size:14px;color:var(--soft)}
.pf-dots{display:flex;gap:2px}
.pf-dots button{width:16px;height:16px;padding:0;border:0;background:transparent;cursor:pointer;display:grid;place-items:center}
.pf-dots button::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--soft);opacity:.4}
.pf-dots button[aria-current="true"]::before{background:var(--ink);opacity:1}
.pf-qs{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:24px;align-items:end;margin-top:clamp(24px,3vw,40px);outline:none}
.pf-quote{display:grid}
.pf-quote blockquote{grid-area:1/1;transition:opacity .4s ease}
.pf-quote blockquote[hidden]{display:block;opacity:0;visibility:hidden}
.pf-q{font:600 clamp(24px,3vw,40px)/1.2 "Inter Tight",Inter,sans-serif;letter-spacing:-.015em;color:var(--ink);max-width:28ch;text-wrap:balance}
.pf-who{margin-top:14px;font-size:15px;color:var(--body)}
.pf-nav{display:flex;gap:8px}
.pf-nav button{width:44px;height:44px;border-radius:50%;border:1px solid var(--rule);background:transparent;color:var(--ink);cursor:pointer;display:grid;place-items:center}
.pf-nav button:hover{border-color:var(--soft)}
.pf-nav svg{width:16px;height:16px}
.pf-qs:focus-visible,.pf-nav button:focus-visible,.pf-dots button:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
@media (prefers-reduced-motion:reduce){.pf-quote blockquote{transition:none}}
/* the closing line */
.pf-close p{font:600 clamp(38px,6.4vw,88px)/1.03 "Inter Tight",Inter,sans-serif;letter-spacing:-.022em;color:var(--ink)}
@media (max-width:860px){
  .pf-relays{grid-template-columns:1fr}
  .cs-5{grid-template-columns:repeat(3,1fr)}
}
@media (max-width:600px){
  .cs-5,.cs-4{gap:12px}
  .cs-4 figcaption{font-size:13px}
  .pf-combine{grid-template-columns:repeat(2,1fr)}
  .cs-5 figcaption{font-size:12px}
  .pf-qs{grid-template-columns:1fr}
  .cs-2{grid-template-columns:1fr}
}
"""
TAIL = """<script>
(function(){var r=document.getElementById('pf-qs'),q=r.querySelectorAll('blockquote'),live=r.querySelector('.pf-quote'),dots=document.getElementById('pf-dots'),i=0,held=false,seen=false,timer;
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(n){i=(n+q.length)%q.length;q.forEach(function(e,j){e.hidden=j!==i});dots.querySelectorAll('button').forEach(function(d,j){d.setAttribute('aria-current',j===i)})}
function tick(){clearTimeout(timer);if(still||held||!seen||document.hidden)return;timer=setTimeout(function(){go(i+1);tick()},6000)}
function step(d){live.setAttribute('aria-live','polite');go(i+d);tick()}
q.forEach(function(e,j){var d=document.createElement('button');d.type='button';d.setAttribute('aria-label','Review '+(j+1)+' of '+q.length);d.addEventListener('click',function(){step(j-i)});dots.appendChild(d)});
r.querySelectorAll('.pf-nav button').forEach(function(b){b.addEventListener('click',function(){step(+b.dataset.d)})});
r.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();step(d)}});
[r,dots].forEach(function(el){el.addEventListener('mouseenter',function(){held=true;tick()});el.addEventListener('mouseleave',function(){held=false;tick()})});
r.addEventListener('focusin',function(){held=true;tick()});r.addEventListener('focusout',function(){held=false;live.setAttribute('aria-live','off');tick()});
document.addEventListener('visibilitychange',tick);
if(window.IntersectionObserver)new IntersectionObserver(function(es){seen=es[0].isIntersecting;tick()},{threshold:.5}).observe(r);go(0)})();
</script>
"""
K.write_case('penfold', 'Penfold · Cesar Garcia', body, tint=TINT, css_extra=CSS, tail_extra=TAIL,
             desc='Pensions took days. I made ours instant.')
