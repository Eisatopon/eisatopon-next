import json,sys,time
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
N=json.load(open('batches/fx1/new.json'));PL=json.load(open('batches/fx1/plan.json'))
PP={p['id']:p for p in json.load(open('/tmp/claude-0/s/436192197584/scratchpad/tt/posts.json'))}
LAB={2269:['Άλγεβρα'],2272:['Μαθηματικοί διαγωνισμοί','Συνδυαστική'],2327:['Άλγεβρα','Εξισώσεις','Μαθηματικοί διαγωνισμοί']}
ids=list(PP)
def f(i):
    v=N[i];p=bl.get(i)
    if p['content']!=PP[i]['content']: return (i,'changed since')
    d={'content':v['content'],'title':v['title']}
    if v['k'] in LAB: d['labels']=LAB[v['k']]
    r=bl.patch(i,d);return (i,r['title'].strip()==v['title'].strip() and r['status']=='LIVE' and len(r['content'])>50)
r=[];print('updated',sum(x[1] is True for x in r),[x for x in r if x[1] is not True])
i=ids[2272]
if i not in N: bl.patch(i,{'labels':LAB[2272]})
D=json.load(open('review/drafted.json'));have={(x[1] if isinstance(x,list) else x.get('id')) for x in D}
for i,(k,w) in PL['draft'].items():
    json.dump(PP[i],open(f'batches/fx1/{i}.json','w'),ensure_ascii=False)
    q=bl.revert(i);print('draft',k,q.get('status'))
    if i not in have: D.append([f'fx1#{k}',i,PP[i]['title'],'DRAFT'])
json.dump(D,open('review/drafted.json','w'),ensure_ascii=False,indent=0)
open('batches/fx1/del.args','w').write('\0'.join(f'{i}:{w}' for i,(k,w) in PL['del'].items())+'\0')
