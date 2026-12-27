import json,glob,sys,time,os
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as T
A='/tmp/claude-0/s/436192197584/scratchpad/audit/'
P=json.load(open(A+'rev.json'))
deep={'Μαθηματικές Ολυμπιάδες','Μαθηματικοί διαγωνισμοί','Αριθμοί','Αριθμός π','Θεωρήματα','Παράδοξα','Πρώτοι αριθμοί','Πνευματικοί Λόγοι'}
seen={a['id'] for k in range(4) for a in json.load(open(A+f'sample/audit{k}.json'))}|set(json.load(open(A+'io/ids.json')))|set(json.load(open(A+'rd/index.json')))
for d in ('nfix','nfix_t','nfix_io'): seen|={f.split('/')[-1][:-5] for f in glob.glob(A+d+'/[0-9]*.json')}
R=[p for p in P if not deep&set(p.get('labels',[])) and p['id'] not in seen]
geo=[p['id'] for p in R if 'Γεωμετρία' in p['labels']]; gri=[p['id'] for p in R if 'Γρίφοι' in p['labels'] and 'Γεωμετρία' not in p['labels']]
print('geo',len(geo),'gri',len(gri),'both',sum({'Γεωμετρία','Γρίφοι'}<=set(p['labels']) for p in R))
f=A+'geo/live.json';L=json.load(open(f)) if os.path.exists(f) else {}
t0=time.time()
def one(i):
    if i in L or time.time()-t0>85: return
    try:
        p=bl.get(i);L[i]={k:p.get(k) for k in('id','title','content','url','published','labels','status')}
    except Exception as e:
        if '404' in str(e): L[i]={'id':i,'status':'GONE'}
        else: E.append(str(e)[:80])
E=[]
list(T(16).map(one,geo)); json.dump(L,open(f,'w'),ensure_ascii=False); json.dump([geo,gri],open(A+'geo/ids.json','w')); print(len(L),len(E),E[:1])
