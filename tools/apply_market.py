#!/usr/bin/env python3
"""Copy this week's prices from market/latest.json into an edition: ytd, week %, price for every listed company. No tokens.
Usage: python3 -I tools/apply_market.py editions/YYYY-MM-DD.json"""
import json, os, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p=sys.argv[1];e=json.load(open(p))
mf=os.path.join(ROOT,'market','latest.json')
if not os.path.exists(mf): sys.exit('no market/latest.json: use the web-search fallback')
m=json.load(open(mf));n=0
for c in e['companies']:
    r=m['companies'].get(c['t'])
    if not r or r.get('price') is None: continue
    c['price']=r['price'];c['currency']=r.get('currency');c['week']=r.get('week_pct');c['price_date']=r['price_date']
    if r.get('ytd_pct') is not None:
        c['ytd']=r['ytd_pct'];c['ytd_src']={'src':'Yahoo Finance (weekly data job)','url':'https://finance.yahoo.com/quote/'+c['q']['y'],'date':r['price_date']}
    n+=1
json.dump(e,open(p,'w'),ensure_ascii=False,indent=1)
print(f"applied market data {m['date']} to {n} companies")
