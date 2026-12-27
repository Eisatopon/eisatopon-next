# aito.py: μαζική διόρθωση «αυτόν τον πρόβλημα» → «αυτό το πρόβλημα» στους συνδέσμους «Ρώτα το AI» (αναστρέψιμη αντικατάσταση)
import json,time,sys,os
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor as T
import bl
A='/tmp/claude-0/s/436192197584/scratchpad/audit/';a,b=quote('αυτόν τον πρόβλημα'),quote('αυτό το πρόβλημα')
R={p['id']:p for p in json.load(open(A+'rev.json'))}
for f in('geo','gri'):R.update({k:v for k,v in json.load(open(A+f+'/live.json')).items() if v.get('content')})
ids=[i for i,p in R.items() if a in p['content']];os.makedirs('batches/aito',exist_ok=True);F='batches/aito/done.json';D=set(json.load(open(F))) if os.path.exists(F) else set();t0=time.time();S=int(sys.argv[1]);E=[]
def one(i):
    if i in D or time.time()-t0>S:return
    try:
        p=bl.get(i);c=p['content']
        if p['status']!='TRASHED' and 'TRASH' not in p['status'] and a in c:bl.patch(i,{'content':c.replace(a,b)})
        D.add(i)
    except Exception as e:
        if '404' in str(e):D.add(i)
        else:E.append((i,str(e)[:60]))
list(T(8).map(one,ids));json.dump(sorted(D),open(F,'w'));print(len(ids),'έγιναν',len(D),'σφάλματα',len(E),E[:2])
