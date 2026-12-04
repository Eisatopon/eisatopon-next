import itertools,sys
from collections import deque
def parts(T,n):  # sorted citizen tuples (multiset) with sum<=T
    def rec(rem,k,mx):
        if k==0: yield (); return
        for x in range(min(rem,mx),-1,-1):
            for r in rec(rem-x,k-1,x): yield (x,)+r
    return rec
def solve(n):
    T=n+1
    start=(1,)*n
    seen={start}; q=deque([start]); best=1
    # all target multisets
    targets=[]
    def rec(rem,k,mx,acc):
        if k==0: targets.append(tuple(acc)); return
        for x in range(min(rem,mx),-1,-1): rec(rem-x,k-1,x,acc+[x])
    rec(T,n,T,[])
    while q:
        s=q.popleft(); best=max(best,T-sum(s))
        for t in targets:
            if t in seen: continue
            # exists assignment (permutation) with ups>downs: maximize ups-downs via matching -> brute for small n
            ok=False
            for p in set(itertools.permutations(t)):
                d=sum((a>b)-(a<b) for a,b in zip(p,s))
                if d>0: ok=True;break
            if ok: seen.add(t); q.append(t)
    return best
for n in range(2,int(sys.argv[1])+1): print(n,solve(n),flush=True)
