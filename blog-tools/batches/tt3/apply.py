import json,sys,time
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
P={p['id']:p for p in json.load(open('/tmp/claude-0/s/436192197584/scratchpad/tn/posts.json'))};R=json.load(open('batches/tt3/new-titles.json'))
for t in range(3):
    try: bl.get(next(iter(R)));break
    except RuntimeError as e: print(str(e)[:20]);time.sleep(25)
def f(i):
    r=bl.patch(i,{'title':R[i]});return r['title'].strip()==R[i] and r['content']==P[i]['content'] and r['url']==P[i]['url'] and r['status']=='LIVE'
r=list(E(8).map(f,R));print('ok',sum(r),len(r))
