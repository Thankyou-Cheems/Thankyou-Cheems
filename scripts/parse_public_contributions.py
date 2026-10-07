#!/usr/bin/env python3
"""Convert saved official GitHub contribution HTML to aggregate-only JSON.
Does not guess missing counts, infer private visibility, or fetch private resources.
"""
import argparse,datetime as dt,json,re
from html.parser import HTMLParser
from pathlib import Path
from generate_contribution_calendar import LEVELS,validate
class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__();self.cells={};self.tips={};self.tip=None;self.heading=False;self.heading_parts=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='td' and 'data-date' in a:
            if a['id'] in self.cells:raise ValueError('Duplicate cell id')
            self.cells[a['id']]={'date':a['data-date'],'contributionLevel':LEVELS[int(a['data-level'])]}
        if tag=='tool-tip':self.tip=a.get('for');self.tips[self.tip]=[]
        if tag=='h2' and a.get('id')=='js-contribution-activity-description':self.heading=True
    def handle_data(self,s):
        if self.tip:self.tips[self.tip].append(s)
        if self.heading:self.heading_parts.append(s)
    def handle_endtag(self,tag):
        if tag=='tool-tip':self.tip=None
        if tag=='h2':self.heading=False

def parse(html,fetched_at,private='unknown'):
    p=CalendarParser();p.feed(html);days=[];today=dt.datetime.fromisoformat(fetched_at.replace('Z','+00:00')).date()
    for key,cell in p.cells.items():
        if dt.date.fromisoformat(cell['date'])>today:raise ValueError('Future dated cell; requires review, never publish as real activity')
        tip=''.join(p.tips.get(key,[])).strip();m=re.match(r'(No|[\d,]+) contributions? on ',tip)
        if not m:raise ValueError('Missing or unrecognized count tooltip for '+cell['date'])
        days.append({**cell,'contributionCount':0 if m[1]=='No' else int(m[1].replace(',',''))})
    days.sort(key=lambda d:d['date']);head=' '.join(p.heading_parts);m=re.search(r'([\d,]+)\s+contributions?\s+in the last year',head)
    if not m:raise ValueError('Unable to verify calendar heading total')
    data={'schemaVersion':1,'username':'Thankyou-Cheems','from':days[0]['date'],'to':days[-1]['date'],'fetchedAt':fetched_at,'source':'github-public-contribution-calendar','privateContributions':private,'totalContributions':int(m[1].replace(',','')),'days':days}
    return validate(data)
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('html',type=Path);ap.add_argument('--fetched-at',required=True);ap.add_argument('--out',type=Path,required=True);ap.add_argument('--private',choices=['included','not-included','unknown'],default='unknown');a=ap.parse_args()
    data=parse(a.html.read_text(),a.fetched_at,a.private);a.out.write_text(json.dumps(data,indent=2)+'\n');print(f'Validated {len(data["days"])} consecutive dates; total {data["totalContributions"]}')
