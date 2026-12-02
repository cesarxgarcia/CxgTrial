#!/usr/bin/env python3
"""Penfold case, cxg v2 (Clarus design via kit_cxg). Sources and conflicts: _work/intake.md; every screen and its verdict:
_work/screens.md. Screens: v1's 3x captures of the live page (_work/cap.py + _work/prep.py) and, new in v2, the 2024 Figma
page's 33-step map, component map and transaction screens (_work/v2/prep2.py). The 2 ID diagrams and the App Store reviews
carousel are live HTML.
Run: python3 penfold/build.py"""
import json, sys; sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
kit = K.kit
K.VERSION = 'v3.1'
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
    'Pensions took days.<br>I made ours instant.<br>Then I found who wanted one.',
    'Penfold is a UK pension you open and manage on your phone or computer. Creating one took 3 partners, each waiting on the '
    'one before: up to 6 days. My provisional IDs created it the moment signup ended. Then I moved our target from people who '
    'didn’t want a pension to people who already had one, and signups grew from about 100 to 600 a month.',
    [('Role', 'Founding Designer'), ('Years', '2019–20'), ('Product', 'Pension app'),
     ('Market', 'B2C, private pensions'), ('Platform', 'Responsive web')])
body += kit.panel(row(['hero-1', 'hero-2', 'hero-3'], 'cs-3 pf-hero', [
    'Penfold dashboard: the yearly goal ring, with contributions paused',
    'Penfold saving: monthly amount, payment day, growth chart and debit details',
    'Penfold Combine: request submitted for a pension with Aviva'])) + '\n'

# ---- the moment: a section whose proof is a decision, not a screen (reusable: copy moment() and its CSS into any case)
def moment(idea, rows, note='', head=('Before', 'After')):
    """idea: the move in one line (display serif). rows: (name, before, after), read row by row. note: one line under it."""
    tr = ''.join(f'<div class="mo-r" role="row"><span class="mo-k" role="rowheader">{k}</span>'
                 f'<span class="mo-b" role="cell">{b}</span><span class="mo-a" role="cell">{a}</span></div>' for k, b, a in rows)
    return (f'<div class="cs-panel mo"><p class="mo-idea">{idea}</p>'
            f'<div class="mo-t" role="table" aria-label="{kit.esc(head[0])} and {kit.esc(head[1])}">'
            f'<div class="mo-r mo-h" role="row"><span role="columnheader"></span><span role="columnheader">{head[0]}</span>'
            f'<span role="columnheader">{head[1]}</span></div>{tr}</div>'
            + (f'<p class="mo-note">{note}</p>' if note else '') + '</div>')

# ---- 1. live in 7 days
body += kit.section(
    kit.block('The first version went live in 7 days, ugly on purpose.',
              'Penfold had a proof of concept and no customers. I joined as first hire, 7 days before a funding round that needed a live '
              'product with real customers, and I knew nothing about pensions. Day 1, I read the proof of concept’s code and sketched. '
              'Day 4, it went to our developer, with 3 days to ship.',
              'The code depended on the order of its questions, so I kept the flow as it was, rather than hand engineering a rewrite on '
              'the same deadline. It shipped at 10 pages and 33 steps, over 15 minutes to sign up. With more time, I’d have made it shorter. '
              'A dozen customers signed up that week, and the round closed.'),
    kit.panel(kit.fig([
        (duo('sketches', 'Day-one sketches: notes, a 3D pot, dashboard layouts, the donut and the transaction rows'),
         'Day 1: notes and sketches for the pot, the donut and the transaction view.'),
        (s('first-onboarding', 'The first onboarding, all 10 pages: the 3 things to know, sign-up, savings path and calculator, '
           'plan selection, the full sign-up form, documents, monthly payment, standing order and confirmation'),
         'The first onboarding, all 10 pages. Personal details were split over 2 of them, far apart: the 2nd and the 6th.'),
    ], 'cs-1 pf-wide')))

# ---- 2. modules
body += kit.section(
    kit.block('Around 80% dropped off. The account was the pension, so I&nbsp;split them.',
              'Around 80% of the people our website sent never finished signing up. Every morning I watched where they stopped, in FullStory '
              'session replays. Nothing was saved until the very end: creating the account and creating the pension were the same event, so '
              'leaving halfway meant coming back to nothing. Most never came back.',
              'I worked with our developer to split them: an account on just an email and password, and the rest in modules you could finish '
              'whenever it suited you. The new flow had half the screens, in the order people think: how much to save, then how to invest it, '
              'and your personal details only once you’d committed.'),
    kit.panel(kit.fig([
        (s('steps-33', 'The first onboarding’s 33 steps, page by page, in coloured groups: the 3 things to know, sign-up, '
           'the savings calculator, monthly payment, choosing a fund, documents, the sign-up form, and the standing order'),
         'The 33 steps of the first flow, in the groups that became modules.'),
        (s('modular-onboarding', 'The modular onboarding: contribution, investment risk level, personal info, Direct Debit, and done'),
         'The modular onboarding: how much to save, how to invest it, then personal details and the Direct Debit.'),
    ], 'cs-1 pf-wide')))

# ---- 3. mobile feeds desktop
body += kit.section(
    kit.block('I argued for desktop. The live data disagreed.',
              'One developer meant one platform. I argued for desktop: a pension that only worked on a phone would look less serious, and '
              'with money, trust is everything. The live data quickly disagreed: not having mobile was our biggest cause of drop-off.',
              'Drawing the mobile views, I found most components were the same as on desktop, give or take spacing, size, or a part shown '
              'or hidden. So I made mobile the source that fed desktop: one set of components, built once. It halved the engineering load '
              'and let us ship daily, at the cost of a few desktop screens that weren’t as good as they could be. '
              'Mobile and modules together tripled signups, from about 30 to 100 a month.'),
    kit.panel(kit.fig([
        (pic('components', 'The dashboard on mobile, desktop and mobile, every component outlined by the change it needed: '
             'green for none, blue for spacing, yellow for size, red for shown or hidden and size', 'components-sm'),
         'The dashboard from one set of components. Green: no change. Blue: spacing. Yellow: size. Red: shown or hidden, and size.'),
        (s('duo-fund', 'Choosing a fund, on desktop and on mobile', maxw=820), 'Choosing a fund, built once, on desktop and on mobile.'),
    ], 'cs-1 pf-wide')))

# ---- 4. the wait, and moment 1: provisional IDs
body += kit.section(
    kit.block('Signing up took minutes. The pension took 3 partners and up to 6&nbsp;days.',
              'Penfold had no licence of its own yet, so every pension went through 3 partners in a row, each waiting on an ID from the one '
              'before. Until the last one came back, the pension didn’t exist, and nobody could pay in.',
              'My first fix was a word: call it a pot until the pension existed. It broke on the first top-up, because the money had nowhere '
              'to go. So, with a healthy mix of optimism and arrogance, I offered the partners help to speed up. They declined, and in '
              'explaining why, they told me what I needed: their ID checks were manual and rare, and a wrong ID was simply replaced with '
              'the right one.'),
    moment('The IDs always came back. So&nbsp;we stopped waiting in line.', [
        ('The order', 'One partner after another', 'All 3 partners at once'),
        ('The wait', 'Up to 24 hours, then 72, then 48: bad, then much worse, then no relief', 'The longest one, up to 72 hours'),
        ('The IDs', 'Each partner waits for the last one’s', 'Provisional IDs, each swapped for the real one as it arrives'),
        ('The pension', 'Up to 6 days after signup', 'The moment signup ends'),
    ], 'The idea was mine. Our engineers built it in half a day, and tracked every provisional ID until its real one replaced it.'),
    kit.panel(kit.fig(zip([s(f'shipped-{i}', a) for i, a in enumerate([
        'Sign up for free: email and password', 'Welcome: 3 steps, investment fund first, 25% complete',
        'Invest: select risk level, Level 1 selected', 'Welcome: personal information complete, payment details left, 75% complete',
        'Dashboard: investment fund, next payment and the yearly goal'], 1)], [
        '<b>Sign up.</b> Email and password.', '<b>Welcome.</b> 3 steps, 25% done.', '<b>Invest.</b> Pick a risk level.',
        '<b>Welcome.</b> 1 step left, 75% done.', '<b>Dashboard.</b> The pension, there at once.']), 'cs-5')))

# ---- 5. the loop, and Joe
body += kit.section(
    kit.block('“But what if I die?” Asked in the morning, shipped that afternoon.',
              'Every Friday, Support and I went through the week’s top complaints and requests, sometimes with a user as our guest. '
              'Joe T. ended one of those sessions with that question, as a joke. None of my flows had ever considered it.',
              'After the meeting, I asked Support to call our partners: nominating a beneficiary was a manual process, and all we needed '
              'were a few inputs. I put up a single screen, built entirely from existing components, and challenged the engineers to ship '
              'it before drinks. We thanked Joe from the pub. Joe was happy. We weren’t.'),
    kit.panel(kit.fig(zip([s(f'beneficiary-{i}', a) for i, a in enumerate([
        'Nominate beneficiary: empty form, Nominate switched off', 'Nominate beneficiary: filled, declaration accepted',
        'Nominate beneficiary: success'], 1)], [
        '<b>Empty.</b> Nominate stays off.', '<b>Filled.</b> Declaration accepted.', '<b>Done.</b> Records being updated.']), 'cs-3')))

# ---- 6. moment 2: the new target
body += kit.section(
    kit.block('Signups stalled at 100 a month, so I&nbsp;went after people who already had a pension.',
              'For months we tried to teach people without a pension why they needed one, the self-employed in particular: the free money '
              'from the government, and what a few pounds today grow into. We even brought in a marketing expert. Nothing landed: they simply '
              'didn’t seem to care, and there were no clear holes left in the product to blame.',
              'So I proposed the opposite: people who already had a pension, often several, left with old employers. They had proven they '
              'cared. Winning them meant beating other providers on product, a fight I’d pick any day, and their friends would follow. '
              'The product was ready for them: Combine, which moves an old pension into Penfold, had been there from the start, barely used.'),
    moment('Stop selling pensions to people who don’t care. Win the ones who&nbsp;do.', [
        ('Who', 'People without a pension, mostly the self-employed', 'People with a pension, often several'),
        ('What we said', 'Free money from the government', 'How simple and fast Penfold is'),
        ('The fight', 'Educating every signup first', 'Product merit, against other providers'),
        ('The way in', 'A new, empty pension', 'Combine, with a pot from day one'),
    ], 'We were already redesigning the website, so the new message went straight onto it.'),
    kit.panel(kit.fig([
        (pic('web-before', 'The Penfold website before: hero “Create a new pension in minutes”, the page as a minimap with '
           'Find and combine marked 9th from the top, and the Find and combine section', 'web-before-sm'),
         '<b>Before.</b> “Create a new pension in minutes.” Find and combine, 9th from the top.'),
        (pic('web-after', 'The Penfold website redesigned: hero “Create a new pension, or Combine existing ones”, the page as a '
           'minimap with Combine old pensions marked 3rd from the top, and the Combine section', 'web-after-sm'),
         '<b>After.</b> “Create a new pension, or Combine existing ones.” Combine, 3rd from the top.'),
    ], 'cs-1 pf-wide')))

# ---- 7. Combine
body += kit.section(
    kit.block('Combine became the flagship overnight, and signups grew 6x.',
              'Most new users now went straight to Combine, so every improvement shipped the moment it was ready, some days more than once. '
              'I hated the first two versions, but each beat what we had, and together they carried hundreds of requests.',
              'The form asked for the old provider’s postal address. Nobody knows that, so we compiled every provider’s address '
              'ourselves, and the question became a dropdown. Signups grew from about 100 to 600 a month, and each one arrived with a pot.'),
    kit.panel(kit.fig(zip([s(f'combine-{i}', a) for i, a in [
        (1, 'Combine, first version: employer, provider, policy number and amount, all optional'),
        (2, 'Combine: amount, scheme number, provider and the provider’s address, all required'),
        (3, 'Combine: provider picked from a dropdown, no address')]], [
        '<b>Bare minimum.</b> There from the start, barely touched for months.',
        '<b>Address required.</b> With few requests we had filled it in ourselves; now we couldn’t.',
        '<b>Address gone.</b> Every provider in a dropdown, its address already on file.']), 'cs-3')))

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
              'A dozen customers in week one became 3,000 savers by the end of the year. Two moves did most of it, and neither was a screen: '
              'a pension that stopped waiting on its partners, and a target that already cared.',
              'The design is what made them pay. Everything built while nobody was coming, the onboarding you could finish later, one set '
              'of components, the Friday sessions, was ready when they came.'),
    reviews)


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
/* the moment: a decision with no screen. The idea in the page's only serif, then before and after, row by row */
.cs-panel.mo{padding:clamp(36px,6.5vw,96px) clamp(20px,6vw,88px)}
.mo-idea{font:400 clamp(34px,4.9vw,66px)/1.04 "Instrument Serif",Georgia,serif;letter-spacing:-.01em;color:var(--ink);max-width:19ch;text-wrap:balance}
.mo-t{margin-top:clamp(36px,5.5vw,72px)}
.mo-r{display:grid;grid-template-columns:minmax(96px,.55fr) 1fr 1fr;gap:6px clamp(16px,3vw,40px);padding:16px 0;border-top:1px solid var(--rule);font-size:16px;line-height:1.45}
.mo-r.mo-h{border-top:0;padding:0 0 10px;font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-k{font:500 12px/1.9 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-b{color:var(--soft)}
.mo-a{color:var(--ink);font-weight:600}
.mo-note{margin-top:clamp(20px,2.5vw,32px);padding-top:16px;border-top:1px solid var(--rule);font-size:15px;line-height:1.5;color:var(--body);max-width:60ch}
@media (max-width:600px){
  .mo-r{grid-template-columns:1fr 1fr}
  .mo-r .mo-k{grid-column:1/-1}
  .mo-r.mo-h span:first-child{display:none}
}
/* the closing line */
.pf-close p{font:600 clamp(38px,6.4vw,88px)/1.03 "Inter Tight",Inter,sans-serif;letter-spacing:-.022em;color:var(--ink)}
@media (max-width:860px){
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
HEAD = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">'
K.write_case('penfold', 'Penfold · Cesar Garcia', body, tint=TINT, css_extra=CSS, tail_extra=TAIL, head_extra=HEAD,
             desc='Pensions took days. I made ours instant. Then I found who wanted one.')
