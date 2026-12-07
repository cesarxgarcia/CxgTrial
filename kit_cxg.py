#!/usr/bin/env python3
"""cxg trial: the Clarus case design (ClarusCases/kit.py, imported as is, so the styling is the same) inside a cxg
header and footer. A case's build.py: import kit_cxg as K; use K.kit.top / block / panel / fig / section / sprite / shot
(see ClarusCases/kit.py), K.stats for a row of headline numbers, then K.write_case(...)."""
import os, sys
sys.path.insert(0, '/Users/cgair/Claude/ClarusCases'); import kit   # noqa: E402

ROOT = os.path.dirname(os.path.abspath(__file__))
# the home groups the phone cases on one row and the desktop cases on the next, so the next-case links follow that order
ORDER = [('confirmo', 'Confirmo'), ('penfold', 'Penfold'), ('mara', 'Mara'), ('cable', 'Cable'), ('starcount', 'Starcount')]

SITE_CSS = """
.cs{padding-top:28px}
.cx-top{display:flex;justify-content:space-between;align-items:center;gap:24px;padding-bottom:clamp(48px,8vw,104px)}
.cx-top a{color:var(--ink);text-decoration:none}
.cx-id{display:flex;align-items:baseline;gap:12px}.cx-ver{font:500 12px/1 "IBM Plex Mono",ui-monospace,monospace;color:var(--body)}
.cx-mark{font:700 15px/1 "Inter Tight",Inter,sans-serif;letter-spacing:.06em}
.cx-links{display:flex;gap:22px;flex-wrap:wrap;justify-content:flex-end}
.cx-links a{font:700 11px/1 Inter,"Helvetica Neue",Helvetica,Arial,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--soft);transition:color .15s}
.cx-links a:hover{color:var(--ink)}
.cs-foot{margin-top:clamp(64px,8vw,120px);border-top:1px solid var(--rule);padding-top:28px;display:grid;grid-template-columns:1fr auto 1fr;align-items:baseline;gap:16px;font-size:15px}
.cs-foot a{color:var(--ink);text-decoration:none}
.cs-foot a:last-child{text-align:right}
.cs-foot span{font-size:13px;color:var(--soft)}
/* facts: as many columns as the page has facts */
.cs-facts{grid-template-columns:repeat(var(--nf,4),1fr);row-gap:24px}
/* a row of headline numbers (optional) */
.cx-stats{margin-top:clamp(32px,4vw,56px);display:grid;grid-template-columns:repeat(var(--ns,3),minmax(0,1fr));gap:24px 32px}
.cx-stats b{display:block;font:600 clamp(32px,4vw,56px)/1.05 "Inter Tight",Inter,sans-serif;letter-spacing:-.02em;color:var(--ink);font-variant-numeric:tabular-nums}
.cx-stats span{display:block;margin-top:8px;font-size:14px;color:var(--body);max-width:24ch}
/* lede at 2/3 of the column, ending where the home page's middle card ends (same formula as home .lead p) */
.cs-lede{max-width:calc((200% - clamp(16px,2vw,24px)) / 3)}
@media (max-width:860px){.cs-lede{max-width:none}}
@media (max-width:600px){.cs-facts{grid-template-columns:1fr}.cx-links{gap:14px}.cx-links a{font-size:10px}.cx-stats{grid-template-columns:1fr 1fr}}
"""
LINKS = [('CV', 'https://www.cesarxgarcia.com/cv'), ('LinkedIn', 'https://www.linkedin.com/in/cesarxgarcia'),
         ('GitHub', 'https://github.com/cesarxgarcia'), ('Contact', 'mailto:cesar@cesarxgarcia.com')]

VERSION = None   # set by a case's build.py while he reviews: shows the version and build time next to the mark

def header(home='../'):
    l = ''.join(f'<a href="{h}">{t}</a>' for t, h in LINKS)
    v = ''
    if VERSION:
        import datetime
        n = datetime.datetime.now(); v = f'<span class="cx-ver">{VERSION} · {n.day} {n:%b %H:%M}</span>'
    return f'<header class="cx-top"><span class="cx-id"><a class="cx-mark" href="{home}">CXG</a>{v}</span><nav class="cx-links">{l}</nav></header>\n'

def stats(items):
    """items = [(value, label)]: the page's headline numbers, exactly as on the source page"""
    return f'<div class="cx-stats" style="--ns:{len(items)}">' + ''.join(f'<div><b>{v}</b><span>{t}</span></div>' for v, t in items) + '</div>'

def top(h1, lede, facts, stats_row=None):
    """kit.top with any number of facts (cxg pages carry 3 or 4), optional headline numbers under the lede"""
    nf = 3 if len(facts) == 6 else len(facts)          # 6 tags sit in a 3 x 2 grid
    t = kit.top(h1, lede, facts).replace('<dl class="cs-facts">', f'<dl class="cs-facts" style="--nf:{nf}">')
    if stats_row: t = t.replace('<dl class="cs-facts"', stats(stats_row) + '\n  <dl class="cs-facts"', 1)
    return t

# the v14 round (2026-12-06): each case's new version, and Confirmo v14's spacing for all of them (Calipso)
CUR = {'confirmo': 'confirmo-v14', 'penfold': 'penfold-live', 'mara': 'mara-live', 'cable': 'cable-live', 'starcount': 'starcount-live'}
V14_CSS = ('.cs section{margin-top:clamp(96px,13.4vw,192px)}'
           '.cs section>.cs-panel,.cs section>.pf-trio{margin-top:clamp(48px,6.7vw,96px)}'
           '.cs-text p+p{margin-top:1.55em}.cs-row{column-gap:clamp(16px,3.4vw,48px)}')

GEIST_CSS = ("@font-face{font-family:'Geist';font-style:normal;font-weight:100 900;font-display:block;src:url(fonts/Geist-Variable.woff2) format('woff2')}"
             "@font-face{font-family:'Geist';font-style:italic;font-weight:100 900;font-display:block;src:url(fonts/Geist-Italic-Variable.woff2) format('woff2')}"
             "@font-face{font-family:'Geist Mono';font-style:normal;font-weight:100 900;font-display:block;src:url(fonts/GeistMono-Variable.woff2) format('woff2')}"
             "body,.cs h1,.cs h2,.cs h3,.cx-mark,.cx-links a,.cx-stats b{font-family:'Geist',system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}"
             ".cs figcaption,.cs figcaption *{font-family:'Geist Mono',ui-monospace,monospace}")

def write_case(slug, title, body, desc='', tint=None, css_extra='', css_before='', head_extra='', tail_extra=''):
    """writes CxgCases/<slug>/index.html: cxg header, the case body, footer with All work and the next case.
    head_extra goes in <head> (e.g. a stylesheet a live prototype needs); tail_extra before </body> (its scripts)."""
    new = slug in CUR.values()   # the v14-style round (his call 2026-12-06): next links go to the new versions, with the v14 air
    order = [(CUR.get(s, s), n) for s, n in ORDER] if new else ORDER
    i = [s for s, _ in order].index(slug); nslug, nname = order[(i + 1) % len(order)]
    if new:   # v14 round: the air, and Confirmo v14's type (Geist, captions in Geist Mono), fonts copied beside the page
        css_extra = css_extra + V14_CSS + GEIST_CSS
        import shutil; fd = os.path.join(ROOT, slug, 'fonts'); os.makedirs(fd, exist_ok=True)
        for f in ('Geist-Variable.woff2', 'Geist-Italic-Variable.woff2', 'GeistMono-Variable.woff2'):
            src = os.path.join(ROOT, 'confirmo-v14', 'fonts', f)
            if os.path.abspath(src) != os.path.abspath(os.path.join(fd, f)): shutil.copy(src, fd)
    page = ('<div class="cs">\n' + header() + '<main>\n' + body + '</main>\n'
            f'<footer class="cs-foot"><a href="../">← All work</a><span>&copy; 2026 Cesar Garcia</span><a href="../{nslug}/">{nname} →</a></footer>\n</div>\n')
    head = (f'<title>{title}</title>\n<meta name="robots" content="noindex">\n<meta name="description" content="{kit.esc(desc)}">\n' + kit.FONTS
            + '<style>\n' + kit.RESET + css_before + kit.CSS + css_extra + SITE_CSS + kit.tint_css(tint) + kit.mark_css(slug) + '</style>\n' + head_extra)
    out = os.path.join(ROOT, slug); os.makedirs(out, exist_ok=True)
    open(out + '/index.html', 'w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
                                         + head + '</head><body>\n' + page + kit.SCRIPT + '\n' + tail_extra + '</body></html>\n')
    print('wrote', out + '/index.html', os.path.getsize(out + '/index.html'), 'bytes')
