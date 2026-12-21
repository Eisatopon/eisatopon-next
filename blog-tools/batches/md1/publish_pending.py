import json,sys,re
sys.path.insert(0,'.');import bl
b='md1';d=f'batches/{b}/'
ids=open(d+'ids.txt').read().split()
N=json.load(open(d+'new-content.json'))
exec(open('batches/md1/pending_dels.py').read())
urls=[];bad=[]
dr=json.load(open('review/drafted.json'))
for k,r in DRAFT.items():
  p=ids[k];j=bl.get(p);json.dump(j,open(d+f'draft{k}-backup.json','w'),ensure_ascii=False)
  bl.revert(p);dr.append([f'md1#{k} '+r,p,j['title'],'DRAFT 2026-12-21']);print('draft',k,bl.get(p).get('status'))
json.dump(dr,open('review/drafted.json','w'),ensure_ascii=False,indent=0)
for k,p in enumerate(ids):
  if k in DELS or k in DRAFT or p not in N: continue
  c=N[p]['content'];t=N[p]['title']
  c=re.sub(r'^\s*<div class="separator" style="clear: both;"><div class="separator"','<div><div class="separator"',c)
  c=c.replace('<div class="separator" style="clear: both;"><div class="separator"','<div><div class="separator"')
  body={'title':t,'content':c}
  if k==18:
    L=bl.get(p).get('labels',[]);body['labels']=L+[x for x in ['Γρίφοι','Συνδυαστική'] if x not in L]
  r=bl.patch(p,body)
  g=bl.get(p)
  if g['title']!=t or len(g['content'])<0.9*len(c): bad.append(k)
  urls.append(g['url'])
json.dump(urls,open(d+'urls.json','w'),ensure_ascii=False)
print('published',len(urls),'bad',bad)
a=[f'{ids[k]}:{b}#{k} {r}' for k,r in DELS.items()]+[f'{p}:{r}' for p,r in EXTDEL.items()]
open('batches/md1/del.args','w').write('\0'.join(a))
