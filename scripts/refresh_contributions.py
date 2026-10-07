#!/usr/bin/env python3
"""Manually refresh public GitHub calendar. No token, private-repo reads, or push.
Use --private included only after confirming private totals are publicly shown.
Run: python3 scripts/refresh_contributions.py --private unknown
"""
import argparse,datetime as dt,json,urllib.request
from pathlib import Path
from generate_contribution_calendar import render
from parse_public_contributions import parse
ROOT=Path(__file__).resolve().parents[1]
URL='https://github.com/users/Thankyou-Cheems/contributions'
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--private',choices=['included','not-included','unknown'],default='unknown');args=ap.parse_args()
    req=urllib.request.Request(URL,headers={'User-Agent':'Thankyou-Cheems-profile-calendar/1.0','Accept':'text/html'})
    with urllib.request.urlopen(req,timeout=30) as response:
        if response.geturl().split('/')[2]!='github.com':raise ValueError('Unexpected redirect host')
        content=response.read(2_000_001)
        if len(content)>2_000_000:raise ValueError('Unexpected calendar size')
    timestamp=dt.datetime.now(dt.timezone.utc).isoformat()
    data=parse(content.decode('utf-8'),timestamp,args.private)
    # Parse, validate and generate every asset before changing any existing file.
    outputs={ROOT/'source/contributions.json':json.dumps(data,indent=2)+'\n'}
    for dark in [False,True]:
        for mobile in [False,True]:
            name='contributions'+('-mobile' if mobile else '')+('-dark' if dark else '-light')+'.svg'
            outputs[ROOT/'assets'/name]=render(data,dark,mobile)
    for path,text in outputs.items():
        path.parent.mkdir(parents=True,exist_ok=True);tmp=path.with_suffix(path.suffix+'.tmp');tmp.write_text(text);tmp.replace(path)
    print(f'Updated {len(data["days"])} days, {data["totalContributions"]:,} contributions; private coverage: {args.private}. No commit or push performed.')
if __name__=='__main__':main()
