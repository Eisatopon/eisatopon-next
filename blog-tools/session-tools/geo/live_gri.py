import json,sys,time,os
sys.path.insert(0,'.');import bl
from concurrent.futures import ThreadPoolExecutor as T
A='/tmp/claude-0/s/436192197584/scratchpad/audit/';ids=json.load(open(A+'geo/ids.json'))[1]
f=A+'gri/live.json';L=json.load(open(f)) if os.path.exists(f) else {};t0=time.time();E=[]
def one(i):
    if i in L or time.time()-t0>95: return
    try:
        p=bl.get(i);L[i]={k:p.get(k) for k in('id','title','content','url','published','labels','status','replies')}
    except Exception as e:
        if '404' in str(e): L[i]={'id':i,'status':'GONE'}
        else: E.append(str(e)[:80])
list(T(12).map(one,ids));json.dump(L,open(f,'w'),ensure_ascii=False);print(len(L),'από',len(ids),len(E),E[:1])
