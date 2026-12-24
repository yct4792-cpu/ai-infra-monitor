#!/usr/bin/env python3
"""Free weekly market data for AI Infra Monitor (runs on GitHub Actions, no Claude tokens).
For every listed company in the newest edition: last close, week %, 2026 YTD %, 52-week range (Yahoo Finance chart API)
and up to 8 headlines from the last 7 days (Google News RSS, Yahoo Finance search). Writes market/<date>.json and market/latest.json."""
import json, glob, os, time, datetime, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA={'User-Agent':'Mozilla/5.0 (compatible; ai-infra-monitor/1.0)'}
def get(u,tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25) as r: return r.read()
        except Exception as e:
            err=str(e); time.sleep(2+i*3)
    raise RuntimeError(err)
ed=json.load(open(sorted(glob.glob(os.path.join(ROOT,'editions','????-??-??.json')))[-1]))
now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
out={'date':now.strftime('%Y-%m-%d'),'generated_utc':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'),'source':'Yahoo Finance chart API, Google News RSS, Yahoo Finance search','companies':{}}
ok=0
for c in ed['companies']:
    q=c.get('q')
    if not q: continue
    t=c['t'];y=q['y'];row={'name':c['name'],'sector':c['sector'],'yahoo':y}
    try:
        r=json.loads(get(f'https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(y)}?range=1y&interval=1d'))['chart']['result'][0]
        ts=r['timestamp'];cl=r['indicators']['quote'][0]['close'];pts=[(a,b) for a,b in zip(ts,cl) if b]
        last_t,last=pts[-1];yr=datetime.datetime.utcfromtimestamp(last_t).year
        prev=[b for a,b in pts if datetime.datetime.utcfromtimestamp(a).year<yr]
        row.update(price=round(last,2),price_date=datetime.datetime.utcfromtimestamp(last_t).strftime('%Y-%m-%d'),currency=r['meta'].get('currency'),
          week_pct=round((last/pts[-6][1]-1)*100,1) if len(pts)>6 else None,
          ytd_pct=round((last/prev[-1]-1)*100,1) if prev else None,
          low_52w=round(min(b for a,b in pts),2),high_52w=round(max(b for a,b in pts),2))
        ok+=1
    except Exception as e: row['price_error']=str(e)[:120]
    news=[];seen=set()
    try:
        qs=urllib.parse.quote(f'"{c["name"].replace(" (private)","")}" stock when:7d')
        for it in ET.fromstring(get(f'https://news.google.com/rss/search?q={qs}&hl=en-US&gl=US&ceid=US:en')).findall('.//item')[:8]:
            ti=(it.findtext('title') or '').strip();src=it.findtext('source') or ''
            if ti and ti not in seen:
                seen.add(ti);d=it.findtext('pubDate')
                news.append({'title':ti,'source':src,'url':it.findtext('link'),'date':parsedate_to_datetime(d).strftime('%Y-%m-%d') if d else None,'via':'Google News'})
    except Exception as e: row['gnews_error']=str(e)[:120]
    try:
        for n in json.loads(get(f'https://query2.finance.yahoo.com/v1/finance/search?q={urllib.parse.quote(y)}&newsCount=6&quotesCount=0')).get('news',[]):
            if n.get('title') and n['title'] not in seen and n.get('link'):
                seen.add(n['title']);news.append({'title':n['title'],'source':n.get('publisher',''),'url':n['link'],'date':datetime.datetime.utcfromtimestamp(n.get('providerPublishTime',0)).strftime('%Y-%m-%d'),'via':'Yahoo Finance'})
    except Exception as e: row['ynews_error']=str(e)[:120]
    row['news']=news[:10]
    row['attention']=round(abs(row.get('week_pct') or 0)+0.4*min(len(news),10),1)
    out['companies'][t]=row
    time.sleep(0.6)
rank=sorted(out['companies'],key=lambda t:-out['companies'][t]['attention'])
out['rank']=rank;out['prices_ok']=ok;out['listed']=len(out['companies'])
os.makedirs(os.path.join(ROOT,'market'),exist_ok=True)
for name in (out['date']+'.json','latest.json'):
    json.dump(out,open(os.path.join(ROOT,'market',name),'w'),ensure_ascii=False,indent=1)
print(f"market data {out['date']}: prices {ok}/{len(out['companies'])}, top movers {rank[:8]}")
