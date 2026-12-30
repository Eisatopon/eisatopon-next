import json,urllib.request,time,os
from concurrent.futures import ThreadPoolExecutor as T
O='/tmp/claude-0/s/436192197584/scratchpad/q/feed4';os.makedirs(O,exist_ok=True);N=150
def g(s):
    f=f'{O}/{s:05d}.json'
    if os.path.exists(f):return len(json.load(open(f)))
    for k in range(4):
        try:
            r=urllib.request.Request(f'https://www.eisatopon.gr/feeds/posts/default?alt=json&max-results={N}&start-index={s}&orderby=published',headers={'User-Agent':'eisatopon-image-research/1.0'})
            d=json.load(urllib.request.urlopen(r,timeout=60))['feed'];E=[]
            for e in d.get('entry',[]):
                E.append(dict(id=e['id']['$t'].split('-')[-1],t=e['title']['$t'],u=next(l['href'] for l in e['link'] if l['rel']=='alternate'),p=e['published']['$t'],th=e.get('media$thumbnail',{}).get('url',''),l=[c['term'] for c in e.get('category',[])],c=e.get('content',{}).get('$t','')))
            json.dump(E,open(f,'w'),ensure_ascii=False);return len(E),int(d['openSearch$totalResults']['$t'])
        except Exception as x:time.sleep(2+2*k);err=str(x)
    return s,err
r=g(1);print(r)
tot=r[1] if isinstance(r,tuple) else 27000
with T(10) as t:R=list(t.map(g,range(1+N,tot+1,N)))
print(len(R),[x for x in R if isinstance(x,tuple) and isinstance(x[1],str)][:5],sum(len(json.load(open(f'{O}/{f}'))) for f in os.listdir(O)),tot)
# κενά: σελίδες που γύρισαν λιγότερες
for rnd in range(6):
    H={};
    for f in sorted(os.listdir(O)):H[int(f[:5])]=len(json.load(open(f'{O}/{f}')))
    ids=[];cov=set()
    for s,n in H.items():cov|=set(range(s,s+n))
    miss=sorted(set(range(1,tot+1))-cov)
    starts=[m for m in miss if m-1 not in set(miss)]
    print('λείπουν',len(miss),len(starts))
    if not miss:break
    N=60
    with T(10) as t:list(t.map(g,starts))
U={}
for f in os.listdir(O):
    for e in json.load(open(f'{O}/{f}')):U[e['id']]=e
print('μοναδικές',len(U));json.dump(list(U.values()),open('/tmp/claude-0/s/436192197584/scratchpad/q/all4.json','w'),ensure_ascii=False)
