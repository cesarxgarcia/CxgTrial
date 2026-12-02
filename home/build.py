#!/usr/bin/env python3
"""cxg trial home, in the Clarus home design (clarusac.com): the cxg bio, then one card per case.
Phone cases (Confirmo, Penfold, Mara): 2 phones stacked, fanned on hover, as on Clarus.
Desktop cases (Cable, Starcount): one wide card with the desktop screen.
Card art is the live cxg home's own (Portfolio/home/img, Cable's paper-trail screen). Each card carries its case tint.
Run: python3 home/build.py  (writes ~/Claude/CxgCases/index.html and assets/)"""
import os, re, shutil, hashlib
from PIL import Image
R = '/Users/cgair/Claude/CxgCases'; P = '/Users/cgair/Claude/Portfolio'
os.makedirs(R + '/assets/cards', exist_ok=True)

def tint(slug, default):
    """the tint the case build uses (TINT = '#...' or tint='#...'), so the card matches its page"""
    try:
        m = re.search(r"""(?:TINT\s*=\s*|tint\s*=\s*)['"](#[0-9a-fA-F]{6})['"]""", open(f'{R}/{slug}/build.py').read())
        if m: return m.group(1)
    except FileNotFoundError: pass
    return default
def mix(c, pct, base):
    a = [int(c[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(base[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x * pct / 100 + y * (100 - pct) / 100):02x}' for x, y in zip(a, b))
def panel(slug, default):   # the case page's panel colour in light and dark (kit.tint_css: 7% on #efeeeb, 8% on #1d1c1b)
    c = tint(slug, default); return mix(c, 7, '#efeeeb'), mix(c, 8, '#1d1c1b')

def copy(src, dst, maxw=None):
    im = Image.open(src)
    if maxw and im.size[0] > maxw: im = im.resize((maxw, round(im.size[1] * maxw / im.size[0])), Image.LANCZOS)
    im.save(R + '/assets/cards/' + dst, quality=90); return im.size

# (slug, name, industry, hook, kind, art) – hooks and industries are the live cxg home's and pages' own words
CASES = [
    ('confirmo', 'Confirmo', 'Crypto payments', '4x payment success. $135M recovered.', 'phone', ('confirmo-2', 'confirmo-1'), '#6030d8'),
    ('penfold', 'Penfold', 'Pensions', 'Pensions took days. I made ours instant. Then I found who wanted one.', 'phone', ('penfold-1', 'penfold-2'), '#e8457a'),
    ('mara', 'Mara', 'Digital wallet', "Mara's signup let 12% of people in. I moved the checks to the moments they were needed. 88% got in.", 'phone', ('mara-1', 'mara-2'), '#f07b1d'),
    ('cable', 'Cable', 'Financial crime', 'It worked. Nobody used it.', 'desk', P + '/cable/img/paper-trail-3-d.webp', '#2f6fd6'),
    ('starcount', 'Starcount', 'Data intelligence', 'The accurate map was useless. I made it lie, correctly. It passed its £1M target in 91 days.', 'desk', P + '/home/img/starcount.webp', '#14907e'),
]
cards = []
for slug, name, ind, hook, kind, art, dflt in CASES:
    pl, pd = panel(slug, dflt)
    if kind == 'phone':
        f, b = art
        copy(f'{P}/home/img/{f}.webp', f'{slug}-front.webp'); copy(f'{P}/home/img/{b}.webp', f'{slug}-back.webp')
        vis = (f'<div class="pair"><img class="b" src="assets/cards/{slug}-back.webp" alt="" loading="lazy">'
               f'<img class="f" src="assets/cards/{slug}-front.webp" alt="{name} screens" loading="lazy"></div>')
    else:
        w, h = copy(art, f'{slug}-desk.webp', maxw=1600)
        vis = f'<img class="desk" src="assets/cards/{slug}-desk.webp" alt="{name} screen" width="{w}" height="{h}" loading="lazy">'
    cards.append(f'<a class="card {kind}" href="{slug}/" style="--pl:{pl};--pd:{pd}"><div class="shot">{vis}</div>'
                 f'<h3>{".<br>".join(hook.split(". "))}</h3><p>{name} · {ind}</p></a>')
shutil.copy(P + '/home/img/cesar.webp', R + '/assets/cesar.webp')

CSS = """
:root{--ink:#141413;--body:#4f4d49;--soft:#8c8a85;--rule:#dfddd8;--bg:#fff;--panel:#efeeeb}
@media (prefers-color-scheme:dark){:root{--ink:#f3f2ee;--body:#b9b6b0;--soft:#85827c;--rule:#2c2b29;--bg:#121211;--panel:#1d1c1b;color-scheme:dark}}
*{box-sizing:border-box}html{background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--body);font:400 17px/1.55 Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;min-height:100vh;min-height:100dvh;display:flex;flex-direction:column}
a{color:inherit}img{display:block;max-width:100%;height:auto}h1,h2,h3,p{margin:0}
.wrap{width:100%;max-width:1328px;margin:0 auto;padding:0 max(clamp(20px,5vw,64px),env(safe-area-inset-left,0px))}
header.top{display:flex;justify-content:space-between;align-items:center;gap:24px;padding:28px 0}
header.top .mark{font:700 15px/1 "Inter Tight",Inter,sans-serif;letter-spacing:.06em;color:var(--ink);text-decoration:none}
header.top nav{display:flex;gap:22px;flex-wrap:wrap;justify-content:flex-end}
header.top nav a{font:700 11px/1 Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);text-decoration:none;transition:color .15s}
header.top nav a:hover{color:var(--ink)}
main{flex:1 0 auto}
.lead{padding:clamp(48px,8vw,104px) 0 clamp(48px,6vw,80px);border-bottom:1px solid var(--rule)}
.lead .me{width:64px;height:64px;border-radius:50%}
.lead h1{margin-top:24px;font:600 clamp(40px,6.4vw,88px)/1.03 "Inter Tight",Inter,sans-serif;letter-spacing:-.022em;color:var(--ink)}
/* the bio ends where the middle card ends: 2 of 3 cards plus one gap (the grid's column gap) */
.lead p{margin-top:clamp(20px,2.5vw,32px);max-width:calc((200% - clamp(16px,2vw,24px)) / 3);font-size:clamp(19px,1.8vw,24px);line-height:1.42;color:var(--ink)}
.work{padding-top:clamp(40px,5vw,64px);display:grid;grid-template-columns:repeat(6,1fr);gap:clamp(40px,5vw,64px) clamp(16px,2vw,24px)}
.card{text-decoration:none;display:block;grid-column:span 2}
.card.desk{grid-column:span 3}
.card .shot{background:color-mix(in srgb,var(--pl,var(--panel)) 40%,transparent);border-radius:6px;overflow:hidden;display:flex;align-items:center;justify-content:center}
@media (prefers-color-scheme:dark){.card .shot{background:color-mix(in srgb,var(--pd,var(--panel)) 40%,transparent)}}
.card.phone .shot{aspect-ratio:3/4}
.card.desk .shot{aspect-ratio:16/10}
/* 2 phones stacked flat, the back one up and to the right; on hover they fan open about one point on the card's centre line */
.card .pair{position:relative;width:42%;aspect-ratio:407/880}
.card .pair img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain;transform-origin:50% 130%;transition:transform .6s cubic-bezier(.25,.6,.25,1);filter:drop-shadow(0 6px 14px rgba(0,0,0,.16))}
.card .pair .b{transform:translate(13%,-3.75%)}
.card .pair .f{transform:translate(-13%,3.75%)}
.card:hover .pair .b,.card:focus-visible .pair .b{transform:rotate(2.5deg) translate(13%,-3.75%)}
.card:hover .pair .f,.card:focus-visible .pair .f{transform:rotate(-2deg) translate(-13%,3.75%)}
/* a desktop screen: lifts a little on hover */
.card .desk{width:80%;border-radius:6px;filter:drop-shadow(0 8px 18px rgba(0,0,0,.16));transition:transform .6s cubic-bezier(.25,.6,.25,1)}
.card:hover .desk,.card:focus-visible .desk{transform:translateY(-2%) scale(1.02)}
@media (prefers-reduced-motion:reduce){.card .pair img,.card .desk{transition:none}}
.card h3{margin-top:18px;color:var(--ink);font:600 clamp(19px,1.6vw,22px)/1.25 "Inter Tight",Inter,sans-serif;letter-spacing:-.01em}
.card p{margin-top:6px;font-size:15px;color:var(--body)}
/* one centred line, as on clarusac.com: no email */
footer{border-top:1px solid var(--rule);margin-top:120px;padding:28px 0 48px;text-align:center;font-size:13px;color:var(--soft)}
@media (max-width:860px){.lead p{max-width:none}.work{grid-template-columns:repeat(2,1fr)}.card,.card.desk{grid-column:span 1}.card.desk{grid-column:1/-1}}
@media (max-width:560px){.work{grid-template-columns:1fr}.card,.card.desk{grid-column:1/-1}header.top nav{gap:14px}header.top nav a{font-size:10px}}
"""
LINKS = [('CV', 'https://www.cesarxgarcia.com/cv'), ('LinkedIn', 'https://www.linkedin.com/in/cesarxgarcia'),
         ('GitHub', 'https://github.com/cesarxgarcia'), ('Contact', 'mailto:cesar@cesarxgarcia.com')]
BIO = ('Founding designer, twice. I started as a developer, then moved through graphic design and advertising. '
       'Almost a decade in product, shipped to millions across markets. I work closely with engineering, solving hard '
       'problems in simple ways humans understand.')
open(R + '/assets/home.css', 'w').write(CSS)
html = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<title>Cesar Garcia</title><meta name="robots" content="noindex"><meta name="description" content="Cesar Garcia, product designer. Case studies: Confirmo, Penfold, Mara, Cable, Starcount.">\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Inter+Tight:wght@600;700&display=swap">\n'
        f'<link rel="stylesheet" href="assets/home.css?v={hashlib.sha1(CSS.encode()).hexdigest()[:8]}">\n</head><body>\n'
        '<div class="wrap"><header class="top"><a class="mark" href="./">CXG</a><nav>'
        + ''.join(f'<a href="{h}">{t}</a>' for t, h in LINKS) + '</nav></header></div>\n'
        '<main class="wrap">\n<section class="lead"><img class="me" src="assets/cesar.webp" alt="Cesar Garcia" width="64" height="64">'
        f'<h1>Cesar Garcia</h1><p>{BIO}</p></section>\n'
        '<section class="work">\n' + '\n'.join(cards) + '\n</section>\n</main>\n'
        '<div class="wrap"><footer><span>&copy; 2026 Cesar Garcia</span></footer></div>\n'
        '</body></html>\n')
open(R + '/index.html', 'w').write(html)
print('wrote', R + '/index.html', len(html), 'bytes')
