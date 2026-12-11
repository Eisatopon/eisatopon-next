import json,re,urllib.request,hashlib,concurrent.futures as cf,os
A=json.load(open('label_now.json'));M={}
for p in A:
  for d in set(re.findall(r'(?:drive\.google\.com/(?:file/d/|open\?id=|uc\?(?:export=\w+&(?:amp;)?)?id=)|docs\.google\.com/\w+/d/)([\w-]{20,})',p['content'])): M.setdefault(d,[]).append(p['id'])
C=json.load(open('md5all.json')) if os.path.exists('md5all.json') else {}
def h(d):
  if d in C and not C[d].startswith('ERR'): return C[d]
  try:
    r=urllib.request.urlopen(urllib.request.Request(f'https://drive.google.com/uc?export=download&id={d}',headers={'User-Agent':'eisatopon-image-research/1.0'}),timeout=180)
    ct=r.headers.get('Content-Type','');m=hashlib.md5();n=0
    while True:
      b=r.read(1<<20)
      if not b:break
      m.update(b);n+=len(b)
    if 'html' in ct: return 'HTML'
    return m.hexdigest()+f':{n}'
  except Exception as e: return 'ERR '+str(getattr(e,'code',e))[:30]
with cf.ThreadPoolExecutor(8) as ex: R=dict(zip(M,ex.map(h,M)))
json.dump(R,open('md5all.json','w'))
from collections import Counter,defaultdict
print(Counter('ok' if ':' in v else v[:8] for v in R.values()))
G=defaultdict(list)
for d,v in R.items():
  if ':' in v: G[v].append(d)
by={p['id']:p for p in A};out=[]
for v,ds in G.items():
  posts={pid for d in ds for pid in M[d]}
  if len(posts)>1: out.append(sorted([(by[x]['published'][:10],by[x]['url'],by[x]['title'][:60]) for x in posts]))
json.dump(out,open('md5dups.json','w'),ensure_ascii=False,indent=0);print('dup groups',len(out))
