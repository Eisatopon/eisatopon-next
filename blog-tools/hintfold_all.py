import json,sys,os
sys.path.insert(0,'.'); sys.path.insert(0,'/home/user/eisatopon-next/blog-tools')
import bl
from hintfold import fold
from aifix_all import listall
mode=sys.argv[1]
posts=listall(); todo=[];skip=[]
for p in posts:
    if 'Πνευματικοί Λόγοι' in (p.get('labels') or []): continue
    c=p['content']
    if '💡 Υπόδειξη</b>' not in c: continue
    n,ok=fold(c)
    if not ok: skip.append(p['id']); continue
    todo.append((p,n))
print('live',len(posts),'to fold',len(todo),'skipped',len(skip),skip[:10],flush=True)
if mode=='apply':
    bk='/home/user/work/hintfold-backup'; os.makedirs(bk,exist_ok=True); done=0
    for p,n in todo:
        f=f'{bk}/{p["id"]}.json'
        if not os.path.exists(f): json.dump(p,open(f,'w'),ensure_ascii=False)
        r=bl.patch(p['id'],dict(content=n)); assert r.get('status')=='LIVE',p['id']; done+=1
        if done%100==0: print('patched',done,flush=True)
    print('patched total',done)
