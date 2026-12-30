# keepchk.py <dels.json> <b1,b2…>: έξω οι ήδη διαγραμμένες· κάθε DUP έχει ζωντανό αντικαταστάτη;
import json,re,glob,sys
from concurrent.futures import ThreadPoolExecutor
import bl
S='/tmp/claude-0/s/436192197584/scratchpad/';f=sys.argv[1];B=sys.argv[2].split(',')
d=json.load(open(f));d['delete']=[r for r in d['delete'] if r.get('status')=='LIVE'];json.dump(d,open(f,'w'),ensure_ascii=False,indent=1);print(len(d['delete']),len(d['draft']))
D={r['id'] for r in d['delete']+d['draft']}
for x in('del98','del85'):D|=set(open(S+x+'.txt').read().split())
idx={f'ma{b}#{k}':i for b in range(1,11) for k,i in enumerate(open(f'batches/ma{b}/ids.txt').read().split())};ids=set()
for b in B:
  for g in glob.glob(S+f'{b}_rep_[ABCD].md'):
    t=open(g).read()
    for m in re.finditer(r'^## DUP(.*)\n((?:(?!## ).*\n?)*)',t,re.M):
        s=m[1]+' '+m[2];k=set(re.findall(r'\d{14,20}',s))|{idx[x] for x in re.findall(r'ma\d+#\d+',s) if x in idx};keep=k-D
        if not keep:print('NO KEEPER',g[-12:],s[:300])
        ids|=keep
    for x in set(re.findall(r'DELETE[^\n]{0,30}?(\d{15,20})',t))-D:print('εκτός λίστας',g[-12:],x)
def g(i):
    try:p=bl.get(i);return i,p.get('status'),p['title'][:50]
    except Exception as e:return i,str(e)[:40],''
with ThreadPoolExecutor(8) as x:r=list(x.map(g,ids))
print('keepers',len(r),[a for a in r if a[1]!='LIVE'])
