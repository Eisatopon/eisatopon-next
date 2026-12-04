# Μισθός βασιλιά: n άτομα (βασιλιάς + n-1 ψηφοφόροι), σύνολο n, αρχικά όλοι 1.
# Σχέδιο περνά αν #αυξήσεις > #μειώσεις στους ψηφοφόρους. BFS σε καταστάσεις (βασιλιάς, ταξινομημένοι μισθοί πολιτών).
import sys
from itertools import product
from collections import deque
def comps(total,parts):
    if parts==0:
        if total==0: yield ()
        return
    for i in range(total+1):
        for r in comps(total-i,parts-1): yield (i,)+r
def solve(n):
    m=n-1
    start=(1,tuple([1]*m)); seen={start}; q=deque([start]); best=1
    allv={T:list(comps(T,m)) for T in range(n+1)}
    while q:
        k,cit=q.popleft(); best=max(best,k)
        for k2 in range(n+1):
            for v in allv[n-k2]:
                y=sum(1 for a,b in zip(cit,v) if b>a); no=sum(1 for a,b in zip(cit,v) if b<a)
                if y>no:
                    s=(k2,tuple(sorted(v)))
                    if s not in seen: seen.add(s); q.append(s)
    return best
for n in range(3,int(sys.argv[1])+1) if len(sys.argv)>1 else []: print(n,solve(n),flush=True)
# Κατασκευή για 66: διπλασιαστική συγκέντρωση, κάθε σχέδιο ελέγχεται
def plan66():
    king=1; cit=[1]*65; steps=0
    def apply(new_king,new):
        nonlocal king,cit,steps
        y=sum(b>a for a,b in zip(cit,new)); no=sum(b<a for a,b in zip(cit,new))
        assert y>no and new_king+sum(new)==66 and min(new)>=0
        king,cit=new_king,new; steps+=1
    while True:
        H=[i for i in range(65) if cit[i]>0]
        if len(H)<=2: break
        H.sort(key=lambda i:cit[i]); L=(len(H)-1)//2
        losers,gainers=H[:L],H[L:]
        pool=king+sum(cit[i] for i in losers)
        new=cit[:]
        for i in losers: new[i]=0
        for i in gainers: new[i]+=1
        pool-=len(gainers); assert pool>=0
        apply(pool,new)
    H=[i for i in range(65) if cit[i]>0]; Z=[i for i in range(65) if cit[i]==0][:3]
    new=cit[:]
    for i in H: new[i]=0
    for i in Z: new[i]=1
    apply(66-3,new)
    return king,steps
print('66 ->',plan66())
