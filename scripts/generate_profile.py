#!/usr/bin/env python3
"""Generate original GitHub profile cards and README. Python 3, stdlib only."""
import json
from generate_sigua_card import render as sigua_card
from generate_contribution_calendar import validate as validate_calendar, render as render_calendar
from pathlib import Path
from html import escape as esc
ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / 'source/profile.json').read_text())
PHOTO = (ROOT / 'source/bomana-preview.jpg.b64').read_text().strip()
OLED = (ROOT / 'source/azoth-oled.png.b64').read_text().strip()
OUT = ROOT / 'assets'
OUT.mkdir(exist_ok=True)

def card(p, dark, mobile):
    if p["id"] == "sigua": return sigua_card(p,dark,mobile)
    w,h = (440,510) if mobile else (960,380)
    bg,fg,muted,line = ('#141c25','#edf2f6','#a9b9c8','#33414f') if dark else ('#f5f3ed','#172a36','#526570','#d6dedb')
    accent = '#efd371' if p['id']=='bomana' else '#73cfb4'
    x,y,pw,ph = (24,250,392,226) if mobile else (420,24,516,310)
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc">',f'<title id="title">{esc(p["name"])}</title><desc id="desc">{esc(p["alt"])}</desc>',f'<defs><clipPath id="window"><rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="16"/></clipPath></defs>',f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="24" fill="{bg}" stroke="{line}"/>']
    def text(x,y,s,size=16,color=fg,weight=400,spacing=0):
        out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" letter-spacing="{spacing}" fill="{color}">{esc(s)}</text>')
    left=24 if mobile else 30
    text(left,39 if mobile else 49,p['kicker'],11,muted,700,1.2)
    text(left,88 if mobile else 109,p['name'],42 if mobile else 48,fg,700,-1.5)
    if mobile:
        for i,s in enumerate(p['mobile_subtitle']): text(left,124+i*25,s,21,fg,500)
        for i,s in enumerate(p['lines']): text(left,184+i*23,s,15,muted)
    else:
        # Deliberately broken lines keep readable text at desktop card scale.
        for i,s in enumerate(p['mobile_subtitle']): text(left,155+i*30,s,24,fg,500)
        for i,s in enumerate(p['lines']): text(left,230+i*25,s,16,muted)
        out.append(f'<rect x="{left}" y="292" width="172" height="28" rx="14" fill="{accent}"/>')
        text(left+14,311,p['tag'],11,'#182d32',700,1)
    if p['id']=='bomana':
        out.append(f'<image x="{x}" y="{y}" width="{pw}" height="{ph}" preserveAspectRatio="xMidYMid meet" clip-path="url(#window)" xlink:href="data:image/jpeg;base64,{PHOTO}"/>')
        caption=p.get('caption','PUBLIC PRODUCT SCREENSHOT · CROPPED')
    elif p['id']=='azoth':
        out.append(f'<rect x="{x}" y="{y}" width="{pw}" height="{ph}" rx="16" fill="#171c22"/>')
        out.append(f'<image x="{x+16}" y="{y+15}" width="{pw-32}" height="{ph-30}" preserveAspectRatio="xMidYMid meet" xlink:href="data:image/png;base64,{OLED}"/>')
        caption='PUBLIC OLED PREVIEW · SAMPLE FRAME'
    else:
        out.append(f'<g clip-path="url(#window)"><rect x="{x}" y="{y}" width="{pw}" height="{ph}" fill="'+('#20352f' if dark else '#e0eae0')+'"/>')
        # Original schematic geography, intentionally independent of product UI.
        for j in range(12):
            yy=y-35+j*38
            out.append(f'<path d="M {x-50} {yy} C {x+100} {yy-65}, {x+185} {yy+105}, {x+pw+40} {yy+10}" fill="none" stroke="'+('#3a5347' if dark else '#bfd1c0')+'" stroke-width="1.2"/>')
        out.append(f'<path d="M {x+pw*.65} {y-20} C {x+pw*.32} {y+80}, {x+pw*.87} {y+150}, {x+pw*.43} {y+ph+25}" fill="none" stroke="'+('#598b91' if dark else '#a0c9d1')+'" stroke-width="30"/>')
        path=f'M {x+pw*.15} {y+ph*.70} C {x+pw*.36} {y+ph*.73}, {x+pw*.25} {y+ph*.24}, {x+pw*.50} {y+ph*.32} S {x+pw*.68} {y+ph*.67}, {x+pw*.82} {y+ph*.28}'
        out.append(f'<path d="{path}" fill="none" stroke="{bg}" stroke-width="10" stroke-linecap="round"/><path d="{path}" fill="none" stroke="'+('#8be0bf' if dark else '#25785e')+'" stroke-width="4" stroke-linecap="round"/>')
        for xx,yy in [(.15,.70),(.50,.32),(.82,.28)]:
            out.append(f'<circle cx="{x+pw*xx}" cy="{y+ph*yy}" r="8" fill="{accent}" stroke="{bg}" stroke-width="4"/>')
        out.append('</g>'); caption='ORIGINAL MAP ILLUSTRATION'
    text(x,y+ph+20,caption,9,muted,500,1)
    out.append('</svg>')
    return '\n'.join(out)+'\n'

def picture(p):
    a=p['id']
    return '\n'.join([f'<a href="{p["url"]}">','  <picture>',f'    <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="./assets/{a}-mobile-dark.svg">',f'    <source media="(max-width: 600px)" srcset="./assets/{a}-mobile-light.svg">',f'    <source media="(prefers-color-scheme: dark)" srcset="./assets/{a}-dark.svg">',f'    <img src="./assets/{a}-light.svg" alt="{esc(p["alt"])}" width="100%">','  </picture>','</a>'])

def oss_card(dark, mobile):
    cols=1 if mobile else 3
    rows=(len(D['contributions'])+cols-1)//cols
    w,h=(440,56+rows*82) if mobile else (960,94+rows*82)
    bg,fg,muted,line=('#141c25','#edf2f6','#a9b9c8','#33414f') if dark else ('#f5f3ed','#172a36','#526570','#d6dedb')
    out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title desc"><title id="title">Open-source contributions</title><desc id="desc">Selected upstream pull requests by Thankyou-Cheems. Status checked {esc(D["contributions_checked"])}.</desc>',f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="24" fill="{bg}" stroke="{line}"/>']
    def tx(x,y,t,size=16,color=fg,weight=400):
        out.append(f'<text x="{x}" y="{y}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{esc(t)}</text>')
    tx(24,33,'OPEN-SOURCE CONTRIBUTIONS',11,muted,700)
    for i,c in enumerate(D['contributions']):
        x=24+(i%cols)*304
        y=(76 if mobile else 82)+(i//cols)*82
        state=c['items'][0][2]
        tx(x,y,c['name'],23,fg,700)
        tx(x,y+25,f"{len(c['items'])} {state}",15,'#99712a' if not dark and state=='open' else '#e6bf66' if state=='open' else '#28755a' if not dark else '#80d5b2',600)
        tx(x+94,y+25,' / '.join('#'+str(a[0]) for a in c['items']),14,muted)
    tx(24,h-14,'THANKYOU-CHEEMS · CHECKED '+D['contributions_checked_short'],9,muted)
    out.append('</svg>')
    return '\n'.join(out)+'\n'

for mobile in [False,True]:
    for dark in [False,True]:
        name='oss'+('-mobile' if mobile else '')+('-dark' if dark else '-light')+'.svg'
        (OUT/name).write_text(oss_card(dark,mobile))

calendar=validate_calendar(json.loads((ROOT/'source/contributions.json').read_text()))
for mobile in [False,True]:
    for dark in [False,True]:
        name='contributions'+('-mobile' if mobile else '')+('-dark' if dark else '-light')+'.svg'
        (OUT/name).write_text(render_calendar(calendar,dark,mobile))
readme=[f'# {D["name"]}',D['education'],D['intro'],' · '.join(f'[{s}]({u})' for s,u in D['contacts'])]
if D.get('experience'):
    readme += ['## Experience']
    for job in D['experience']:
        readme += [f'**{job["role"]} · {job["organization"]}**',job['description']]
readme += ['## Independent projects']

for p in D['projects']:
    for mobile in [False, True]:
        for dark in [False,True]:
            name=p['id']+('-mobile' if mobile else '')+('-dark' if dark else '-light')+'.svg'
            (OUT/name).write_text(card(p,dark,mobile))
    readme.extend([picture(p),p['body'],' · '.join(f'[{s}]({u})' for s,u in p['links'])])
    if p['id'] == 'bomana':
        readme.append('<sub>Bomana is an independent third-party project, not affiliated with or endorsed by Gaijin. Bombing and weapon references concern only in-game virtual mechanics.</sub>')
readme += ['### More developer tools', '\n'.join(f'- **[{name}]({url})** — {summary}' for name,url,summary in D['additional_projects'])]
states={state:sum(item[2]==state for c in D['contributions'] for item in c['items']) for state in ('merged','open','closed')}
status_summary=', '.join(f'{count} {state}' for state,count in states.items() if count)
readme += ['## Open-source contributions', picture({'id':'oss','url':'https://github.com/search?q=is%3Apr+author%3AThankyou-Cheems&amp;type=pullrequests','alt':f'Open-source contributions: {status_summary} pull requests. Status checked {D["contributions_checked"]}.'})]
for c in D['contributions']:
    readme += [f'**[{c["name"]}](https://github.com/{c["repo"]})** · {c["summary"]}','\n'.join(f'- [{label} · #{n}](https://github.com/{c["repo"]}/pull/{n}) — {state}' for n,label,state in c['items'])]
readme += [f'<sub>Contributions as Thankyou-Cheems. PR status last checked {D["contributions_checked"]}.</sub>',
 '**Tools:** ' + ' · '.join(D['tools']),
 '## GitHub contributions',
 picture({'id':'contributions','url':'https://github.com/Thankyou-Cheems','alt':f'Isometric daily GitHub contribution calendar: {calendar["totalContributions"]:,} contributions from {calendar["from"]} to {calendar["to"]}. Green levels match GitHub; heights are logarithmic.'}),
 f'<sub>Public calendar snapshot, {calendar["from"]} to {calendar["to"]}; private activity appears only as aggregated counts when enabled. Counts include qualifying commits, pull requests, issues, reviews and other contributions.</sub>',
 '<!-- Generated by scripts/generate_profile.py from source/profile.json. -->']
(ROOT/'README.md').write_text('\n\n'.join(readme)+'\n')
print(f'Generated README.md and {4*(len(D["projects"])+2)} theme/viewport SVGs.')
