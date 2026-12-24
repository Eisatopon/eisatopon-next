import json,sys,time
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
P={p['id']:p for p in json.load(open('/tmp/claude-0/s/436192197584/scratchpad/tt/posts.json'))}
R=json.load(open('batches/tt2/new-titles.json'));done=set()
try: done=set(json.load(open('batches/tt2/done.json')))
except Exception: pass
def f(i):
    p=P[i]
    for t in range(6):
        try:
            r=bl.patch(i,{'title':R[i]});return (i,r['title'].strip()==R[i] and r['url']==p['url'] and r['content']==p['content'] and r['status']=='LIVE')
        except Exception as e:
            s=str(e)
            if '429' in s or 'ateLimit' in s or 'uota' in s: time.sleep(10*(t+1));continue
            return (i,s[:150])
    return (i,'rate')
q=[i for i in R if i not in done];r=[]
with E(12) as x:
    for n,z in enumerate(x.map(f,q)):
        r.append(z)
        if z[1] is True: done.add(z[0])
        if n%200==0: json.dump(sorted(done),open('batches/tt2/done.json','w'));print(n,flush=True)
json.dump(sorted(done),open('batches/tt2/done.json','w'))
b=[z for z in r if z[1] is not True];print('done',len(done),'bad',len(b),b[:6])
