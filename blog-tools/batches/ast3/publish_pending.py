import json,sys,re
sys.path.insert(0,'.');import bl
b='ast3';d=f'batches/{b}/'
ids=open(d+'ids.txt').read().split()
N=json.load(open(d+'new-content.json'))
exec(open('batches/ast3/pending_dels.py').read())
urls=[];bad=[]
dr=json.load(open('review/drafted.json'))
for k,r in DRAFT.items():
  p=ids[k];j=bl.get(p);json.dump(j,open(d+f'draft{k}-backup.json','w'),ensure_ascii=False)
  bl.revert(p);dr.append([f'ast3#{k} '+r,p,j['title'],'DRAFT 2026-12-24']);print('draft',k,bl.get(p).get('status'))
json.dump(dr,open('review/drafted.json','w'),ensure_ascii=False,indent=0)
from concurrent.futures import ThreadPoolExecutor as T
def one(x):
  k,p=x
  if p not in N: return
  c=N[p]['content'];t=N[p]['title']
  c=re.sub(r'^\s*<div class="separator" style="clear: both;"><div class="separator"','<div><div class="separator"',c)
  c=c.replace('<div class="separator" style="clear: both;"><div class="separator"','<div><div class="separator"')
  for a in range(3):
    try:
      g=bl.get(p)
      if g['title']!=t or g['content']!=c: bl.patch(p,{'title':t,'content':c});g=bl.get(p)
      return k,g['url'],g['title']!=t or len(g['content'])<0.9*len(c)
    except Exception as e:
      if '401' in str(e): raise
      import time;time.sleep(3+4*a)
  return k,None,True
R=[r for r in T(5).map(one,enumerate(ids)) if r]
urls=[r[1] for r in R if r[1]];bad=[r[0] for r in R if r[2]]
json.dump(urls,open(d+'urls.json','w'),ensure_ascii=False)
print('published',len(urls),'bad',bad)
a=[f'{ids[k]}:{b}#{k} {r}' for k,r in DELS.items()]+[f'{p}:{r}' for p,r in EXTDEL.items()]
open('batches/ast3/del.args','w').write('\0'.join(a))
