import json,sys,time
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
P=json.load(open('/tmp/claude-0/s/436192197584/scratchpad/dt.json'))
R={int(a):b for a,b in(l.rstrip('\n').split('|',1) for l in open('batches/tt1/titles.txt'))}
assert len(R)==len(P)==174
def f(k):
    p=P[k]
    for t in range(4):
        try:
            r=bl.patch(p['id'],{'title':R[k]});return (k,r['title']==R[k] and r['url']==p['url'] and r['content']==p['content'] and r['status']=='LIVE')
        except RuntimeError as e:
            if '429' in str(e) or 'ateLimit' in str(e): time.sleep(8*(t+1));continue
            return (k,str(e)[:120])
    return (k,'rate')
r=list(E(4).map(f,range(174)));print('ok',sum(x[1] is True for x in r),[x for x in r if x[1] is not True][:8])
