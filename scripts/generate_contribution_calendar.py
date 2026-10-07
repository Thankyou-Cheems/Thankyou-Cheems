#!/usr/bin/env python3
"""Original isometric contribution calendar. Offline, strict aggregate-only input.
Usage: python3 scripts/generate_contribution_calendar.py data.json --out assets
No network, tokens, private repository identities, or synthesized dates.
"""
import argparse, datetime as dt, json, math
from html import escape
from pathlib import Path
LEVELS=['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE']
KEYS={'schemaVersion','username','from','to','fetchedAt','source','privateContributions','totalContributions','days'}

def validate(data):
    if not isinstance(data,dict) or set(data)!=KEYS: raise ValueError('Input must contain exactly the documented aggregate-only keys')
    if data['schemaVersion']!=1 or data['username']!='Thankyou-Cheems': raise ValueError('Unexpected schema or account')
    if data['source'] not in ['github-graphql-contributionCalendar','github-public-contribution-calendar']: raise ValueError('Official GitHub calendar source required')
    if data['privateContributions'] not in ['included','not-included','unknown']: raise ValueError('Private contribution coverage must be stated')
    start,end=dt.date.fromisoformat(data['from']),dt.date.fromisoformat(data['to'])
    if not 364 <= (end-start).days <= 370: raise ValueError('A full GitHub year calendar (365–371 days, week-aligned) is required')
    fetched=dt.datetime.fromisoformat(data['fetchedAt'].replace('Z','+00:00'))
    if fetched.tzinfo is None or end>fetched.date(): raise ValueError('Timezone required; future calendar dates are not accepted')
    days=data['days']
    if not isinstance(days,list) or len(days)!=(end-start).days+1: raise ValueError('Missing calendar days; never fill absent dates with zero')
    for i,d in enumerate(days):
        if not isinstance(d,dict) or set(d)!={'date','contributionCount','contributionLevel'}: raise ValueError('Each day must contain only date, count and level')
        if d['date']!=(start+dt.timedelta(days=i)).isoformat(): raise ValueError('Dates must be consecutive, unique, sorted')
        if type(d['contributionCount']) is not int or not 0<=d['contributionCount']<=10000000: raise ValueError('Invalid count')
        if d['contributionLevel'] not in LEVELS: raise ValueError('Invalid GitHub contribution level')
        if (d['contributionCount']==0)!=(d['contributionLevel']=='NONE'): raise ValueError('Count/level mismatch')
    if type(data['totalContributions']) is not int or sum(d['contributionCount'] for d in days)!=data['totalContributions']: raise ValueError('Daily counts do not match total')
    return data

def shade(hexcolor,factor):
    return '#'+''.join(f'{round(int(hexcolor[i:i+2],16)*factor):02x}' for i in [1,3,5])

def render(data,dark=False,mobile=False):
    validate(data)
    width,height=(440,774) if mobile else (960,520)
    bg,fg,muted,border=('#101b17','#e8f4ed','#a2b9ad','#2a4035') if dark else ('#f7faf7','#193d2a','#526f5d','#d7e3d9')
    colors=['#25382e','#0e4429','#006d32','#26a641','#39d353'] if dark else ['#e4ede5','#9be9a8','#40c463','#30a14e','#216e39']
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',f'<title id="title">GitHub contributions: {data["totalContributions"]:,}</title>',f'<desc id="desc">Daily contribution calendar for {data["username"]}, {data["from"]} to {data["to"]}. Green levels are from GitHub; column heights use a logarithmic scale. Private contributions: {data["privateContributions"]}. Counts may include commits, pull requests, issues, reviews and other GitHub contribution events.</desc>',f'<rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="22" fill="{bg}" stroke="{border}"/>']
    def text(x,y,s,size=13,color=fg,weight=400):
        o.append(f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,Arial,sans-serif" font-size="{size}" font-weight="{weight}">{escape(str(s))}</text>')
    def poly(points,fill,opacity=1):
        ps=' '.join(f'{x:.2f},{y:.2f}' for x,y in points)
        o.append(f'<polygon points="{ps}" fill="{fill}" opacity="{opacity}"/>')
    text(24,35,'GITHUB CONTRIBUTIONS',12,muted,700)
    text(24,76,f'{data["totalContributions"]:,}',36,fg,700)
    text(24,100,f'{data["from"]} — {data["to"]}',11,muted)
    if not mobile: text(510,46,'A YEAR, ONE DAY AT A TIME',12,muted,700)
    first=dt.date.fromisoformat(data['from']);first_sunday=first-dt.timedelta(days=(first.weekday()+1)%7)
    cells=[]
    for d in data['days']:
        date=dt.date.fromisoformat(d['date']);week=(date-first_sunday).days//7;day=(date.weekday()+1)%7
        cells.append((week,day,date,d))
    maxcount=max(d['contributionCount'] for d in data['days'])
    panels=[(0,26),(27,53)] if mobile else [(0,53)]
    for panel,(lo,hi) in enumerate(panels):
        items=[c for c in cells if lo<=c[0]<=hi]
        dx,dy,vx,vy=(10.0,4.2,10.0,6.0) if mobile else (14.2,4.0,13.0,7.0)
        origin_x=98 if mobile else 120;origin_y=(203+panel*294) if mobile else 183
        maxh=58 if mobile else 88
        if mobile:
            text(24,140+panel*294,f'{items[0][2]:%b %Y} — {items[-1][2]:%b %Y}',12,fg,700)
        base=[]
        for week,day,date,d in items:
            x=origin_x+(week-lo)*dx-day*vx;y=origin_y+(week-lo)*dy+day*vy
            count=d['contributionCount'];h=2 if count==0 else 5+(math.log1p(count)/math.log1p(maxcount))*maxh
            base.append((week,day,date,d,x,y,h))
        # Cast translucent ground shadows before drawing any column faces.
        for week,day,date,d,x,y,h in base:
            if d['contributionCount']:
                poly([(x-vx*.84,y+vy*.84),(x+dx*.84,y+dy*.84),(x+dx*.84+h*.34,y+dy*.84+h*.21),(x-vx*.84+h*.34,y+vy*.84+h*.21)],'#000000',.14 if dark else .08)
        # Painter's ordering follows increasing projected depth, not date index.
        for week,day,date,d,x,y,h in sorted(base,key=lambda a:a[5]):
            color=colors[LEVELS.index(d['contributionLevel'])];a=(x,y-h);b=(x+dx*.84,y+dy*.84-h);c=(x+dx*.84-vx*.84,y+dy*.84+vy*.84-h);e=(x-vx*.84,y+vy*.84-h)
            o.append(f'<g><title>{date.isoformat()}: {d["contributionCount"]} contributions</title>')
            poly([e,c,(c[0],c[1]+h),(e[0],e[1]+h)],shade(color,.70))
            poly([b,c,(c[0],c[1]+h),(b[0],b[1]+h)],shade(color,.84))
            poly([a,b,c,e],color)
            o.append('</g>')
        # Month labels follow the Sunday edge without disclosing repository details.
        seen=set()
        for week,day,date,d,x,y,h in base:
            if date.day<=7 and (date.year,date.month) not in seen:
                seen.add((date.year,date.month))
                xx=origin_x+(week-lo)*dx-6*vx-12; yy=origin_y+(week-lo)*dy+6*vy+25
                if not mobile or date.month%2==0: text(xx,yy,date.strftime('%b'),10,muted)
    foot=height-75
    text(24,foot,'Less',10,muted)
    for i,color in enumerate(colors):o.append(f'<rect x="{56+i*17}" y="{foot-10}" width="12" height="12" rx="2" fill="{color}"/>')
    text(147,foot,'More',10,muted)
    privacy={'included':'Includes private contribution totals; no repository details.','unknown':'GitHub contribution calendar · Repository details omitted','not-included':'Public contributions only.'}[data['privateContributions']]
    text(24,foot+24,privacy,9 if mobile else 11,muted)
    text(24,foot+43,'GitHub daily counts · Log-scaled heights · '+data['fetchedAt'][:10],9 if mobile else 11,muted)
    o.append('</svg>')
    return '\n'.join(o)+'\n'

def main():
    ap=argparse.ArgumentParser();ap.add_argument('data',type=Path);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    data=validate(json.loads(args.data.read_text()));args.out.mkdir(parents=True,exist_ok=True)
    for dark in [False,True]:
        for mobile in [False,True]:
            name='contributions'+('-mobile' if mobile else '')+('-dark' if dark else '-light')+'.svg'
            (args.out/name).write_text(render(data,dark,mobile))
    print('Generated 4 contribution SVGs from verified complete daily input.')
if __name__=='__main__':main()
