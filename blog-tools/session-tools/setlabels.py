# setlabels.py <batch> [--go]: διαβάζει «## LABELS» από τις αναφορές (scratchpad/<batch>_rep_?.md) και βάζει ετικέτες στις αναρτήσεις που δεν έχουν καμία
import sys,re,json,glob
sys.path.insert(0,'.');import bl
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/436192197584/scratchpad/';b=sys.argv[1];go='--go' in sys.argv
OK={l for l,n in json.load(open(S+'q/labels.json'))}-{'Πνευματικοί Λόγοι'};o=open(f'batches/{b}/ids.txt').read().split();N=json.load(open(f'batches/{b}/new-content.json'));M={};bad=[]
for f in glob.glob(S+b+'_rep_[ABCD].md'):
    for sec in re.findall(r'^## LABELS[^\n]*\n(.*?)(?=^## |\Z)',open(f).read(),re.M|re.S):
        for k,v in re.findall(r'^- #?(\d+): *(.+)$',sec,re.M):
            L=[x.strip(' `«»') for x in v.split('|')];w=[x for x in L if x not in OK]
            if w:bad.append((k,w))
            M[int(k)]=[x for x in L if x in OK][:3]
print(b,'με ετικέτες',len(M),'άγνωστες',bad,'χωρίς',[k for k,i in enumerate(o) if i in N and not M.get(k)])
def one(k):
    i=o[k]
    if i not in N or not M[k]:return
    p=bl.get(i)
    if p.get('labels'):return k,'είχε',p['labels']
    bl.patch(i,{'labels':M[k]});q=bl.get(i).get('labels',[])
    if set(q)!=set(M[k]):return k,'ΔΙΑΦΟΡΑ',q
if go:
    with T(5) as t:print([r for r in t.map(one,sorted(M)) if r])
