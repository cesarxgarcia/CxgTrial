#!/usr/bin/env python3
"""Starcount case, cxg trial in the Clarus case design. python3 starcount/build.py -> starcount/index.html

Screens (img/), all captured from the live page ~/Claude/Portfolio/starcount/ with headless Chrome:
  product.webp   the full Audiences screen (live HTML over the 2018-09-28 screenshot), native 1920x1080 at 2x
  extruded.webp  the 3D screen (live HTML over the 2019-04-04 screenshot), native 1824x1026 at 2x
  acc-*/reb-*    the 4 paired heatmap screens, sc-p01a..p04a (UNbalanced) and sc-p01b..p04b (REbalanced),
                 the same filter step in each pair: 100%, top 75%, top 50%, top 10%
  f-*            details cropped from product.webp: the layer toggles, the upload, the motivations filter, the insight pane
  infer-*, venn-*  the two diagrams, light and dark captures
"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K
from PIL import Image
kit = K.kit
OUT = '/Users/cgair/Claude/CxgCases/starcount'

def wh(n): return Image.open(f'{OUT}/img/{n}.webp').size
def s(n, alt, maxw=None):
    w, h = wh(n); return kit.shot(f'img/{n}.webp', alt, maxw=maxw, w=w, h=h)
def themed(n, alt, maxw=None):
    """a diagram with a light and a dark capture"""
    w, h = wh(n + '-light'); mw = f' style="max-width:{maxw}px"' if maxw else ''
    return (f'<picture><source srcset="img/{n}-dark.webp" media="(prefers-color-scheme: dark)">'
            f'<img class="sc-dia" src="img/{n}-light.webp" alt="{kit.esc(alt)}" loading="lazy" width="{w}" height="{h}"{mw}></picture>')

# ---- top
top = K.top(
    'Starcount’s Audiences lied on purpose, and hit its £1M <span class="nw">first-year</span> target in 91 days.',
    'Starcount built a clever dataset of its own, and had rights to data nobody had monetized before. I designed '
    'Audiences, the product that put it in clients’ hands: a live map of UK demand. The accurate map was useless, '
    'so I made it lie.',
    [('Role', 'Head of Product Design'), ('Years', '2016–19'),
     ('Product', 'Audience data platform'), ('Market', 'B2B, data intelligence'), ('Platform', 'Web')])

hero = kit.panel(s('product', 'Starcount Audiences: a map of the South East coloured by audience score, with London and '
                   'Manchester compared, a motivations filter, a customer file uploading, a postcode search and the '
                   'Audience Insight pane'), 'cs-hero sc-hero')

# ---- 1. the data, and what it became
data = kit.section(
    kit.block('Starcount’s data reached clients only as consultancy reports.',
              'Its inference layer tied what people follow to what they care about: relations advertisers pay for. '
              'All of it flowed through one tool, The Observatory, used only by Starcount’s own consultancy to write '
              'reports for big brands. The company wanted a product clients could drive themselves.',
              'The overhauled Observatory caught on and led to 2 data deals: Twitter’s first ever, and Royal Mail. '
              '~20M UK tweets a day refreshed the inferred interests daily. Royal Mail deliveries, crossed with '
              'location metadata, placed demand on every UK postcode. Three datasets became one product: the map.'),
    kit.panel(kit.fig([
        (themed('infer', 'If A follows B, and B follows C, A might have an interest in C too'),
         '<b>Core data.</b> Interests inferred from who follows whom.'),
        (themed('venn', 'Three overlapping circles: Starcount, Twitter and Royal Mail', maxw=300),
         '<b>Three datasets.</b> Starcount’s interests, Twitter’s daily refresh, Royal Mail’s postcodes.'),
    ], 'sc-data')))

# ---- 2. the lie
STEPS = [('100', '100%'), ('75', 'Top 75%'), ('50', 'Top 50%'), ('10', 'Top 10%')]
def strip(kind, name):
    cells = ''.join(f'<div>{s(f"{kind}-{k}", f"{name} map of England, heat filter at {t.lower()}")}<span>{t}</span></div>' for k, t in STEPS)
    return f'<div class="sc-strip">{cells}</div>'
lie = kit.section(
    kit.block('The map was accurate but useless, so I made it lie, correctly.',
              'Nudging a filter by 8% blanked 90% of the country: London always won. Clients needed to see where else '
              'demand existed, not where people live.',
              'With the Data team I rebalanced the projection: technically wrong, like a subway map, and chosen for the '
              'decision it serves.'),
    kit.panel('<div class="sc-lie">'
              f'<figure>{strip("acc", "Accurate")}<figcaption><b>Accurate.</b> One step in, London and one speck are left. '
              'At the top 10%, nothing.</figcaption></figure>'
              f'<figure>{strip("reb", "Rebalanced")}<figcaption><b>Rebalanced.</b> The same 4 steps. Demand thins out across '
              'the country, and at the top 10% London and one spot in the north remain.</figcaption></figure>'
              '</div>'))

# ---- 3. the prototype sold it
proto = kit.section(
    kit.block('Clients committed on the strength of the prototype alone.',
              'Most of our clients still ran software from the 90s. When sales walked in with a rough proof of concept, '
              'prospects wanted it on sight, price unset, features half-built. So every pass ran function and polish in '
              'equal parts: the prototype was the sales deck.',
              '3D extrusion tied height to value, which freed color for secondary cues. Animation showed interest '
              'moving as waves: in and out of London, or spreading across neighboring areas.'),
    kit.panel(kit.fig([
        (s('extruded', 'Audiences in 3D: London’s areas extruded by audience score, with the Audience Insight pane'),
         '<b>Extruded.</b> Audience score as height, around London. Color is left for other cues.')], 'cs-1')))

# ---- 4. features
# the layer bar: whole on wide screens; on a phone in 3 pieces at one scale, so its labels stay readable.
# Not lazy: one of the two is always hidden, and a hidden lazy image never loads.
BAR_ALT = ('The layer bar: Customers off, Lookalikes, Catchment, Geofence with 12 pins and Motivations with 14 picks on, '
           'each with a delete, then the heat filter')
feat = kit.section(
    kit.block('Every feature ran through the map, in both directions.',
              'Clients overlaid their own CRM and catchment files, and dropped pins to define bespoke geofences. '
              'Every upload ran through one <span class="nw">6-state</span> toggle: file upload, processing, cancel, ON, OFF, delete. I sized '
              'it for the small laptops sales reps carried.',
              'Filters fine-tuned an audience, and the summary pane updated live. Lookalikes ran the logic in reverse: '
              'given a market that works, it suggested areas with matching interests and behaviors.'),
    kit.panel(
        kit.fig([('<div class="sc-bar-d">' + s('f-bar', BAR_ALT).replace(' loading="lazy"', '') + '</div>'
                  '<div class="sc-bar-m" role="img" aria-label="' + kit.esc(BAR_ALT) + '">'
                  + ''.join(f'<img class="cs-shot" src="img/f-bar{i}.webp" alt="" width="{wh(f"f-bar{i}")[0]}" '
                            f'height="{wh(f"f-bar{i}")[1]}" style="width:{wh(f"f-bar{i}")[0] / 589 * 100:.2f}%">' for i in (1, 2, 3))
                  + '</div>',
                  '<b>Layers.</b> Customers, lookalikes, catchment, geofence, motivations: one toggle each, with its '
                  'count and a delete.')], 'cs-1 sc-bar')
        + kit.fig([
            (s('f-upload', 'Upload customer file: a .csv with customer_id, postcode, segment, uploading, with a cancel'),
             '<b>Upload.</b> A customer file on its way in, with its cancel.'),
            (s('f-filter', 'The motivations filter: lifestyle, financial, time and social media groups, with counts of picks'),
             '<b>Filters.</b> Motivations picked by group, with a count on each.'),
            (s('f-insight', 'The Audience Insight pane: passions, lifestyle, financial and time motivations'),
             '<b>Summary.</b> The insight pane follows every filter.'),
        ], 'sc-feat')))

# ---- close
last = kit.section(
    kit.block('The map that lied was among the product’s best received features.',
              'The rebalanced heatmap had been questioned internally as a risk. Audiences passed its £1M first-year '
              'target on day 91. Accurate is a property of the data; helpful is a design decision. Clients paid for the '
              'decision.',
              'Design grew from one designer reporting into engineering to a <span class="nw">5-person</span> department driving product.'),
    cls='cs-last')

CSS = """
.sc-hero{padding-bottom:clamp(24px,4vw,56px)}
.cs-shot{border-radius:6px}
.sc-dia{display:block;width:100%;height:auto;margin-inline:auto}
.cs-row+.cs-row{margin-top:clamp(40px,6vw,72px)}
/* the data panel: the wide inference diagram beside the Venn */
.sc-data{grid-template-columns:minmax(0,2.2fr) minmax(0,1fr);align-items:end;gap:clamp(32px,5vw,72px)}
.nw{white-space:nowrap}
/* the lie: two rows of the same 4 filter steps */
.sc-lie figure+figure{margin-top:clamp(40px,6vw,72px)}
.sc-strip{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(10px,1.4vw,20px)}
.sc-strip span{display:block;margin-top:10px;text-align:center;font-size:13px;color:var(--soft);font-variant-numeric:tabular-nums}
.sc-lie figcaption{margin-top:16px;font-size:14px;line-height:1.45;color:var(--body);max-width:60ch}
.sc-lie figcaption b{font-weight:600;color:var(--ink)}
.cs-row figcaption{max-width:44ch}
/* features: the bar on top, then 3 details, top-aligned */
.sc-bar-m{display:none}
.sc-bar-m img{margin:0}
.sc-bar-m img+img{margin-top:8px}
.sc-feat{grid-template-columns:minmax(0,1.25fr) minmax(0,1fr) minmax(0,.72fr);align-items:start;max-width:1000px;margin-inline:auto}
.sc-bar{max-width:1000px;margin-inline:auto}
@media (max-width:860px){.sc-data{grid-template-columns:1fr}.sc-data .sc-dia{max-width:560px}}
@media (max-width:600px){
  .sc-strip{grid-template-columns:repeat(2,minmax(0,1fr))}
  .sc-feat{grid-template-columns:1fr}
  .sc-bar-d{display:none}
  .sc-bar-m{display:block}
  .cs-top .cs-facts{grid-template-columns:1fr}
  .sc-feat figure:nth-child(2) .cs-shot{max-width:300px}
  .sc-feat figure:nth-child(3) .cs-shot{max-width:220px}
}
"""
body = top + hero + '\n' + data + lie + proto + feat + last
K.write_case('starcount', 'Starcount · Cesar Garcia', body,
             desc='Starcount’s Audiences lied on purpose, and hit its £1M first-year target in 91 days.',
             tint='#66fff7', css_extra=CSS)
