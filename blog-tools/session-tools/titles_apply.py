# titles_apply.py <batch>: βάζει batches/<b>/new-titles.json, κρατά old-titles.json, ελέγχει URL/περιεχόμενο
import json,sys,time
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
b=sys.argv[1];D=f'batches/{b}/';R=json.load(open(D+'new-titles.json'));O=json.load(open(D+'old-titles.json'))
try: done=set(json.load(open(D+'done-titles.json')))
except Exception: done=set()
T0=time.time();LIM=float(sys.argv[2]) if len(sys.argv)>2 else 540
def f(i):
    for t in range(6):
        if time.time()-T0>LIM: return (i,'time')
        try:
            r=bl._req(bl.B+i+'?fields=title,url,status,labels','PATCH',{'title':R[i]})
            return (i,r['title'].strip()==R[i] and r['status']=='LIVE' and r['url'].split('/',3)[3]==O[i][1].split('/',3)[3])
        except Exception as e:
            s=str(e)
            if '429' in s or 'ateLimit' in s or 'uota' in s: time.sleep(8*(t+1));continue
            return (i,s[:150])
    return (i,'rate')
q=[i for i in R if i not in done];r=[]
with E(12) as x:
    for n,z in enumerate(x.map(f,q)):
        r.append(z)
        if z[1] is True: done.add(z[0])
json.dump(sorted(done),open(D+'done-titles.json','w'))
bad=[z for z in r if z[1] is not True];print('done',len(done),'of',len(R),'bad',len(bad),bad[:4])
