import sys,json,re,html,time,urllib.request,os
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as E
D='/tmp/claude-0/s/436192197584/scratchpad/tt/'
C=['Πυθαγόρειο θεώρημα','Άλγεβρα','Θεωρία Αριθμών','Ανάλυση','Συνδυαστική','Ολοκλήρωμα','Πιθανότητες','Ανισότητα','Γεωμετρία']
L=json.load(open(D+'../livet.json'));Q=[]
for c in C: Q+=[p for p in L if p.get('title') and re.match(r'^\W*'+c+r'\s*:',p['title']) and 'Πνευματικοί Λόγοι' not in p.get('labels',[])]
def g(p):
    for t in range(6):
        try: return bl.get(p['id'])
        except RuntimeError as e:
            if '429' in str(e) or 'ateLimit' in str(e) or '403' in str(e): time.sleep(6*(t+1));continue
            print(p['id'],str(e)[:150]);return None
P=[x for x in E(10).map(g,Q) if x and x.get('status')=='LIVE']
json.dump(P,open(D+'posts.json','w'),ensure_ascii=False)
json.dump({p['id']:p['title'] for p in P},open('batches/tt2/old-titles.json','w'),ensure_ascii=False,indent=0)
print(len(Q),len(P))
