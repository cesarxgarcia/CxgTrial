#!/usr/bin/env python3
"""Starcount case, cxg v2 in the Clarus case design. python3 starcount/build.py -> starcount/index.html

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
    'I sold a lie.',
    'Starcount, a London data intelligence company, sold its data only as consultancy reports. I designed Audiences, '
    'the product that put it in clients’ hands: a live map of UK demand. An accurate map showed little beyond London, '
    'so I made it lie, and Audiences hit its £1M first-year target in 91 days.',
    [('Role', 'Head of Product Design'), ('Years', '2016–19'),
     ('Product', 'Audience data platform'), ('Market', 'B2B, data intelligence'), ('Platform', 'Web')])

hero = kit.panel(s('product', 'Starcount Audiences full screen: a map of the South East coloured by audience score, with '
                   'London and Manchester compared, a motivations filter, a customer file uploading, a postcode search '
                   'and the Audience Insight pane'), 'cs-hero sc-hero')

# ---- 1. one product, not three
data = kit.section(
    kit.block('The plan was a product per dataset. I argued for one.',
              'Starcount’s inference layer tied what people follow to what they care about: relations advertisers pay '
              'for. All of it flowed through one tool, The Observatory, used only by Starcount’s own consultancy to '
              'write reports for big brands. The company wanted a product clients could drive themselves.',
              'I redesigned The Observatory first. Then 2 data deals landed: Twitter’s first ever, with 20M UK tweets a '
              'day, and Royal Mail, with what was delivered where. That one product: a map of UK demand built on all '
              'three, across 1.7M postcodes and 27M households.'),
    kit.panel(kit.fig([
        (themed('infer', 'If A follows B, and B follows C, A might have an interest in C too'),
         '<b>Core data.</b> Interests inferred from who follows whom.'),
        (themed('venn', 'Three overlapping circles: Starcount, Twitter and Royal Mail', maxw=300),
         '<b>Three datasets.</b> Starcount’s interests, Twitter’s daily refresh, Royal Mail’s postcodes.'),
    ], 'sc-data')))

# ---- 2. v0, then discovery
disc = kit.section(
    kit.block('Everyone liked the rough v0 but me.',
              'I patched it together fast from our other products: one passion as a heatmap, a persona card, a CSV '
              'export. It proved the concept, and the company set a £1M first-year target on the strength of it.',
              'I wanted to see what we could do if we really tried, so I ran 3 rounds: data and engineering on how far '
              'the data could go, sales on what clients always asked for and never got, and our closest clients on '
              'their wishlist, constraints aside. The high hitters: upload their own customers and catchments, drop a '
              'pin for a geofence, see it all as density, and find lookalike markets.'),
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
    kit.block('Every feature ran through the map, in both directions.',
              'Clients overlaid their own customer and catchment files, and dropped pins to define bespoke geofences. '
              'Testers loved watching the map shift as they switched a file on and off, so I made that switch the one '
              'control for every upload, with 6 states: file upload, processing, cancel, ON, OFF, delete.',
              'Filters fine-tuned an audience, and the summary pane updated live. Lookalikes ran the logic in reverse: '
              'given a market that works, it suggested areas with matching interests and behaviors. All of it had to '
              'fit the small laptops sales reps carried, and a 27-inch screen.'),
    kit.panel(kit.fig([
        (s('toggles', 'Four states of the catchment switch: empty with an add button, uploading, on, and off, the last '
                      'three with a discard button', maxw=300),
         '<b>One switch.</b> 4 of its states: empty, uploading, on, off, each with its add or discard.'),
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
    kit.block('The map was accurate but useless, so I made it lie, correctly.',
              'In round after round of testing in our office, Audiences wowed on sight, then let people down in use. '
              'Nudging the filter by 8% blanked 90% of the country: London always won. Clients already knew London '
              'was dense. They came to find demand everywhere else.',
              'With the Data team I rebalanced the projection: technically wrong, like a subway map, and chosen for the '
              'decision it serves. At 100% both maps show exactly the same data; as the filter tightens, the rebalanced '
              'one thins out the way users expect. It was questioned internally as a risk, and became one of the '
              'product’s best-received features.'),
    kit.panel('<div class="sc-lie">'
              f'<figure>{strip("acc", "Accurate")}<figcaption><b>Accurate.</b> One step in, London and one speck are left. '
              'At the top 10%, nothing.</figcaption></figure>'
              f'<figure>{strip("reb", "Rebalanced")}<figcaption><b>Rebalanced.</b> The same 4 steps. Demand thins out across '
              'the country, and at the top 10% London and one spot in the north remain.</figcaption></figure>'
              '</div>'))

# ---- 5. the prototype sold it
proto = kit.section(
    kit.block('The prototype was the sales deck.',
              'Most of our clients still ran software from the 90s. When sales walked in with a rough proof of concept, '
              'prospects wanted it on sight, price unset, features half-built. So every pass ran function and polish in '
              'equal parts, and the polish alone had 3 months of exploration behind it.',
              'Where demand was densest, color maxed out and the heatmap lost its punch. 3D extrusion tied height to '
              'value, which freed color for secondary cues. Animation showed interest moving as waves: in and out of '
              'London, or spreading across neighboring areas.'),
    kit.panel(kit.fig([
        (s('extruded', 'Audiences in 3D: London’s areas extruded by audience score, with the Audience Insight pane'),
         '<b>Extruded.</b> Audience score as height, around London. Color is left for other cues.')], 'cs-1')))

# ---- close
last = kit.section(
    kit.block('Audiences passed the £1M target set on its rough v0 in 91 days.',
              'With the lie, the 3D and the waves in place, it flew off the virtual shelves. Accurate is a property '
              'of the data; helpful is a design decision.',
              'I joined as Starcount’s first product designer, reporting into engineering. Design grew into a '
              '<span class="nw">5-person</span> department driving product, and I hired and led the team.'),
    cls='cs-last')

CSS = """
.sc-hero{padding-bottom:clamp(24px,4vw,56px)}
.cs-shot{border-radius:6px}
.cs-shot.sq{border-radius:0}
.sc-dia{display:block;width:100%;height:auto;margin-inline:auto}
.nw{white-space:nowrap}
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
K.write_case('starcount', 'Starcount · Cesar Garcia', body, desc='I sold a lie.', tint='#66fff7', css_extra=CSS)
