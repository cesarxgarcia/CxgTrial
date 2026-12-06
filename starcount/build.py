#!/usr/bin/env python3
"""Starcount case, cxg v3 (MakeCS: _work/megaview.md → _work/spine.md; v2 kept in _work/v2build). python3 starcount/build.py -> starcount/index.html

v2 is built from every source (TheRecord, the CV, live cxd, every FolioCatalog version, cxg v1); see _work/intake.md
and _work/screens.md for what each source gave and why each screen is on the page.

Screens (img/):
  product.webp   the full Audiences screen at 27" (live cxd HTML over the 2018-09-28 screenshot), 1920x1080 at 2x   [v1]
  infer-*, venn-*  the two live cxd diagrams, light and dark captures                                              [v1]
  v0.webp        Audiences v0, the proof of concept (FolioCatalog 2024-07-09 Figma render, cropped to the screen)
  v2.webp        Audiences v2, the wishlist built in (2024-07-09 render, cropped to the screen, callouts left out)
  toggles.webp   the switch study, 4 states with add/discard (2024-07-09 render, guide bands flattened to white)
  tiny.webp      Audiences at 1280 wide (2024-07-09 render, cropped to the screen, callouts left out)
  acc-*/reb-*    the 4 paired heatmap screens of live cxd, sc-p01a..p04a (accurate) and sc-p01b..p04b (rebalanced)  [v1]
  extruded.webp  the 3D screen (live cxd HTML over the 2019-04-04 screenshot), 1824x1026 at 2x                     [v1]
"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
from PIL import Image
kit = K.kit
K.VERSION = 'v3'
H1 = 'The accurate map was useless.<br>I made it lie, correctly.<br>It passed its £1M target in 91 days.'

def moment(idea, rows, note='', head=('Before', 'After')):
    """a decision with no screen (from penfold/build.py): the idea in one line, then the rows, read row by row"""
    tr = ''.join(f'<div class="mo-r" role="row"><span class="mo-k" role="rowheader">{k}</span>'
                 f'<span class="mo-b" role="cell">{b}</span><span class="mo-a" role="cell">{a}</span></div>' for k, b, a in rows)
    return (f'<div class="cs-panel mo"><p class="mo-idea">{idea}</p>'
            f'<div class="mo-t" role="table" aria-label="{kit.esc(head[0])} and {kit.esc(head[1])}">'
            f'<div class="mo-r mo-h" role="row"><span role="columnheader"></span><span role="columnheader">{head[0]}</span>'
            f'<span role="columnheader">{head[1]}</span></div>{tr}</div>'
            + (f'<p class="mo-note">{note}</p>' if note else '') + '</div>')
OUT = '/Users/cgair/Claude/CxgCases/starcount'

def wh(n): return Image.open(f'{OUT}/img/{n}.webp').size
def s(n, alt, maxw=None, sq=False):
    w, h = wh(n); t = kit.shot(f'img/{n}.webp', alt, maxw=maxw, w=w, h=h)
    return t.replace('class="cs-shot"', 'class="cs-shot sq"') if sq else t   # sq: the corners are in the picture
def themed(n, alt, maxw=None):
    """a diagram with a light and a dark capture"""
    w, h = wh(n + '-light'); mw = f' style="max-width:{maxw}px"' if maxw else ''
    return (f'<picture><source srcset="img/{n}-dark.webp" media="(prefers-color-scheme: dark)">'
            f'<img class="sc-dia" src="img/{n}-light.webp" alt="{kit.esc(alt)}" loading="lazy" width="{w}" height="{h}"{mw}></picture>')

# ---- top (title, desc and the 5 tags: his calls of 2026-12-02)
top = K.top(
    H1,
    'Starcount, a London data company, sold its data only as consultancy reports. I joined as its first product '
    'designer, reporting into engineering, and designed Audiences: a live map of UK demand that clients drove themselves. '
    'In testing, the accurate map gave London 90% of the view, so I rebalanced it with the Data team. Audiences passed its £1M '
    'first-year target in 91 days, and design grew into a 5-person department I hired and led.',
    [('Role', 'Head of Product Design'), ('Time well spent', '3.4 years'),
     ('Product', 'Audience data platform'), ('Market', 'B2B, data intelligence'), ('Platform', 'Web')])

hero = kit.panel(s('product', 'Starcount Audiences full screen: a map of the South East coloured by audience score, with '
                   'London and Manchester compared, a motivations filter, a customer file uploading, a postcode search '
                   'and the Audience Insight pane'), 'cs-hero sc-hero')

# ---- 1. one product, not three
data = kit.section(
    kit.block('The plan was a product per dataset. I argued for one.',
              'Starcount inferred what people care about from who they follow, and sold it only as reports, written by its '
              'own analysts on one tool, The Observatory. I redesigned it first. Then 2 data deals landed: Twitter’s first '
              'ever, with 20M UK tweets a day, and Royal Mail, with what was delivered to every postcode.',
              'The company planned a product for each dataset. I argued that crossing them was the product: what people '
              'care about, against what lands in their letterbox, is where your next customers live. Nobody was selling '
              'that map, because nobody had drawn it.'),
    moment('Clients don’t buy datasets. They buy where their next customers live.', [
        ('Products', '3, one per dataset', '1: Audiences, a live map of UK demand'),
        ('Twitter', 'An influencer product', 'Interests, refreshed every day'),
        ('Royal Mail', 'A postcode companion', 'Demand on 1.7M postcodes and 27M households'),
        ('Who drives it', 'Starcount’s analysts, in reports', 'The client'),
    ], head=('The plan', 'What I argued for')))

# ---- 2. v0, then discovery
disc = kit.section(
    kit.block('Everyone liked the rough v0 but me.',
              'I patched it together fast from our other products: one passion as a heatmap, a persona card, a CSV '
              'export. It proved the concept, and the company set its £1M first-year target on the strength of it.',
              'I wanted to see what we could do if we really tried, so I ran 3 rounds: data and engineering on how far '
              'the data could go, sales on what clients always asked for and never got, and our closest clients on '
              'their wishlist, constraints aside. The high hitters: upload their own customers and store catchments, drop '
              'a pin for a geofence, and see it all as density.'),
    kit.panel(kit.fig([
        (s('v0', 'Audiences v0: a purple heatmap of the Midlands for one passion, a passions picker, a postcode with a '
              'radius, top passions, a persona card and an export button', sq=True),
         '<b>v0.</b> One passion as a heatmap, a persona card, an export.'),
        (s('v2', 'Audiences v2: CRM on and catchment off, a postcode pinned with a 24 km radius over Oxfordshire, its '
              'top passions, and the audience summary', sq=True),
         '<b>v2.</b> The wishlist built in: client files on and off, a pin with a radius, a summary.'),
    ], 'cs-2 cs-end sc-disc')))

# ---- 3. features: one switch for every upload
feat = kit.section(
    kit.block('Testers loved switching their own files on and off. I made that switch the one control.',
              'Clients overlaid their own customer and catchment files on the map, and dropped pins for bespoke geofences. '
              'Watching the map shift as a file went on and off showed people flow at a glance, and testers loved it. So '
              'one switch ran every upload, with 6 states: file upload, processing, cancel, ON, OFF, delete.',
              'Filters fine-tuned an audience, and the summary pane updated live. All of it had to fit the small laptops '
              'sales reps carried, and a 27-inch screen at a desk.'),
    kit.panel(kit.fig([
        (s('toggles', 'Four states of the catchment switch: empty with an add button, uploading, on, and off, the last '
                      'three with a discard button', maxw=300),
         '<b>One switch.</b> Empty, uploading, on, off: 4 of its 6 states, each with its add or discard.'),
        (s('tiny', 'Audiences at 1280 wide: the layer bar with customers, catchment, geofence and filter, London’s '
                   'passions, a customer file uploading, and the Audience Insight pane', sq=True),
         '<b>1280 wide.</b> On a rep’s laptop, the filter folds into the layer bar, and stats and export move to the '
         'bottom bar.'),
    ], 'cs-end sc-feat')))

# ---- 4. the lie
STEPS = [('100', '100%'), ('75', 'Top 75%'), ('50', 'Top 50%'), ('10', 'Top 10%')]
def strip(kind, name):
    cells = ''.join(f'<div>{s(f"{kind}-{k}", f"{name} map of England, heat filter at {t.lower()}")}<span>{t}</span></div>' for k, t in STEPS)
    return f'<div class="sc-strip">{cells}</div>'
lie = kit.section(
    kit.block('In testing, London took 90% of the map. I rebalanced it to show demand, not population.',
              'In round after round of testing in our office, Audiences wowed on sight, then let people down in use. '
              'Nudging the filter by 8% blanked 90% of the country: London always won. Clients already knew London '
              'was dense. They came to find demand everywhere else.',
              'With the Data team I rebalanced the projection: technically wrong, like a subway map, and chosen for the '
              'decision it serves. At 100% both maps show exactly the same data; as the filter tightens, the rebalanced '
              'one thins out the way users expect. It was questioned internally as a risk, and became one of the '
              'product’s best-received features. The trade-off was mine: showing the raw density would have been exact, and '
              'given users nothing.'),
    kit.panel('<div class="sc-lie">'
              f'<figure>{strip("acc", "Accurate")}<figcaption><b>Accurate.</b> One step in, London and one speck are left. '
              'At the top 10%, nothing.</figcaption></figure>'
              f'<figure>{strip("reb", "Rebalanced")}<figcaption><b>Rebalanced.</b> The same 4 steps. Demand thins out across '
              'the country, and at the top 10% London and one spot in the north remain.</figcaption></figure>'
              '</div>'))

# ---- 5. the prototype sold it
proto = kit.section(
    kit.block('The prototype was the sales deck, so polish shipped with every pass.',
              'Most of our clients still ran software from the 90s, and prospects wanted the rough prototype on sight. So '
              'every pass ran function and polish in equal parts, and the prototype grew the prospect list before there '
              'was anything to buy.',
              'Where demand was densest, color maxed out and the heatmap lost its punch. 3D extrusion tied height to '
              'value, which freed color for secondary cues.'),
    kit.panel(kit.fig([
        (s('extruded', 'Audiences in 3D: London’s areas extruded by audience score, with the Audience Insight pane'),
         '<b>Extruded.</b> Audience score as height, around London. Color is left for other cues.')], 'cs-1')))

# ---- close
last = kit.section(
    kit.block('Accurate is a property of the data. Helpful is a design decision.',
              'One map instead of a product per dataset. One switch for every upload. A map that let the rest of the '
              'country show. Each time the data stayed the same, and what clients could do with it changed.'),
    cls='cs-last')

HEAD = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif&family=IBM+Plex+Mono:wght@500&display=swap" rel="stylesheet">')
CSS = """
.sc-hero{padding-bottom:clamp(24px,4vw,56px)}
.cs-shot{border-radius:6px}
.cs-shot.sq{border-radius:0}
.sc-dia{display:block;width:100%;height:auto;margin-inline:auto}
.nw{white-space:nowrap}
/* the moment: a decision with no screen. The idea in the page's only serif, then the rows */
.cs-panel.mo{padding:clamp(36px,6.5vw,96px) clamp(20px,6vw,88px)}
.mo-idea{font:400 clamp(34px,4.9vw,66px)/1.04 "Instrument Serif",Georgia,serif;letter-spacing:-.01em;color:var(--ink);max-width:19ch;text-wrap:balance;margin:0}
.mo-t{margin-top:clamp(36px,5.5vw,72px)}
.mo-r{display:grid;grid-template-columns:minmax(96px,.55fr) 1fr 1fr;gap:6px clamp(16px,3vw,40px);padding:16px 0;border-top:1px solid var(--rule);font-size:16px;line-height:1.45}
.mo-r.mo-h{border-top:0;padding:0 0 10px;font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-k{font:500 12px/1.9 "IBM Plex Mono",ui-monospace,monospace;color:var(--soft)}
.mo-b{color:var(--soft)}
.mo-a{color:var(--ink);font-weight:600}
@media (max-width:600px){.mo-r{grid-template-columns:1fr 1fr}.mo-r .mo-k{grid-column:1/-1}.mo-r.mo-h span:first-child{display:none}}
/* the data panel: the wide inference diagram beside the Venn */
.sc-data{grid-template-columns:minmax(0,2.2fr) minmax(0,1fr);align-items:end;gap:clamp(32px,5vw,72px)}
.cs-row figcaption{max-width:44ch}
.sc-disc figcaption{min-height:2.9em}
/* features: the switch study beside the 1280 screen, bottom-aligned */
.sc-feat{grid-template-columns:minmax(0,.36fr) minmax(0,1fr);align-items:end}
/* the lie: two rows of the same 4 filter steps */
.sc-lie figure+figure{margin-top:clamp(40px,6vw,72px)}
.sc-strip{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(10px,1.4vw,20px)}
.sc-strip span{display:block;margin-top:10px;text-align:center;font-size:13px;color:var(--soft);font-variant-numeric:tabular-nums}
.sc-lie figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:60ch}
.sc-lie figcaption b{font-weight:600;color:var(--ink)}
@media (max-width:860px){.sc-data{grid-template-columns:1fr}.sc-data .sc-dia{max-width:560px}}
@media (max-width:600px){
  .sc-strip{grid-template-columns:repeat(2,minmax(0,1fr))}
  .cs-2,.sc-feat{grid-template-columns:1fr}
  .sc-feat .cs-shot[src*="toggles"]{max-width:200px!important}
  .cs-top .cs-facts{grid-template-columns:1fr}
}
"""
body = top + hero + '\n' + data + disc + feat + lie + proto + last
K.write_case('starcount', 'Starcount · Cesar Garcia', body, desc=H1.replace('<br>', ' '), tint='#66fff7', css_extra=CSS, head_extra=HEAD)
