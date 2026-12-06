#!/usr/bin/env python3
"""Penfold, the LIVE cxg page (~/Claude/Portfolio/penfold/index.html) redone in the Confirmo v14 design (BRIEF-live-redo.md,
2026-12-06). Same story, title, lede, section titles, order, numbers and screens. Copy: Cindy, REWRITE mode, his lines cut and
never reworded; side copy folded into each section's one block. Screens: captured from the live page's HTML screens
(tools/grab.py, dsf 3, webp q90); the annotated prototype, the website swap, the Combine stepper and the reviews stay live.
Run: python3 penfold-live/build.py (from ~/Claude/CxgCases)"""
import os, re, sys, html as _html
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
D = os.path.dirname(os.path.abspath(__file__))
from PIL import Image   # noqa: E402
SZ = {}
WORDS = []

def size(name):
    if name not in SZ: SZ[name] = Image.open(f'{D}/img/{name}.webp').size
    return SZ[name]

def s(name, alt, cls=''):
    w, h = size(name)
    t = kit.shot(f'img/{name}.webp', alt, w=w, h=h)
    return t.replace('class="cs-shot"', f'class="cs-shot {cls}"', 1) if cls else t

def block(h, *ps):
    n = sum(len(re.sub(r'<[^>]+>', '', p).split()) for p in ps); WORDS.append((h[:38], n))
    assert n <= 115, (h, n)
    return kit.block(h, *ps)

def fig1(inner, cap, cls=''):
    """one visual, one caption line under it"""
    return f'<div class="cs-row cs-1 {cls}"><figure>{inner}<figcaption class="cs-wide">{cap}</figcaption></figure></div>'

def eq(items, hmax, ring=()):
    """a row of screens at ONE height (Confirmo v14's eq): each figure grows in proportion to its aspect ratio"""
    total = sum(size(n)[0] / size(n)[1] for n, _ in items)
    f = ''
    for i, (n, a) in enumerate(items):
        w, h = size(n)
        img = f'<div class="pf-rw">{s(n, a)}</div>' if i in ring else s(n, a)
        f += f'<figure style="flex:{w / h:.4f} 1 0%">{img}</figure>'
    return f'<div class="pf-eq" style="--sum:{total:.4f};--gn:{len(items) - 1};--hm:{hmax}px">{f}</div>'

def cols(prefix, groups, alts, gap, maxw, ring=(), cls=''):
    """the live page's screen-by-screen strips: columns of stacked pages, every column the same height"""
    out, k = '', 0
    for g in groups:
        c = ''
        for _ in range(g):
            k += 1
            img = s(f'{prefix}-{k:02d}', alts[k - 1])
            c += f'<div class="pf-pg{" pf-rw" if k in ring else ""}">{img}</div>'
        out += f'<div class="pf-col">{c}</div>'
    return f'<div class="pf-cols {cls}" style="--n:{len(groups)};--gp:{gap}%;max-width:{maxw}px">{out}</div>'

# ---------------------------------------------------------------- top
body = ('<i class="page" id="pf-theme" data-theme="light" hidden></i><script>(function(){var p=document.getElementById("pf-theme"),r=document.documentElement;'
        'function s(){p.setAttribute("data-theme",r.getAttribute("data-theme")==="dark"?"dark":"light")}s();'
        'new MutationObserver(s).observe(r,{attributes:true,attributeFilter:["data-theme"]})})();</script>\n')
body += K.top(
    'Pensions took days.<br><em>Ours took minutes.</em>',
    'First hire. Shipped an ugly, slow, and cumbersome first version within 7 days. And in less than a year, iterated our '
    'way into 3,000 savers and £4M under management.',
    [('Role', 'Founding Designer, first hire'), ('Timeline', 'Jun 2019 to May 2020'), ('Users', 'UK savers'),
     ('Time well spent', '1 year'), ('Market', 'Pensions · B2C fintech, mobile and web')])
body += ('<div class="pf-hero"><img src="img/hero.webp" width="2500" height="1406" fetchpriority="high" alt="Five Penfold app screens on '
         'tilted phones beside the Penfold logo, App Store and Google Play badges and five Trustpilot stars"></div>\n')

# ---------------------------------------------------------------- 1. Jun, shipping
A_ALT = ['First onboarding, page 1: 3 things you really need to know about pensions', 'First onboarding, page 2: sign up for your new pension',
         'First onboarding, page 3: how much would you like to save each month', 'First onboarding, page 4: help me decide how much to save',
         'First onboarding, page 5: choose how your money is managed', 'First onboarding, page 6: sign up, address, identity and bank details',
         'First onboarding, page 7: a few docs to agree to', 'First onboarding, page 8: set your monthly payment',
         'First onboarding, page 9: set up your standing order', 'First onboarding: you’re all set']
sketch = ('<img class="pf-sk pf-lt" src="img/sketches-strip-pink.webp" width="3974" height="1210" alt="Day-one sketches for Penfold: notes, a 3D pot, '
          'dashboard layouts, the donut and transaction rows"><img class="pf-sk pf-dk" src="img/sketches-strip-dark.webp" width="3974" height="1210" alt="" aria-hidden="true">')
body += kit.section(
    block('Proof of concept to live product in 7 days.',
          'If I had had more time, I’d’ve made a shorter onboarding. But I joined 7 days from a funding deadline that needed a '
          'live product with real customers. And I knew nothing about pensions.',
          'Engineering was leaning on the same source code as me, and to avoid adding to their own tight deadline, I made the '
          'call to keep the flow as close to the proof of concept as possible.',
          'We made the deadline. The flow was 10 pages and 33 steps long, took more than 15 minutes to finish, and needed up to '
          '6 days to set up a pension. Funding secured.'),
    kit.panel(fig1(sketch, '<b>Day 1.</b> Read code from proof of concept, start sketching.'), cls='pf-flat'),
    kit.panel(fig1(cols('onb-a', [2, 2, 1, 2, 3], A_ALT, 7.23, 1000, ring=(2, 6)),
                   '<b>Day 4.</b> Handover to our developer, with three days to ship it. Ringed: related inputs, sitting far apart.')))

# ---------------------------------------------------------------- 2. Jul, onboarding
B_ALT = ['Modular onboarding, 1: Contribution, decide how much to save', 'Modular onboarding, 2: Invest, select risk level',
         'Modular onboarding, 3: Personal info, address, legal, terms and conditions', 'Modular onboarding, 4: set up your Direct Debit',
         'Modular onboarding: you’re all set']
def duo(k, alt):
    return (f'<div class="pf-duo" role="img" aria-label="{alt}">{s(f"duo-dt-{k:02d}", "", "pf-dt")}{s(f"duo-mb-{k:02d}", "", "pf-mb")}</div>')
body += kit.section(
    block('Added mobile and modular onboarding. Signups tripled.',
          'The long onboarding secured a win, but bled users from day one. Drop-off was around 80%, which hurt acquisition and '
          'growth, metrics our investors paid close attention to.',
          'Clean, with room to breathe, the revised onboarding had half the screens, in a logical flow. Making it modular '
          'required us to change our data model. Accounts assumed one or more pensions, so zero didn’t work and our initial '
          'flow couldn’t save progress, as there wasn’t an account yet.',
          'With a few tweaks to the components, I made a mobile flow that gave us the desktop one for free. And free we could '
          'handle.'),
    kit.panel(fig1(cols('onb-b', [2, 1, 2], B_ALT, 4.18, 900, ring=(3,), cls='pf-b'),
                   '<b>Modular.</b> How much to save, then how to invest it, and only once you’d committed, your personal information.')),
    kit.panel(kit.fig([(duo(1, 'Choosing a fund, on desktop and on mobile'), '<b>2 for 1.</b> One developer meant one platform.'),
                       (duo(2, 'The dashboard, on desktop and on mobile'), '<b>Dashboard.</b> Desktop and mobile, the same components.')], 'cs-2 pf-duos')))

# ---------------------------------------------------------------- 3. Sep, cracking
def relay(items, cls=''):
    return (f'<ol class="pf-relay {cls}">' + ''.join(f'<li><span class="st-n">{i + 1:02d}</span><span class="rl-t">{t}</span></li>'
                                                    for i, t in enumerate(items)) + '</ol>')
SLOW = relay(['Once the user finishes onboarding, Penfold creates a request for a pension and a <code>userID</code>',
              'Penfold passes it on to the <b>Custodian</b>, to create <code>custodianID</code>',
              'Penfold receives the new ID and passes it on to the <b>Operator</b>, to create <code>operatorID</code>',
              'Penfold receives the new ID and passes it on to the <b>Bank</b>, to create <code>bankID</code>',
              'With all 4 IDs, Penfold creates the <code class="pn">pension</code>'])
FAST = relay(['Once the user finishes onboarding, Penfold creates a <code>userID</code>, 2 <code>temporaryIDs</code>, and the <code class="pn">pension</code>',
              'The <b>Custodian</b>, <b>Operator</b>, and <b>Bank</b> receive the <code>userID</code> and the <code>temporaryIDs</code>',
              'The <b>Custodian</b>, <b>Operator</b>, and <b>Bank</b> take up to 72h to create <code>custodianID</code>, <code>operatorID</code>, and <code>bankID</code>',
              'Penfold receives the new IDs, updates the ID ledger, the <b>Operator</b>, and the <b>Bank</b>',
              'With all 4 IDs, Penfold creates&hellip; no wait, we’ve done this part instantly, in the first step'], 'first-done')
TRIO = ('<div class="pf-trio"><div class="cs-panel"><b>The Custodian</b><span>Up to 24 hours. Bad.</span></div>'
        '<div class="cs-panel"><b>The Operator</b><span>Up to 72 hours. Much worse.</span></div>'
        '<div class="cs-panel"><b>The Bank</b><span>Up to 48 hours. No relief.</span></div></div>')
FAST_ALT = ['Mobile onboarding: sign up for free', 'Mobile onboarding: welcome, three steps to set up', 'Mobile onboarding: Invest, select risk level',
            'Mobile onboarding: two steps complete, payment details left', 'Mobile onboarding: the dashboard, pension open']
body += kit.section(
    block('A pension in minutes, not days, or weeks.',
          'Signup was now just a few minutes. But creating the pension required a final step that could take up to 6 days. And '
          'the problem was a bank and two other parties, none of which shared our enthusiasm for speed.',
          'With some prodding, I learned their ID checks were manual, and if found, an incorrect ID could simply be overridden '
          'with a new one without consequence. It got me thinking: if we created a couple of temporary IDs, tracked them, and '
          'then replaced them accordingly, we’d have instant pensions, a first in our industry. Built, tested, and launched '
          'that afternoon.'),
    TRIO,
    kit.panel(kit.fig([(SLOW, '<b>6 days to a pension.</b> 4 IDs, up to 144 hours.'),
                       (FAST, '<b>Instant pension.</b> Slow, but instant!')], 'cs-2 pf-relays')),
    kit.panel(fig1(eq([(f'fast-{i + 1:02d}', a) for i, a in enumerate(FAST_ALT)], 520, ring=(2,)),
                   '<b>Unofficial escrow.</b> The investment fund took a few days to accept its first sum, covering every edge case.')))

# ---------------------------------------------------------------- 4. Oct, tuning
CRAFT = open(f'{D}/_work/craft.html').read()
PROTO_T = ('The savings estimate prototype: twelve screens, wireframe to high fidelity, wired up with interaction lines and annotated in '
           'handwriting: review copy, more contrast, check touch targets, not helpful for small values, allows inconsistent state, spacing')
proto = f'<div class="pf-proto"><iframe srcdoc="{_html.escape(CRAFT, quote=True)}" title="{PROTO_T}" scrolling="no" loading="lazy"></iframe></div>'
QUAD = ('<div class="pf-trio pf-quad">'
        '<div class="cs-panel"><b>Daily drops analysed.</b><span>We checked the funnel daily, and every drop was discussed at the morning stand-up.</span></div>'
        '<div class="cs-panel"><b>Customer Support gold mine.</b><span>Every Friday, Support and I, and the occasional guest user, went through the week’s top complaints and requests.</span></div>'
        '<div class="cs-panel"><b>A voluntary beta programme.</b><span>Some users are very keen to try new stuff, and eager to give feedback.</span></div>'
        '<div class="cs-panel"><b>Early users, kept in the loop.</b><span>When we shipped what a user had asked for, I thanked them personally.</span></div></div>')
body += kit.section(
    block('Amplifying the signal, listening for growth.',
          'Onboarding was fast, and the major leaks patched. So I turned to the quieter work: single-digit gains, and finding '
          'several of them.',
          '“But what if I die?” That’s how Joe T. wrapped a Friday guest session. So after the meeting, I asked Customer '
          'Support to call our partners and find out. Turns out it was a manual process (surprise!) and all we needed were a '
          'few inputs. So I put up a single screen, built entirely from existing components, and challenged the engineers to '
          'ship it before drinks that afternoon.',
          'So if it was all working, why the stale growth?'),
    kit.panel(fig1(proto, '<b>Estimate prototype.</b> Twelve screens, wireframe to high fidelity, annotated.'), cls='pf-wide'),
    QUAD,
    kit.panel(fig1(eq([('ben-01', 'Nominate beneficiary: the empty form'), ('ben-02', 'Nominate beneficiary: filled in, Nominate lit'),
                       ('ben-03', 'Nominate beneficiary: success')], 560),
                   '<b>Beneficiary.</b> From request in the morning, to shipped in the afternoon, to us thanking Joe from the pub!')))

# ---------------------------------------------------------------- 5. Dec, targeting
def web():
    v = lambda k, tag, capt, sect: (
        f'<img class="web-hero" data-v="{k}" style="left:0.000%;width:52.339%" src="img/web-hero-{tag}.webp" alt="" width="936" height="538" loading="lazy">'
        f'<span class="it-cap web-cap" data-v="{k}" style="left:0.000%;width:52.339%;top:calc(100% + 10px)">{capt}</span>'
        f'<img class="web-mimg" data-v="{k}" style="left:55.623%;width:4.720%" src="img/web-minimap-{tag}.webp" alt="" width="84" height="538" loading="lazy">'
        f'<span class="it-cap web-cap web-mcap" data-v="{k}" style="left:55.623%;width:4.720%;top:calc(100% + 10px)">{"Redesign" if k == "after" else "Previously"}</span>'
        f'<img class="web-call" data-v="{k}" style="left:63.886%;width:36.114%;top:30.761%;height:69.239%" src="img/web-combine-{tag}.webp" alt="" width="646" height="373" loading="lazy">'
        f'<span class="it-cap web-cap" data-v="{k}" style="left:63.886%;width:36.114%;bottom:calc(69.239% + 10px)">{sect}</span>'
        f'<span class="it-cap web-cap" data-v="{k}" style="left:63.886%;width:36.114%;top:calc(100% + 10px)">Combine section</span>')
    return ('<div class="webs" style="--rh:0.3009"><div class="web-head"><button type="button" class="web-prev" id="web-prev" aria-pressed="false">Previously</button></div>'
            '<div class="web" id="web" role="img" aria-label="The Penfold website home, redesigned: Combine old pensions is the 3rd section. Previously, Find and combine was the 9th.">'
            + v('after', 'bot', 'Tag: Create a new pension, or Combine existing ones.', '3rd section from top: promoted 6 spots')
            + v('before', 'top', 'Tag: Create a new pension in minutes', '9th section from top')
            + '<i class="web-red" style="left:calc(55.623% + -0.072 * 4.720%);width:5.397%;height:10.000%;--at:30.10%;--was:66.70%"></i></div></div>')

ITER = (('Bare minimum.', 'Existed from the start, and wasn’t prioritized for months.'),
        ('Required provider’s address.', 'Required provider’s address, as it was a mandatory field for us, and up ’til then, because usage was low, we did it ourselves. Now we couldn’t.'),
        ('Removed provider’s address.', 'The address added friction that immediately showed on analytics, so we created an exhaustive list of providers and their addresses: two improvements at once, a dropdown to pick from, and no address to type.'),
        ('More info pop-ups.', 'Our first pop-up, easier to dismiss than before (full page + Back button).'),
        ('Brought back Employer.', 'Added back Employer (from 01), to allow users to “name” their pensions, as more of them combined multiple pots.'),
        ('Added Combine another.', 'Added “Combine another”, no longer requiring the user to start the process from scratch.'))
def iterate():
    ph = ''.join(s(f'combine-{i + 1:02d}', f'The Combine screen, iteration {i + 1}: {t}').replace('<img ', f'<img id="st-s{i}" role="tabpanel"{"" if i == 0 else " hidden"} ', 1).replace(' loading="lazy"', '')
                 for i, (t, _) in enumerate(ITER))
    rows = ''.join(f'<button type="button" class="st-row" role="tab" aria-selected="{"true" if i == 0 else "false"}" aria-controls="st-s{i}">'
                   f'<span class="st-n">{i + 1:02d}</span><span class="st-tx"><span class="st-t">{t}</span><span class="st-b">{b}</span></span></button>'
                   for i, (t, b) in enumerate(ITER))
    return (f'<div class="pf-iter" id="pf-iter" role="group" aria-label="Six iterations of the Combine screen"><div class="st-phone">{ph}</div>'
            f'<div class="st-list" role="tablist" aria-orientation="vertical" aria-label="Iteration">{rows}</div></div>')

body += kit.section(
    block('Growth. Boom.',
          'For months we tried to educate the unpensioned market, specifically the self-employed. But it looked like they simply '
          'didn’t care. I suggested we target those who’d proven they cared, by already having a pension. The pensioned.',
          'Combine, the way by which a pension is transferred from one provider to another and combined with the existing '
          'pension, was dead last on our website. The whole structure and look were already a bit stiff, so we just redesigned '
          'the whole thing. Bumping Combine to the third section, following ease of use.',
          'Growth finally caught up with the product, as the new strategy yielded 6x the signups.'),
    kit.panel(fig1(web(), '<b>A new message.</b> Combine, from 9th section to 3rd.', cls='pf-webfig')),
    kit.panel(fig1(iterate(), '<b>A new flagship.</b> We shipped every little refinement as it was ready.')))

# ---------------------------------------------------------------- 6. Year 1, outcome
WALL_ALT = ['Set up your pension', 'Welcome, getting started', 'Dashboard, yearly goal', 'Dashboard, contributions paused', 'Pause contributions',
            'Combine, success', 'Transactions', 'Invest, fund and risk level', 'Payment', 'Nominate beneficiary', 'What is a beneficiary', 'Estimate']
wall = ('<div class="pf-wall" role="group" aria-label="Penfold, twelve screens of the app">'
        + ''.join(s(f'wall-{i + 1:02d}', 'Penfold app: ' + a) for i, a in enumerate(WALL_ALT)) + '</div>')
QS = open(f'{D}/_work/reviews.html').read().strip().split('\n')
voices = ('<div class="voices"><div class="qs-head"><div class="pf-mono">App Store, April to June 2020 · 12 reviews, all five stars</div>'
          '<div class="qs-dots" id="qs-dots" role="group" aria-label="Reviews"></div></div>'
          '<div class="qs" id="qs" role="group" aria-roledescription="carousel" aria-label="App Store reviews"><div class="quote" aria-live="off">'
          + ''.join(f'<blockquote class="qs-item" aria-label="{i + 1} of 12"{"" if i == 0 else " hidden"}>{q}</blockquote>' for i, q in enumerate(QS))
          + '</div><div class="qs-nav">'
          '<button type="button" class="qs-btn" data-d="-1" aria-label="Previous review"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 3 5 8l5 5"/></svg></button>'
          '<button type="button" class="qs-btn" data-d="1" aria-label="Next review"><svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3l5 5-5 5"/></svg></button>'
          '</div></div></div>')
body += kit.section(
    block('From 0 to 3,000 savers, and £4M under management.',
          'For months the market challenged us, and we challenged everything else, be it the speed at which partners moved, or '
          'how much our audience actually cared about our product. We held our resolve to keep failing until we didn’t, and an '
          'unwavering focus on the only non-negotiable: the excellence with which we served our users. To this day, Penfold is '
          'the best working experience I’ve had, and a true 0 → 1 that I’m tremendously proud of.'),
    kit.panel(wall),
    kit.panel(voices, cls='pf-bare'))

# ---------------------------------------------------------------- the close, type-led, as the live page closes
STORES = ('<span class="pf-stores"><a href="https://apps.apple.com/gb/app/pensions-by-penfold/id1503716125" target="_blank" rel="noopener">'
          '<img src="img/store-1.svg" alt="Download on the App Store" width="120" height="40"></a>'
          '<a href="https://play.google.com/store/apps/details?id=com.getpenfold.app" target="_blank" rel="noopener">'
          '<img src="img/store-2.png" alt="Get it on Google Play" width="134" height="40"></a></span>')
body += kit.section(
    block('Ship often.<br>Make it fast.<br><em>Target accordingly.</em>',
          'Penfold now manages over £1B, and was voted Best Pension 2026.').replace('</p></div></div>', '</p>' + STORES + '</div></div>'),
    cls='cs-last')

# ---------------------------------------------------------------- styles and scripts
CSS = """
html:root{--acc:#FF5081;--acc2:#FF7A9F;--line:var(--rule);--mut:#6b737b;--annglow:rgba(255,80,129,.10);--pn:#6076DD}
:root[data-theme="dark"]{--acc2:#FFA9C1;--mut:#8b9198;--annglow:rgba(255,80,129,.16);--pn:#FF5081}
html{overflow-x:clip}
.cs h1 em,.cs h2 em,.quote .q{font-style:normal;background:linear-gradient(115deg,var(--acc2) 10%,var(--acc) 78%);-webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:var(--acc)}
.cs-top .cs-lede{max-width:none}
@media (max-width:600px){.cs .cs-facts{grid-template-columns:1fr}.cs .cs-facts div{padding-bottom:0}}
@media (min-width:901px){.cs .cs-facts{grid-template-columns:repeat(var(--nf),auto);justify-content:space-between}}
.cs-row figcaption.cs-wide{max-width:none}
.cs-1>figure>figcaption{text-align:left}
/* the hero picture carries its own ground: it is the panel */
.pf-hero{margin-top:clamp(32px,5vw,64px)}
.pf-hero img{display:block;width:100%;height:auto;border-radius:6px}
/* sketches: on the page, no shadow; the dark strip in dark */
.pf-sk{display:block;width:100%;height:auto}.pf-dk{display:none}
:root[data-theme="dark"] .pf-lt{display:none}:root[data-theme="dark"] .pf-dk{display:block}
.cs-panel.pf-flat{padding:clamp(16px,3vw,40px)}
:root[data-theme="light"] .cs-panel.pf-flat,:root:not([data-theme]) .cs-panel.pf-flat{background:#fff}
/* columns of stacked pages, as the live strips */
.pf-cols{display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:clamp(8px,1.6vw,20px);margin-inline:auto;align-items:start}
.pf-col{display:flex;flex-direction:column;min-width:0}
.pf-pg{position:relative}.pf-pg+.pf-pg{margin-top:var(--gp)}
/* the live page's rings: the screens the copy points at */
.pf-rw{position:relative}
.pf-rw::after{content:"";position:absolute;inset:-4px;border:2px solid var(--acc);border-radius:10px;pointer-events:none}
@media (max-width:600px){.pf-cols:not(.pf-b){grid-template-columns:repeat(3,minmax(0,1fr));row-gap:14px}.pf-rw::after{inset:-3px;border-width:1.5px;border-radius:6px}}
/* one height per row (Confirmo v14's eq) */
.pf-eq{--g:clamp(10px,2.4vw,32px);display:flex;gap:var(--g);margin-inline:auto;max-width:calc(var(--hm) * var(--sum) + var(--gn) * var(--g))}
.pf-eq figure{display:flex;flex-direction:column;min-width:0}
@media (max-width:600px){.pf-eq{--g:8px}}
/* desktop with its mobile, as on the live page: one composition, each screen with its own light shadow */
.pf-duo{position:relative;aspect-ratio:431/301.6}
.pf-duo .cs-shot{position:absolute;margin:0}
.pf-duo .pf-dt{right:0;top:0;width:86.29%}.pf-duo .pf-mb{left:0;top:16.58%;width:26.96%}
.cs-row.pf-duos{gap:clamp(24px,4vw,56px)}.pf-duos figcaption,.pf-relays figcaption{max-width:none}
@media (max-width:700px){.cs-row.pf-duos,.cs-row.pf-relays{grid-template-columns:1fr}}
/* the 3 parties and the 4 habits: panels of their own (Confirmo v14's trio) */
.pf-trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.6vw,20px);margin-top:clamp(32px,5vw,64px)}
.pf-trio .cs-panel{margin:0;padding:clamp(24px,3vw,40px);display:flex;flex-direction:column;gap:12px}
.pf-trio b{font-size:clamp(21px,2vw,26px);line-height:1.2;font-weight:600;color:var(--ink);letter-spacing:-.01em}
.pf-trio span{font-size:15px;line-height:1.5;color:var(--body)}
.pf-quad{grid-template-columns:repeat(4,minmax(0,1fr))}
.pf-quad b{font-size:clamp(18px,1.6vw,21px)}
@media (max-width:1000px){.pf-quad{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:700px){.pf-trio,.pf-quad{grid-template-columns:1fr}}
/* the ID relay, as on the live page */
.cs-row.pf-relays{align-items:stretch;gap:clamp(16px,2vw,28px)}
.cs-row.pf-relays figure{justify-content:flex-start}
.pf-relay{list-style:none;margin:0;padding:clamp(20px,2.4vw,32px);display:flex;flex-direction:column;gap:20px;border:1px solid var(--line);border-radius:16px;
  width:100%;box-sizing:border-box;background:var(--bg);flex:1}
.pf-relay li{position:relative;display:grid;grid-template-columns:26px minmax(0,1fr);gap:12px;align-items:start}
.pf-relay .rl-t{padding-top:1px;font-size:15px;line-height:1.55;color:var(--body)}
.pf-relay b{color:var(--ink);font-weight:600}
.pf-relay code{font-family:'Geist Mono',ui-monospace,monospace;font-size:.78em;letter-spacing:.02em;padding:3px 7px;border-radius:4px;background:var(--acc);color:#fff;white-space:nowrap}
.pf-relay code.pn{background:var(--pn)}
.pf-relay li:not(:last-child)::before{content:"";position:absolute;left:12.5px;top:29px;bottom:-17px;width:1px;
  background:linear-gradient(color-mix(in srgb,var(--acc) 55%,transparent),color-mix(in srgb,var(--acc) 15%,transparent))}
.st-n{width:26px;height:26px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;color:var(--mut);
  font:500 10px/1 'Geist Mono',ui-monospace,monospace;letter-spacing:.04em;box-sizing:border-box}
.pf-relay .st-n{border-color:color-mix(in srgb,var(--acc) 45%,transparent);color:var(--acc);font-weight:600;background:color-mix(in srgb,var(--acc) 6%,transparent)}
.pf-relay li:last-child .st-n,.pf-relay.first-done li:first-child .st-n{background:var(--acc);border-color:var(--acc);color:#fff;box-shadow:0 0 0 4px color-mix(in srgb,var(--acc) 14%,transparent)}
.pf-relay.first-done li:first-child{padding-bottom:20px}
.pf-relay.first-done li:first-child::before{display:none}
.pf-relay.first-done li:first-child::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--line)}
.pf-relay.first-done li:not(:first-child){--sad:#98A0A8}
:root[data-theme="dark"] .pf-relay.first-done li:not(:first-child){--sad:#7C8188}
.pf-relay.first-done li:not(:first-child) .st-n{color:var(--mut);box-shadow:none;border-color:color-mix(in srgb,var(--sad) 55%,transparent);
  background:repeating-linear-gradient(-45deg,color-mix(in srgb,var(--sad) 30%,transparent) 0 2px,transparent 2px 5px)}
.pf-relay.first-done li:not(:first-child)::before{background:color-mix(in srgb,var(--sad) 45%,transparent)}
.pf-relay.first-done li:not(:first-child) code{background:#E3E6EA;color:#6B737B}
:root[data-theme="dark"] .pf-relay.first-done li:not(:first-child) code{background:#2C3138;color:#B3B7BD}
@media (max-width:600px){.pf-relay code{white-space:normal}}
/* the annotated prototype is code (the live page's craft montage): the whole montage, notes and arrows included */
.cs-panel.pf-wide{padding:clamp(12px,2.4vw,32px)}
.pf-proto{position:relative;aspect-ratio:2178/1320}
.pf-proto iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:transparent;color-scheme:light}
.pf-wide figcaption{padding-inline:clamp(4px,3vw,56px);padding-bottom:clamp(4px,2vw,24px)}
/* the website swap, as on the live page */
.webs{display:flex;flex-direction:column;gap:16px;container-type:inline-size;padding-bottom:24px}
.web-head{display:flex;justify-content:flex-end}
.web-prev{font:500 12px/1 'Geist Mono',ui-monospace,monospace;letter-spacing:.04em;text-transform:uppercase;color:var(--mut);
  background:transparent;border:1px solid var(--soft);border-radius:999px;padding:9px 14px;cursor:pointer;transition:background .2s,border-color .2s,color .2s}
.web-prev[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:#fff}
.web-prev:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.web{position:relative;height:calc(var(--rh)*100cqw)}
.web>img{position:absolute;top:0;height:100%;max-width:none;display:block;border-radius:8px;box-shadow:0 1px 2px rgba(14,27,51,.06),0 8px 24px rgba(14,27,51,.08)}
.web-hero,.web-call{object-fit:cover}
.web-mimg{border-radius:3px!important}
.web-cap{position:absolute}
.web-mcap{display:flex;justify-content:center;white-space:nowrap}
.web [data-v="before"],.web.prev [data-v="after"]{opacity:0}
.web.prev [data-v="before"]{opacity:1}
.web-red{position:absolute;top:var(--at);box-sizing:border-box;border:1.5px solid #FF0000;z-index:1;pointer-events:none}
.web.prev .web-red{top:var(--was)}
.it-cap{font:400 10px/1.4 'Geist Mono',ui-monospace,monospace;letter-spacing:.04em;text-transform:uppercase;color:var(--soft)}
@media (max-width:600px){.it-cap{font-size:7px;letter-spacing:0}.webs{gap:28px}.web-mcap{display:none}}
/* the Combine stepper, as on the live page: the screen follows the row in play */
.pf-iter{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:clamp(24px,4vw,64px);align-items:center;max-width:1000px;margin-inline:auto}
.st-phone{display:grid}.st-phone .cs-shot{grid-area:1/1}.st-phone .cs-shot[hidden]{display:none}
.st-list{display:flex;flex-direction:column;gap:4px;width:100%}
.st-row{display:grid;grid-template-columns:26px minmax(0,1fr);gap:12px;align-items:start;text-align:left;padding:10px 12px;margin:0;border:0;border-radius:10px;
  background:transparent;color:inherit;font:inherit;cursor:pointer;opacity:.55;transition:opacity .15s,background .15s}
.st-row:hover{opacity:.85}
.st-row[aria-selected="true"]{opacity:1;background:var(--annglow)}
.st-row:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.st-row[aria-selected="true"] .st-n{background:var(--acc);border-color:var(--acc);color:#fff}
.st-tx{display:flex;flex-direction:column;gap:2px;padding-top:4px}
.st-t{font-size:16px;line-height:1.35;font-weight:600;color:var(--ink)}
.st-b{font-size:15px;line-height:1.5;color:var(--body)}
@media (max-width:700px){.pf-iter{grid-template-columns:1fr}.st-phone{max-width:240px;margin-inline:auto}.st-b{font-size:14px}}
/* the wall: twelve screens, two rows of six */
.pf-wall{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(10px,1.6vw,22px);max-width:1040px;margin-inline:auto}
@media (max-width:700px){.pf-wall{grid-template-columns:repeat(3,minmax(0,1fr))}}
/* the reviews, as on the live page: on the page, no panel */
.cs-panel.pf-bare{background:transparent;padding:0}
.pf-mono{font:500 12px/1.4 'Geist Mono',ui-monospace,monospace;letter-spacing:.06em;text-transform:uppercase;color:var(--soft)}
.voices{display:flex;flex-direction:column;gap:40px;padding:44px 0;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.quote{padding:8px 0 8px 36px;border-left:2px solid var(--acc)}
.quote .q{font-size:clamp(26px,2.8vw,40px);line-height:1.12;letter-spacing:-.03em;font-weight:500;padding-right:.08em}
.quote .who{font-size:16px;line-height:1.5;font-weight:500;color:var(--body);margin-top:auto}
.qs{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:40px;align-items:end}
.qs .quote{display:grid}
.qs-item{grid-area:1/1;margin:0;display:flex;flex-direction:column;gap:20px}
.qs-item[hidden]{display:flex;visibility:hidden}
.qs-nav{display:flex;align-items:center;gap:12px;padding-bottom:8px}
.qs-btn{width:40px;height:40px;border-radius:50%;border:1px solid var(--soft);background:transparent;color:var(--ink);display:grid;place-items:center;padding:0;margin:0;cursor:pointer;transition:border-color .15s,color .15s}
.qs-btn svg{display:block;width:16px;height:16px}
.qs-btn:hover{border-color:var(--acc);color:var(--acc)}
.qs-btn:focus-visible,.qs-dot:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.qs-head{display:flex;align-items:center;justify-content:space-between;gap:24px}
.qs-dots{display:flex;gap:2px}
.qs-dot{width:16px;height:16px;padding:0;margin:0;border:0;background:transparent;cursor:pointer;display:grid;place-items:center;border-radius:50%}
.qs-dot::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--soft);opacity:.45;transition:background .2s,opacity .2s,transform .2s}
.qs-dot:hover::before{opacity:1}
.qs-dot[aria-current="true"]::before{background:var(--acc);opacity:1;transform:scale(1.34)}
@media (max-width:700px){.quote{padding:4px 0 4px 20px}.qs{grid-template-columns:minmax(0,1fr);gap:16px}.qs-nav{justify-content:flex-end}.qs-head{flex-direction:column;align-items:flex-start;gap:12px}}
/* the close: the live page's 3 lines, then where Penfold is now, and the stores */
.cs-last .cs-text h2{max-width:none}
.pf-stores{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:24px}
.pf-stores a{display:block;line-height:0}.pf-stores img{display:block;height:40px;width:auto}
"""
HEAD = """<script>/* the lifted pieces key their dark rules to data-theme on the root, as on the live page: follow the system */
(function(){var m=matchMedia('(prefers-color-scheme: dark)');function s(){document.documentElement.setAttribute('data-theme',m.matches?'dark':'light')}s();if(m.addEventListener)m.addEventListener('change',s)})();</script>
"""
JS = """<script>
/* "Previously": hovering (or focusing, or tapping) shows the earlier site; leaving restores the redesign */
(function(){var w=document.getElementById("web"),b=document.getElementById("web-prev");function set(on){w.classList.toggle("prev",on);b.setAttribute("aria-pressed",on)}b.addEventListener("mouseenter",function(){set(true)});b.addEventListener("mouseleave",function(){set(false)});b.addEventListener("focus",function(){set(true)});b.addEventListener("blur",function(){set(false)});b.addEventListener("pointerup",function(e){if(e.pointerType!=="mouse")set(!w.classList.contains("prev"))})})();
/* the Combine stepper */
(function(){var r=document.getElementById('pf-iter');var t=r.querySelectorAll('[role=tab]'),s=r.querySelectorAll('.st-phone img');function go(i){t.forEach(function(b,j){b.setAttribute('aria-selected',j===i);b.tabIndex=j===i?0:-1});s.forEach(function(e,j){e.hidden=j!==i})}t.forEach(function(b,i){b.addEventListener('mouseenter',function(){go(i)});b.addEventListener('click',function(){go(i)});b.addEventListener('keydown',function(e){var d=e.key==='ArrowDown'?1:e.key==='ArrowUp'?-1:0;if(d){e.preventDefault();var n=(i+d+t.length)%t.length;go(n);t[n].focus()}})});go(0)})();
/* the reviews cycle every 6s while on screen; hovering or focusing them holds the one showing */
(function(){var r=document.getElementById('qs'),q=r.querySelectorAll('.qs-item'),live=r.querySelector('.quote'),dots=document.getElementById('qs-dots'),i=0,held=false,seen=false,timer;
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function go(n){i=(n+q.length)%q.length;q.forEach(function(e,j){e.hidden=j!==i});dots.querySelectorAll('.qs-dot').forEach(function(d,j){d.setAttribute('aria-current',j===i)})}
function tick(){clearTimeout(timer);if(still||held||!seen||document.hidden)return;timer=setTimeout(function(){go(i+1);tick()},6000)}
function step(d){live.setAttribute('aria-live','polite');go(i+d);tick()}
q.forEach(function(e,j){var d=document.createElement('button');d.type='button';d.className='qs-dot';d.setAttribute('aria-label','Review '+(j+1)+' of '+q.length);d.addEventListener('click',function(){step(j-i)});dots.appendChild(d)});
r.querySelectorAll('.qs-btn').forEach(function(b){b.addEventListener('click',function(){step(+b.dataset.d)})});
r.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();step(d)}});
[r,dots].forEach(function(el){el.addEventListener('mouseenter',function(){held=true;tick()});el.addEventListener('mouseleave',function(){held=false;tick()})});
r.addEventListener('focusin',function(){held=true;tick()});r.addEventListener('focusout',function(){held=false;live.setAttribute('aria-live','off');tick()});
document.addEventListener('visibilitychange',tick);
new IntersectionObserver(function(es){seen=es[0].isIntersecting;tick()},{threshold:.5}).observe(r);go(0)})();
</script>"""
K.write_case('penfold-live', 'Penfold · Cesar Garcia', body, tint='#FF5081',
             desc='Pensions took days. Ours took minutes.', css_extra=CSS, head_extra=HEAD, tail_extra=JS)
for h, n in WORDS: print(f'{n:4d}  {h}')
