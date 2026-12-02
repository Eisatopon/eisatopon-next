from fractions import Fraction as F
import sys,itertools
def ex(items):
    if len(items)==1: yield items[0];return
    for i in range(len(items)):
        for j in range(len(items)):
            if i==j: continue
            (a,ea),(b,eb)=items[i],items[j];rest=[items[k] for k in range(len(items)) if k not in (i,j)]
            ops=[(a+b,f'({ea}+{eb})'),(a-b,f'({ea}−{eb})'),(a*b,f'({ea}×{eb})')]+([(a/b,f'({ea}:{eb})')] if b else [])
            for o in ops: yield from ex(rest+[o])
for nums,t in (((2,3,4,14,20),304),((4,3,1,16,18),181)):
    best=None
    for r in range(len(nums),1,-1):
        for sub in itertools.combinations(nums,r):
            for v,e in ex([(F(n),str(n)) for n in sub]):
                if v==t and (best is None or len(e)<len(best[1])): best=(r,e)
        if best: break
    print(t,best)
