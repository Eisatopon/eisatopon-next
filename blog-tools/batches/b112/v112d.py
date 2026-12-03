from fractions import Fraction as F
from functools import lru_cache
import itertools
def winprob(A,B,orderA,orderB,transfer):
    # fixed orders: current fighters a=A[orderA[i]] etc. strengths can change with transfer
    @lru_cache(None)
    def p(i,j,sa,sb):
        if i==len(A): return F(0)
        if j==len(B): return F(1)
        a=sa if sa is not None else A[orderA[i]]
        b=sb if sb is not None else B[orderB[j]]
        pa=F(a,1)/(a+b)
        if transfer: return pa*p(i,j+1,a+b,None)+(1-pa)*p(i+1,j,None,a+b)
        return pa*p(i,j+1,a,None)+(1-pa)*p(i+1,j,None,b)
    return p(0,0,None,None)
A=[1,3];B=[2,5]
for tr in (True,False):
    res=set()
    for oa in itertools.permutations(range(2)):
        for ob in itertools.permutations(range(2)):
            r=winprob(A,B,oa,ob,tr);res.add(r);print(tr,oa,ob,r)
    print('transfer',tr,'distinct',len(res))
A=[1,4,7];B=[2,3,5,6]
for tr in (True,False):
    res=set()
    for oa in itertools.permutations(range(3)):
        for ob in itertools.permutations(range(4)):
            res.add(winprob(A,B,oa,ob,tr))
    print('3v4 transfer',tr,'distinct',len(res),sorted(res)[:2])
# adaptive: A's coach picks fighter minimizing/maximizing at each state (no transfer)
from functools import lru_cache
@lru_cache(None)
def best(a,b,mode):
    # a,b tuples of alive strengths; both pick; mode max/min for A
    if not a: return F(0)
    if not b: return F(1)
    vals=[]
    for i in range(len(a)):
        for j in range(len(b)):
            pa=F(a[i],a[i]+b[j])
            vals.append(pa*best(a,b[:j]+b[j+1:],mode)+(1-pa)*best(a[:i]+a[i+1:],b,mode))
    return max(vals) if mode else min(vals)
print('adaptive no-transfer max/min',best((1,4,7),(2,3,5,6),True),best((1,4,7),(2,3,5,6),False))
