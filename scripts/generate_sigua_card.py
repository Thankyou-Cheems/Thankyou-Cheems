"""Original Sigua product overview using real publicly served model/brand artwork."""
from pathlib import Path
from html import escape
ROOT=Path(__file__).resolve().parents[1]
def render(p,dark,mobile):
    w,h=(440,820) if mobile else (960,488)
    bg,fg,muted,line,panel=('#15201b','#edf5ef','#afc1b5','#35483b','#1e3024') if dark else ('#f5f5ed','#213b2b','#596f5d','#d3ded0','#e5ecd9')
    accent='#e9ca78';model=(ROOT/'source/sigua-ztd05.png.b64').read_text().strip();logo=(ROOT/'source/sigua-brand.png.b64').read_text().strip()
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">SiguaD — Squad community toolkit</title><desc id="desc">Dual-edition vehicle catalogs, 3D armor and ballistics analysis, vehicle duels and a shared wiki. Public ZTD05 model artwork and SiguaD branding, composed as a product overview, not a screenshot.</desc>',f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="24" fill="{bg}" stroke="{line}"/>']
    def text(x,y,s,size=16,color=fg,weight=400):o.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')
    text(24,38,p['kicker'],11,muted,700)
    text(24,94,p['name'],44,fg,700)
    text(24,129,p['subtitle'],20,fg,500)
    text(24,163,p['edition_line'],14,muted)
    if not mobile:
        text(24,192,p['lines'][0],15,muted)
        text(24,222,p['lines'][1],15,muted)
        x,y,pw,ph=408,24,528,290
    else:x,y,pw,ph=24,189,392,245
    o.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="17" fill="{panel}"/>')
    # A restrained technical grid frames genuine product art, not a fabricated interface.
    for i in range(1,7):o.append(f'<path d="M {x+pw*i/7} {y+18} V {y+ph-18}" stroke="{line}" stroke-width=".7" opacity=".55"/>')
    o.append(f'<ellipse cx="{x+pw*.52}" cy="{y+ph*.85}" rx="{pw*.34}" ry="{ph*.06}" fill="#000000" opacity=".12"/>')
    o.append(f'<image x="{x+2}" y="{y+12}" width="{pw-4}" height="{ph-30}" xlink:href="data:image/png;base64,{model}"/>')
    lx,ly=(342,58) if mobile else (326,70)
    o.append(f'<rect x="{lx}" y="{ly}" width="64" height="70" rx="9" fill="#17241e"/><image x="{lx+5}" y="{ly+4}" width="54" height="62" xlink:href="data:image/png;base64,{logo}"/>')
    text(x+14,y+ph-12,'PUBLIC ZTD05 MODEL ART · PRODUCT OVERVIEW',8,muted,600)
    tiles=p['features']
    for i,(n,title,lines) in enumerate(tiles):
        tx,ty,tw,th=(24,460+i*108,392,92) if mobile else (24+i*310,340,292,120)
        o.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="13" fill="{panel}" stroke="{line}"/>')
        text(tx+14,ty+25,n,11,'#aa8435' if not dark else accent,700)
        text(tx+44,ty+25,title,16,fg,700)
        for j,s in enumerate(lines):text(tx+14,ty+51+j*20,s,13,muted)
    o.append('</svg>');return '\n'.join(o)+'\n'
