import json,re,html,os,sys,time,base64,urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor as T
G='/tmp/claude-0/s/436192197584/scratchpad/audit/geo/';L=json.load(open(G+'live.json'))
def tx(p):
    c=re.sub(r'<(script|style|annotation).*?</\1>|<!--.*?-->','',p['content'],flags=re.S);c=re.sub(r'<div class="eis-meta.*','',c,flags=re.S)
    c=re.sub(r'<img[^>]*>',' [ΕΙΚΟΝΑ] ',c);c=re.sub(r'<sup>(.*?)</sup>',r'^(\1)',c,flags=re.S);c=re.sub(r'<sub>(.*?)</sub>',r'_(\1)',c,flags=re.S)
    return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',c))).strip()
R=[p for p in L.values() if p['status']=='LIVE'];print(Counter(p['status'] for p in L.values()))
R.sort(key=lambda p:p['published'])
idx=[];k=0;size=0;f=None;pk=[]
for p in R:
    t=tx(p)
    if f is None or size>150000 or cnt>=230:
        if f:f.close();k+=1
        f=open(G+f'pack{k}.txt','w');size=0;cnt=0
    d=html.unescape((re.findall(r'data-desc="([^"]*)"',p['content']) or [''])[0])
    al=[html.unescape(a) for a in re.findall(r'<img[^>]*?alt="([^"]*)"',p['content'])]
    s=f"#{len(idx)} {p['title'].strip()}\n  META: {d}\n  ALT: {' | '.join(al)[:400]}\n  {t[:6000]}\n";f.write(s);size+=len(s);cnt+=1;idx.append(p['id']);pk.append(k)
f.close();json.dump(idx,open(G+'index.json','w'));json.dump(pk,open(G+'pk.json','w'));print(len(idx),'packs',k+1,Counter(pk))
os.makedirs(G+'im',exist_ok=True)
t0=time.time();bad=[]
def dl(x):
    n,j,u=x;o=f'{G}im/{n}_{j}'
    if os.path.exists(o) or time.time()-t0>75: return
    try:
        if u.startswith('data:'): b=base64.b64decode(u.split(',',1)[1])
        else:
            if 'blogger.googleusercontent' in u or 'bp.blogspot' in u: u=re.sub(r'/(s|w)\d+(-[a-z0-9-]+)?/(?=[^/]*$)','/s460/',u)
            if u.startswith('//'):u='https:'+u
            b=urllib.request.urlopen(urllib.request.Request(html.unescape(u),headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=20).read()
        open(o,'wb').write(b)
    except Exception as e: bad.append((n,j,u[:100],str(e)[:50]))
X=[(n,j,u) for n,i in enumerate(idx) for j,u in enumerate(re.findall(r'<img[^>]*?src="([^"]+)"',L[i]['content'])[:3])]
list(T(48).map(dl,X));json.dump(bad,open(G+'bad.json','w'),ensure_ascii=False);print('imgs',len(X),'got',len(os.listdir(G+'im')),'bad',len(bad),bad[:4])
