#!/usr/bin/env python3
"""Build the AI Infra Monitor site into docs/ from editions/*.json."""
import json,os,glob,shutil,sys,hashlib,re
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T=os.path.join(ROOT,'tools');DOCS=os.path.join(ROOT,'docs')
site=json.load(open(os.path.join(ROOT,'site.json')))
PREFIX=site['prefix']  # e.g. "/ai-infra-monitor/" ; "" for relative
files=sorted(glob.glob(os.path.join(ROOT,'editions','????-??-??.json')))
if not files: sys.exit('no editions')
eds=[json.load(open(f)) for f in files]
latest=eds[-1]
# --- validation ---
err=[]
def bil(o,where):
    if not (isinstance(o,dict) and o.get('en') and o.get('zh')): err.append('missing en/zh: '+where)
secids={s['id'] for s in latest['sectors']}
for s in latest['sectors']:
    bil(s['name'],s['id']+'.name');bil(s['summary'],s['id']+'.summary');bil(s['bottleneck'],s['id']+'.bottleneck')
    if s['trend'] not in ('Heating','Steady','Cooling'): err.append('bad trend '+s['id'])
for c in latest['companies']:
    if c['sector'] not in secids: err.append('bad sector '+c['t'])
    if c['stance'] not in ('Leader','Growing','Potential boom','Watch','Risk'): err.append('bad stance '+c['t'])
    if not c.get('q') and '(private)' not in c['name']: err.append('listed company without q (Yahoo/Google symbols): '+c['t'])
    bil(c['role'],c['t']+'.role');bil(c['fact'],c['t']+'.fact')
    if not c.get('fact_view') and not c.get('url'): err.append('fact without source: '+c['t'])
    if c.get('ytd') is not None and not (c.get('ytd_src') or {}).get('url'): err.append('ytd without source: '+c['t'])
for n in latest['news']:
    bil(n['title'],'news');bil(n['body'],'news')
    if not n.get('url'): err.append('news without url: '+n['title']['en'])
for k in ('headline','summary','edition'): bil(latest[k],k)
if err: sys.exit('VALIDATION FAILED:\n'+'\n'.join(err))
# --- history ---
hist={'editions':[],'scores':{}}
for e in eds:
    hist['editions'].append({'id':e['id'],'date':e['date'],'headline':e['headline'],'m':{s['id']:s['momentum'] for s in e['sectors']}})
    for c in e['companies']: hist['scores'].setdefault(c['t'],[]).append([e['date'],c['score']])
# --- weekly briefs: newest file per company; Intel Daily links ---
INTEL='https://yct4792-cpu.github.io/intel-daily/'
LINKED={t:INTEL+'co/'+t+'.html' for t in 'NVDA AMD GOOGL SPCX MSFT AVGO META ORCL MRVL CRWV AMZN TSM ASML SNDK MU ARM TSLA SNOW QCOM'.split()}
LINKED['INTC']=INTEL
briefs={}
bdir=os.path.join(DOCS,'data','briefs')
if os.path.isdir(bdir): shutil.rmtree(bdir)
os.makedirs(bdir,exist_ok=True)
for c in latest['companies']:
    fs=sorted(glob.glob(os.path.join(ROOT,'briefs',c['t'],'????-??-??.json')))
    if fs:
        b=json.load(open(fs[-1])); shutil.copy(fs[-1],os.path.join(bdir,c['t']+'.json'))
        briefs[c['t']]={'week_of':b.get('week_of'),'price':b.get('price'),'week':b.get('week_change_pct')}
latest=dict(latest,briefs=briefs,intel_links={t:u for t,u in LINKED.items() if any(c['t']==t for c in latest['companies'])})
# --- write site ---
os.makedirs(os.path.join(DOCS,'data','editions'),exist_ok=True)
for f,e in zip(files,eds): shutil.copy(f,os.path.join(DOCS,'data','editions',e['id']+'.json'))
json.dump(hist,open(os.path.join(DOCS,'data','history.json'),'w'),ensure_ascii=False)
json.dump(latest,open(os.path.join(DOCS,'data','latest.json'),'w'),ensure_ascii=False)
maps=open(os.path.join(T,'maps.json')).read()
html=open(os.path.join(T,'template.html')).read()
J=lambda o: json.dumps(o,ensure_ascii=False).replace('</','<\\/')
html=html.replace('/*__DATA__*/null',J(latest)).replace('/*__HIST__*/null',J(hist)).replace('/*__MAPS__*/null',maps).replace('/*__PREFIX__*/""',json.dumps(PREFIX))
assert '/*__' not in html, 'unfilled placeholder'
open(os.path.join(DOCS,'index.html'),'w').write(html)
ver=hashlib.sha1(html.encode()).hexdigest()[:10]
sw=open(os.path.join(T,'sw.js')).read().replace('__VER__',ver).replace('__PREFIX__',PREFIX)
open(os.path.join(DOCS,'sw.js'),'w').write(sw)
man={"name":"AI Infra Monitor","short_name":"AI Infra","start_url":PREFIX or ".","scope":PREFIX or ".","display":"standalone","background_color":"#0b1220","theme_color":"#0b1220",
 "icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]}
json.dump(man,open(os.path.join(DOCS,'manifest.json'),'w'))
for ic in ('icon-180.png','icon-192.png','icon-512.png'):
    shutil.copy(os.path.join(T,ic),os.path.join(DOCS,ic))
open(os.path.join(DOCS,'.nojekyll'),'w').write('')
# mirror to repo root too, so Pages works from "/" or "/docs"
for name in ('index.html','sw.js','manifest.json','icon-180.png','icon-192.png','icon-512.png','.nojekyll'):
    shutil.copy(os.path.join(DOCS,name),os.path.join(ROOT,name))
if os.path.isdir(os.path.join(ROOT,'data')): shutil.rmtree(os.path.join(ROOT,'data'))
shutil.copytree(os.path.join(DOCS,'data'),os.path.join(ROOT,'data'))
print(f"built {latest['id']}: {len(briefs)} briefs, {len(latest['intel_links'])} Intel Daily links, {len(latest['sectors'])} sectors, {len(latest['companies'])} companies, {len(latest['news'])} news, {len(latest['map'])} map points, {len(eds)} editions")
