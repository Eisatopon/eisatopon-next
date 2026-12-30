import json,sys
from concurrent.futures import ThreadPoolExecutor
import bl
live="3764318828003734380 1726414059046960191 2354208346764974331 6045089997709551390 2071067001222274112 4435232954020511343 4070479300298183634 2828761122476212923 8792107242797081700 7209004350532214976 7663656939113890307 6878966641016025234 2888109782539426283 4277631924858286465 6435758427714218697 3270376990543013077 8581843568875442627".split()
dele=[('live',i) for i in live];dr=[]
for b in('ar5','ar6'):
    ns={};exec(open(f'batches/{b}/pending_full.py').read(),ns);o=open(f'batches/{b}/ids.txt').read().split()
    dele+=[(f'{b}#{k}',o[k]) for k in ns['SKIP']];dr+=[(f'{b}#{k}',o[k],v) for k,v in ns['DRAFT'].items()]
def g(i):
    try:
        p=bl.get(i);return dict(id=i,title=p['title'],status=p.get('status'),url=p.get('url'),labels=p.get('labels',[]))
    except Exception as e: return dict(id=i,err=str(e)[:100])
with ThreadPoolExecutor(8) as x:
    D=list(x.map(lambda t:dict(src=t[0],**g(t[1])),dele));R=list(x.map(lambda t:dict(src=t[0],why=t[2],**g(t[1])),dr))
json.dump(dict(delete=D,draft=R),open('batches/misc/ar56_dels.json','w'),ensure_ascii=False,indent=1)
print(len(D),len({d['id'] for d in D}),len(R))
for d in D+R: print(d['src'],d['id'],d.get('status'),d.get('title',d.get('err')),'!!ΠΝΕΥΜ' if 'Πνευματικοί Λόγοι' in d.get('labels',[]) else '')
