from fractions import Fraction as F
import functools
@functools.lru_cache(None)
def ex(k):
    if k==1: return {F(8):'8'}
    out={}
    for i in range(1,k):
        for a,sa in ex(i).items():
            for b,sb in ex(k-i).items():
                for v,s in ((a+b,f'{sa}+{sb}'),(a-b,f'{sa}-({sb})'),(a*b,f'({sa})*({sb})')):
                    out.setdefault(v,s)
                if b: out.setdefault(a/b,f'({sa})/({sb})')
    return out
E=ex(4)
for t in (10,15,56,65,80,120,192,520): print(t,E[F(t)], eval(E[F(t)]))
