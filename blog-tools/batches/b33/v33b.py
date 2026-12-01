from fractions import Fraction as F
from functools import lru_cache
import itertools
def comb(A,B):
    out={}
    for a,ea in A.items():
        for b,eb in B.items():
            cand=[(a+b,f'({ea}+{eb})'),(a-b,f'({ea}-{eb})'),(b-a,f'({eb}-{ea})'),(a*b,f'({ea}·{eb})')]
            if b!=0: cand.append((a/b,f'({ea}/{eb})'))
            if a!=0: cand.append((b/a,f'({eb}/{ea})'))
            for x,y,ex,ey in ((a,b,ea,eb),(b,a,eb,ea)):
                if y.denominator==1 and abs(y)<=12 and x!=0 and abs(x)<=50:
                    if y>=0 or True:
                        try: cand.append((x**int(y),f'({ex})^({ey})'))
                        except ZeroDivisionError: pass
            for v,e in cand:
                if abs(v.numerator)<10**7 and v.denominator<10**4 and v not in out: out[v]=e
    return out
@lru_cache(None)
def S(ms):
    if len(ms)==1: return {F(ms[0]):str(ms[0])}
    res={}
    n=len(ms);idx=range(n)
    for r in range(1,n):
        for c in itertools.combinations(idx,r):
            a=tuple(sorted(ms[i] for i in c));b=tuple(sorted(ms[i] for i in idx if i not in c))
            for v,e in comb(S(a),S(b)).items(): res.setdefault(v,e)
    return res
R=S((2,2,3,3))
miss=[n for n in range(37) if F(n) not in R]
print('missing with all four:',miss)
for n in range(37):
    if F(n) in R: print(n,R[F(n)])
