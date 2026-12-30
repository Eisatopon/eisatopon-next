"""afprep.py: ετικέτα «Μαθηματικά περιοδικά» → παρτίδες mp1–mp3 κατά χρονολογία, ευρετήριο."""
import json,re,html,os,bl
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/436192197584/scratchpad/';A=json.load(open(S+'q/all8.json'))
r=lambda p:'eis-meta' in p['c'] or 'eis-v2' in p['c']
X=[p for p in A if 'Μαθηματικά περιοδικά' in p['l'] and 'Πνευματικοί Λόγοι' not in p['l']];N=sorted((p for p in X if not r(p)),key=lambda p:p['p'])
t=lambda c:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',c))).strip()
with T(8) as x:G=list(x.map(lambda p:bl.get(p['id']),N))
n=len(G);ix=[]
for b in range(3):
    P=G[b*n//3:(b+1)*n//3];d=f'batches/mp{b+1}';os.makedirs(d,exist_ok=True);open(d+'/ids.txt','w').write('\n'.join(p['id'] for p in P)+'\n')
    for i,p in enumerate(P):
        json.dump(p,open(f"{d}/{p['id']}.json",'w'),ensure_ascii=False);ix.append(f"mp{b+1}#{i} {p['id']} {p['published'][:10]} {p['title']} [{len(t(p['content']))}] {t(p['content'])[:90]}")
    print(b+1,len(P),sum(len(t(p['content'])) for p in P))
ix+=['live-done '+p['id']+' '+p['t'] for p in X if r(p)]
open(S+'mp_index.txt','w').write('\n'.join(ix)+'\n');print(n,len(X))
