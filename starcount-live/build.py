#!/usr/bin/env python3
"""Starcount, the LIVE cxg page (~/Claude/Portfolio/starcount/index.html) redone in the Confirmo v14 design
(BRIEF-live-redo.md, his call 2026-12-06). Same story, title, lede, section titles and order, numbers and screens.
Copy: the live bullets as one text block per section; the bridge paragraph folded into the prototyping block.
Screens: the 8 map screens and the 2 product screens captured from the live page's HTML screens (tools/grab.py, dsf 4);
the 2 diagrams (inference, 3 datasets) are the live page's own HTML and CSS, so they follow light and dark.
Run: python3 starcount-live/build.py (from ~/Claude/CxgCases)"""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/CxgCases'); import kit_cxg as K   # noqa: E402
kit = K.kit
from PIL import Image   # noqa: E402
D = os.path.dirname(os.path.abspath(__file__))

def s(name, alt, cls=''):
    w, h = Image.open(f'{D}/img/{name}.webp').size
    return kit.shot(f'img/{name}.webp', alt, w=w, h=h).replace('class="cs-shot"', f'class="cs-shot {cls}"' if cls else 'class="cs-shot"')

def one(name, alt, cap):
    """one desktop screen across the panel, its caption on one line"""
    return f'<div class="cs-row cs-1"><figure>{s(name, alt)}<figcaption class="cs-wide">{cap}</figcaption></figure></div>'

# ---------------------------------------------------------------- top
body = K.top(
    'Hit £1M first-year target, <em>in 91 days.</em>',
    'Starcount built a clever dataset of its own, and had rights to data nobody had monetized before. '
    'But all that data wouldn’t become a product, until I made it lie.',
    [('Role', 'Head of Product Design, first designer'), ('Market', 'Data intelligence, enterprise'),
     ('Users', 'Enterprise marketing teams'), ('Time well spent', '3.4 years'), ('Platform', 'Desktop web')],
    stats_row=[('£1M', 'first-year target'), ('91 days', 'to reach it'), ('1st ever', 'Twitter data deal')])
body += kit.panel(s('hero', 'Starcount Audiences, a map of London coloured by audience data, on a desktop screen beside the '
                            'Starcount logo', cls='sc-heroimg'), cls='sc-heropanel') + '\n'

# ---------------------------------------------------------------- 1. reports: the inference diagram (the live page's own code)
PERSON = '<svg viewBox="0 0 24 24"><path d="M12 12a4.2 4.2 0 1 0 0-8.4 4.2 4.2 0 0 0 0 8.4Zm0 2.1c-3.9 0-7.2 2-7.2 4.5V20h14.4v-1.4c0-2.5-3.3-4.5-7.2-4.5Z"/></svg>'
def ucard(lab, c, pd, ghost=False):
    g = '<i class="ghost g1"></i><i class="ghost g2"></i>' if ghost else ''
    return (f'<div class="ucard" style="--c:{c};--pd:{pd}"><span class="clab">{lab}</span>{g}<span class="uin"><i class="udot"></i>'
            f'<span class="uav">{PERSON}</span><span class="ub"><i class="n"></i><i class="post"><i class="pdot"></i></i></span></span></div>')
TRI = ('<div class="sc-dg sc-tripad"><div class="tri">'
       '<svg class="lines" viewBox="0 0 709 106" fill="none" aria-hidden="true">'
       '<defs><marker id="ag" markerWidth="9" markerHeight="9" refX="7.5" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M1,1 L7.5,4 L1,7 Z" fill="#58c470"/></marker>'
       '<marker id="ao" markerWidth="9" markerHeight="9" refX="7.5" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M1,1 L7.5,4 L1,7 Z" fill="#f0a13e"/></marker></defs>'
       '<path d="M146,68.5 C195,68.5 206,32.5 255,32.5" stroke="#58c470" stroke-width="1.8" stroke-linecap="round" marker-end="url(#ag)"/>'
       '<path d="M409,68.5 C458,68.5 469,32.5 518,32.5" stroke="#f0a13e" stroke-width="1.8" stroke-linecap="round" marker-end="url(#ao)"/></svg>'
       + ucard('A', '#9b6cff', '#58c470', ghost=True) + ucard('B', '#58c470', '#f0a13e') + ucard('C', '#f0a13e', '#0e7490')
       + '<p class="tricap">If A follows B,<br>and B follows C,<br>A <b>might</b> have an interest in C too.</p></div></div>')
body += kit.section(
    kit.block('Starcount had unique data, but sold it as consultancy reports.',
              'Its inference layer tied what people follow to what they care about: relations advertisers pay for. All '
              'insight flowed through one product, The Observatory, used only by Starcount’s own consultancy to write '
              'reports for big brands.',
              'The company wanted a product clients could drive themselves.'),
    kit.panel(kit.sprite(TRI, 789, 263, maxw=900, alt='The inference layer: A follows B, B follows C, so A might have an '
                                                       'interest in C too'), cls='sc-strip'))

# ---------------------------------------------------------------- 2. product strategy: the 3 datasets (the live page's own code)
VENN = ('<div class="sc-dg sc-vennpad"><div class="venn">'
        '<svg class="vsvg" viewBox="119.1 24.7 377.1 369.1" fill="none" aria-hidden="true">'
        '<defs><path id="rmArc" d="M191.5,322.9 A136.5,136.5 0 0 0 427.9,322.9"/><path id="scArc" d="M117.7,179.5 A127.5,127.5 0 0 1 273.9,23.3"/><path id="twArc" d="M346.1,23.3 A127.5,127.5 0 0 1 502.3,179.5"/></defs>'
        + ''.join(f'<text font-family="\'IBM Plex Mono\',monospace" font-size="12" font-weight="700" letter-spacing="1.92" fill="var(--{v})" text-anchor="middle"><textPath href="#{a}" startOffset="50%">{t}</textPath></text>'
                  for v, a, t in [('rm', 'rmArc', 'ROYAL MAIL'), ('accent', 'scArc', 'STARCOUNT'), ('tw', 'twArc', 'TWITTER')])
        + '</svg><div class="vc sc"></div><div class="vc tw"></div><div class="vc rm"></div><div class="vo sc"></div><div class="vo tw"></div>'
          '<div class="vo rm"></div><div class="vx a"><i></i></div><div class="vx b"><i></i></div><div class="vx c"><i></i></div></div></div>')
body += kit.section(
    kit.block('Three datasets became one product: a live map of UK demand.',
              'The overhauled Observatory caught on and led to two data deals: Twitter’s first ever, and Royal Mail.',
              'Core data inferred interests; ~20M UK tweets a day refreshed them daily. Royal Mail deliveries, crossed with '
              'location metadata, mapped demand on every UK postcode.'),
    kit.panel(kit.sprite(VENN, 437.1, 429.1, maxw=520, alt='Three overlapping circles: Starcount, Twitter and Royal Mail')))

# ---------------------------------------------------------------- 3. the lie: accurate against useful, the same 4 filter steps
LAZY = ' loading="lazy"'   # 8 small pictures in one panel: loaded with the page, so no row ever shows half empty
STEPS = [('100', '100%'), ('75', 'Top 75%'), ('50', 'Top 50%'), ('10', 'Top 10%')]
def maprow(pre, name, what, cap):
    figs = ''.join(f'<figure>{s(f"{pre}-{k}", f"{name} map of the UK, filter at {lab.lower()}: {what[i]}").replace(LAZY, "")}<figcaption>{lab}</figcaption></figure>'
                   for i, (k, lab) in enumerate(STEPS))
    return f'<div class="sc-maps"><div class="sc-map4">{figs}</div><p class="sc-cap">{cap}</p></div>'
body += kit.section(
    kit.block('The map was accurate but useless, so I made it lie, correctly.',
              'Nudging a filter by 8% blanked 90% of the country: London always won. Clients needed to see where else '
              'demand existed, not where people live.',
              'With the Data team I rebalanced the projection: technically wrong, like a subway map, and chosen for the '
              'decision it serves.'),
    kit.panel(maprow('acc', 'Accurate', ['the whole country lit', 'only London and one city left', 'only London left', 'blank'],
                     '<b>Accurate.</b> Each step of the filter blanks the country. London always won.')
              + maprow('use', 'Rebalanced', ['the whole country lit', 'most regions still lit', 'several cities and London', 'London and one city'],
                       '<b>Useful.</b> The same 4 steps, rebalanced: where else demand existed.'), cls='sc-mappanel'))

# ---------------------------------------------------------------- 4. prototyping (the live page's bridge paragraph is folded in here)
body += kit.section(
    kit.block('3D extrusion and animation made demand readable at a glance.',
              'Most of our clients still ran software from the 90s. When sales walked in with a rough proof of concept, '
              'prospects wanted it on sight, price unset, features half-built. So every pass ran function and polish in '
              'equal parts, the prototype doubling as the sales deck.',
              'Extrusion tied height to value, freeing color for secondary cues. Animation showed interest moving as '
              'waves: in and out of London, or spreading across neighboring areas. Clients committed on the strength of the '
              'prototype alone.'),
    kit.panel(cls='sc-one', inner=one('extruded', 'Starcount Audiences: London in 3D, each postcode area extruded by its audience score, with the '
                              'Audience Insight pane on the right',
                  '<b>Extrusion.</b> Height is the value; color is free for a second cue.')))

# ---------------------------------------------------------------- 5. feature design
body += kit.section(
    kit.block('Every feature ran through the map, in both directions.',
              'Clients overlaid their own CRM and catchment files, and dropped pins to define bespoke geofences. Those '
              'uploads ran through a six-state toggle: file upload, processing, cancel, ON, OFF, delete, in one component '
              'sized for the small laptops sales reps carried.',
              'Filters fine-tuned an audience, with the summary pane updating live. Lookalikes ran the logic in reverse: '
              'given a market that works, it suggested areas with matching interests and behaviors.'),
    kit.panel(cls='sc-one', inner=one('features', 'Starcount Audiences: the map of London and the south east with the toggles bar on top, London and '
                              'Manchester cards, the motivations filter, a customer file uploading, a postcode search and the '
                              'Audience Insight pane',
                  '<b>One map.</b> Toggles on top, a customer file uploading, filters open, the summary pane on the right.')))

# ---------------------------------------------------------------- 6. impact: the close, type-led
body += kit.section(
    kit.block('Audiences passed its £1M first-year target on day 91.',
              'The function grew from one solo designer reporting into engineering to a five-person department driving '
              'product. The rebalanced heatmap, questioned internally as a risk, was among the product’s best received '
              'features.',
              'Accurate is a property of the data; helpful is a design decision. Clients paid for the decision.'), cls='cs-last')

# ---------------------------------------------------------------- styles
CSS = """
/* the live page's ground and its teal, as Confirmo v14 keeps its own */
html:root{--bg:#f7f9fa;--glow:rgba(11,150,141,.05)}
@media (prefers-color-scheme:dark){html:root:not([data-theme="light"]){--bg:#0e141a;--glow:rgba(102,255,247,.05)}}
html:root[data-theme="dark"]{--bg:#0e141a;--glow:rgba(102,255,247,.05)}
html{overflow-x:clip}
.cs{position:relative}
.cs::before{content:"";position:absolute;left:-180px;right:-180px;top:-30px;height:780px;z-index:-1;pointer-events:none;
  background:radial-gradient(720px 460px at 50% 110px,var(--glow),transparent 72%)}
.cs h1 em{font-style:normal;background:linear-gradient(115deg,#5fbcb4 10%,#0b968d 78%);-webkit-background-clip:text;background-clip:text;
  -webkit-text-fill-color:transparent;color:#0b968d}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .cs h1 em{background-image:linear-gradient(115deg,#d6fffd 10%,#66fff7 78%)}}
:root[data-theme="dark"] .cs h1 em{background-image:linear-gradient(115deg,#d6fffd 10%,#66fff7 78%)}
@font-face{font-family:'IBM Plex Mono';font-weight:700;font-display:swap;src:url(fonts/IBMPlexMono-700.woff2) format('woff2')}
/* hero: the live page's hero picture, edge to edge in its panel */
.sc-heropanel{padding:0;overflow:hidden;border-radius:12px}
.sc-heroimg{filter:none}
/* one desktop screen per panel, as wide as the map rows; its caption on one line */
.sc-one{padding-inline:clamp(16px,4vw,56px)}
.cs-1 figcaption.cs-wide{max-width:none}
.cs-1 .cs-shot{border-radius:.6%/1.07%}
/* the 8 maps: 2 rows of 4, one height, the filter step under each, one caption per row */
.sc-mappanel{padding-inline:clamp(16px,4vw,56px)}
.sc-maps+.sc-maps{margin-top:clamp(32px,4.5vw,64px)}
.sc-map4{display:grid;grid-template-columns:repeat(4,1fr);gap:clamp(8px,1.2vw,16px)}
.sc-map4 figure{min-width:0}
.sc-map4 .cs-shot{border-radius:6px}
.sc-map4 figcaption{margin-top:10px;font-size:12px;line-height:1.3;letter-spacing:.04em;text-align:center;color:var(--body)}
.sc-cap{margin-top:14px;font:400 14px/1.45 'Geist Mono',ui-monospace,monospace;color:var(--body)}
.sc-cap b{font-weight:600;color:var(--ink)}
@media (max-width:600px){.sc-map4{grid-template-columns:repeat(2,1fr);gap:10px}.sc-cap{font-size:12px}.cs-1 figcaption{font-size:12px}}
/* ---- the 2 diagrams: the live page's own code and values ---- */
/* on a phone the inference row keeps a readable size and swipes sideways inside its panel, as on the live page */
@media (max-width:600px){.sc-strip{overflow-x:auto;-webkit-overflow-scrolling:touch}.sc-strip .cs-scr{min-width:560px}}
.sc-dg{--pht:#7d8b95;--cbg:#f0f4f7;--cbd:rgba(30,60,80,.10);--cav1:#e3eaef;--cav2:#ccd7df;--cgly:#8a9ba7;--cbar:#dde4ea;--cnam:#c6d0d8;
  --accent:#0b968d;--tw:#1DA1F2;--rm:#DA291C;--mono:'Geist Mono',ui-monospace,monospace}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .sc-dg{--pht:#7f8f9b;--cbg:#171d24;--cbd:rgba(255,255,255,.10);--cav1:#39434e;--cav2:#28313a;--cgly:#7d8b95;--cbar:#2b343d;--cnam:#3c4753;--accent:#66fff7}}
:root[data-theme="dark"] .sc-dg{--pht:#7f8f9b;--cbg:#171d24;--cbd:rgba(255,255,255,.10);--cav1:#39434e;--cav2:#28313a;--cgly:#7d8b95;--cbar:#2b343d;--cnam:#3c4753;--accent:#66fff7}
.sc-dg i{font-style:normal}
.sc-tripad{padding:30px 40px 36px}
.tri{position:relative;margin:0;display:flex;gap:80px;align-items:flex-start;width:max-content;--ph:66px;padding-bottom:calc(var(--ph)*2 - 41px)}
.tri svg.lines{position:absolute;left:0;top:0;width:100%;height:106px;z-index:5;pointer-events:none;overflow:visible}
.tricap{position:absolute;left:201.4px;top:133.5px;margin:0;font:500 11px/1.9 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--pht);max-width:none}
.tricap b{font-weight:700}
.ucard{position:relative;width:183px;flex:0 0 auto}
.clab{display:block;text-align:center;font:600 11px/1 var(--mono);letter-spacing:.2em;text-transform:uppercase;color:var(--pht);margin:0 0 8px}
.uin{display:flex;gap:11px;align-items:center;position:relative;overflow:hidden;background:var(--cbg);border:1px solid var(--cbd);border-radius:13px;padding:22px 13px;box-shadow:3px 3px 7px rgba(0,0,0,.16),8px 15px 30px -12px rgba(0,0,0,.5)}
.udot{position:absolute;top:8px;left:13px;width:9px;height:9px;border-radius:50%;background:var(--c)}
.uav{flex:0 0 41px;width:41px;height:41px;border-radius:50%;background:linear-gradient(135deg,var(--cav1),var(--cav2));display:flex;align-items:center;justify-content:center}
.uav svg{width:22px;height:22px;fill:var(--cgly)}
.ub{flex:1;min-width:0;height:41px}
.ub i{display:block;height:8px;border-radius:4px;background:var(--cbar);margin:6px 0 0}
.ub i.n{height:10px;width:62%;background:var(--cnam);margin-top:0}
.ub i.post{height:200px;width:88%;border-radius:5px;position:relative}
.ub i.pdot{position:absolute;top:6px;right:6px;width:9px;height:9px;border-radius:50%;margin:0;background:var(--pd)}
.ghost{position:absolute;left:66px;width:90.6px;border:2px dotted var(--pht);pointer-events:none}
.ghost.g1{top:100%;height:calc(var(--ph) - 47px);border-top:0;border-radius:0 0 5px 5px}
.ghost.g2{top:calc(100% + var(--ph) - 41px);height:var(--ph);border-radius:5px}
.ghost.g2::before{content:"?";position:absolute;top:.5px;left:100%;margin-left:14.4px;width:20px;height:20px;border:1px solid var(--pht);border-radius:50%;font:500 11px/18px var(--mono);letter-spacing:.14em;text-indent:.14em;text-align:center;color:var(--pht)}
.ghost.g2::after{content:"";position:absolute;top:6px;right:6px;width:9px;height:9px;border-radius:50%;background:#f0a13e}
.sc-vennpad{padding:30px}
.venn{position:relative;width:377.1px;aspect-ratio:377.1/369.1}
.venn .vsvg{position:absolute;inset:0;width:100%;height:100%;z-index:3;pointer-events:none;overflow:visible}
.vc{position:absolute;width:59.6782%;aspect-ratio:1;border-radius:50%;background:rgba(255,255,255,.10);border:0;box-shadow:0 10px 26px rgba(0,0,0,.14),inset 0 1px 1px rgba(255,255,255,.18),inset 0 -10px 22px rgba(255,255,255,.03),inset 0 0 20px rgba(0,0,0,.06)}
.vc::before{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(120% 120% at 28% 18%,rgba(255,255,255,.10),rgba(255,255,255,.02) 36%,transparent 56%);pointer-events:none}
.vo{position:absolute;width:59.6782%;aspect-ratio:1;border-radius:50%;border:1px solid}
.vc.sc,.vo.sc{left:2.448%;top:2.5014%}.vc.tw,.vo.tw{left:39.1097%;top:2.5014%}.vc.rm,.vo.rm{left:20.6966%;top:31.8116%}
.vo.sc{border-color:var(--accent)}.vo.tw{border-color:var(--tw)}.vo.rm{border-color:var(--rm)}
.vx{position:absolute;width:59.6782%;aspect-ratio:1;border-radius:50%;overflow:hidden;pointer-events:none}
.vx>i{position:absolute;display:block;width:100%;aspect-ratio:1;border-radius:50%;backdrop-filter:blur(2.5px) saturate(1.75) brightness(1.03);-webkit-backdrop-filter:blur(2.5px) saturate(1.75) brightness(1.03)}
.vx.a,.vx.b{left:2.448%;top:2.5014%}.vx.c{left:39.1097%;top:2.5014%}
.vx.a>i{left:61.43%;top:0}.vx.b>i{left:30.58%;top:48.06%}.vx.c>i{left:-30.85%;top:48.06%}
"""
K.write_case('starcount-live', 'Starcount · Cesar Garcia', body, tint='#0b968d',
             desc='Hit £1M first-year target, in 91 days.', css_extra=CSS)
