# content_apply.py <batch>: batches/<b>/new.json.gz {id:content}, backup.json.gz {id:content}. Γράφει μόνο αν το ζωντανό = αντίγραφο.
import json,sys,time,gzip
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
b=sys.argv[1];D=f'batches/{b}/';N=json.load(gzip.open(D+'new.json.gz'));O=json.load(gzip.open(D+'backup.json.gz'))
try: done=set(json.load(open(D+'done.json')))
except Exception: done=set()
T0=time.time();LIM=float(sys.argv[2]) if len(sys.argv)>2 else 540
def f(i):
    for t in range(6):
        if time.time()-T0>LIM: return i,'time'
        try:
            p=bl._req(bl.B+i+'?view=ADMIN&fields=content,status,url')
            if p['content']==N[i]: return i,True
            if p['content']!=O[i]: return i,'live differs'
            r=bl._req(bl.B+i+'?fields=content,status,url','PATCH',{'content':N[i]})
            return i,r['content']==N[i] and r['status']==p['status'] and r['url']==p['url']
        except Exception as e:
            s=str(e)
            if '429' in s or 'ateLimit' in s or 'uota' in s: time.sleep(8*(t+1));continue
            return i,s[:120]
    return i,'rate'
r=list(E(8).map(f,[i for i in N if i not in done]))
done|={i for i,z in r if z is True};json.dump(sorted(done),open(D+'done.json','w'))
bad=[z for z in r if z[1] is not True];print('done',len(done),'of',len(N),'bad',len(bad),bad[:6]);json.dump(bad,open(D+'bad.json','w'))
