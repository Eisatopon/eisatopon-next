import itertools, sys
from functools import lru_cache
n=int(sys.argv[1]); depth=int(sys.argv[2])
cells=[(r,c) for r in range(n) for c in range(n)]
idx={c:i for i,c in enumerate(cells)}
W=[]
for r in range(n):
    for c in range(n):
        for d in range(1,n):
            if r+d<n and c+d<n:
                W.append(frozenset(idx[p] for p in [(r,c),(r+d,c),(r,c+d),(r+d,c+d)]))
Wb=[sum(1<<i for i in w) for w in W]
@lru_cache(None)
def maker_wins(blue,red,k):
    # maker to move, has k moves left
    if k==0: return False
    alive=[w for w in Wb if not (w&red)]
    for i in range(n*n):
        b=1<<i
        if (blue|red)&b: continue
        nb=blue|b
        if any((w&nb)==w for w in alive): return True
        if k==1: continue
        # breaker replies: must handle all
        ok=True
        for j in range(n*n):
            bj=1<<j
            if (nb|red)&bj: continue
            if not maker_wins(nb,red|bj,k-1): ok=False;break
        if ok: return True
    return False
print(n,depth,maker_wins(0,0,depth))
