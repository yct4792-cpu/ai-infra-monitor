# Test which free data sources answer from a GitHub Actions runner. Prints only, writes nothing.
import json, urllib.request, xml.etree.ElementTree as ET
UA={'User-Agent':'Mozilla/5.0 (compatible; ai-infra-monitor-test)'}
def get(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20) as r: return r.status, r.read()
    except Exception as e: return 'ERR', str(e).encode()[:200]
for t in ['VRT','GEV','000660.KS','8035.T','EL.PA']:
    s,b=get(f'https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=ytd&interval=1d')
    try:
        r=json.loads(b)['chart']['result'][0];c=[x for x in r['indicators']['quote'][0]['close'] if x];m=r['meta']
        print('YAHOO',t,s,'last',round(c[-1],2),'ytd%',round((c[-1]/c[0]-1)*100,1),'week%',round((c[-1]/c[-6]-1)*100,1) if len(c)>6 else None,m.get('currency'))
    except Exception as e: print('YAHOO',t,s,'fail',b[:120])
s,b=get('https://query2.finance.yahoo.com/v1/finance/search?q=Vertiv&newsCount=5&quotesCount=0')
try: print('YAHOO-NEWS',s,[n['title'][:60] for n in json.loads(b)['news']][:3])
except Exception: print('YAHOO-NEWS',s,b[:120])
s,b=get('https://news.google.com/rss/search?q=Vertiv+stock+when:7d&hl=en-US&gl=US&ceid=US:en')
try: items=ET.fromstring(b).findall('.//item');print('GNEWS',s,len(items),[i.findtext('title')[:60] for i in items[:3]])
except Exception: print('GNEWS',s,b[:120])
s,b=get('https://www.sec.gov/files/company_tickers.json')
print('SEC',s,len(b))
s,b=get('https://api.nasdaq.com/api/analyst/VRT/earnings-date')
print('NASDAQ-EARN',s,b[:160])
