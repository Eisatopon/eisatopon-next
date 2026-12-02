from fractions import Fraction as F
import itertools,math
from functools import lru_cache
def un(v,e,depth=1):
    out={v:e}
    for _ in range(depth):
        new={}
        for x,ex in out.items():
            if x>=0 and x.denominator==1:
                r=math.isqrt(int(x))
                if r*r==x: new.setdefault(F(r),f'√({ex})' if len(ex)>1 else f'√{ex}')
                if 3<=x<=8 : new.setdefault(F(math.factorial(int(x))),f'({ex})!' if len(ex)>1 else f'{ex}!')
        for k,vv in new.items(): out.setdefault(k,vv)
    return out
def leaves(n):
    base={4:{F(4):'4'},2:{F(44):'44'},3:{F(444):'444'}}[n]
    if n==4 or True: pass
    out={}
    for v,e in base.items(): out.update(un(v,e,2))
    if n==1: pass
    return out
L1={};L1.update(un(F(4),'4',2));L1[F(2,5)]='.4';L1[F(4,9)]='.4̅'
L2=un(F(44),'44',1);L2[F(22,5)]='4.4'
@lru_cache(None)
def E(n):
    R={}
    if n==1: R.update(L1)
    if n==2: R.update(L2)
    if n==3: R[F(444)]='444'
    for k in range(1,n):
        for a,ea in E(k).items():
            for b,eb in E(n-k).items():
                cands=[(a+b,f'({ea}+{eb})'),(a-b,f'({ea}−{eb})'),(a*b,f'{ea}·{eb}')]
                if b: cands.append((a/b,f'{ea}/{eb}'))
                if b.denominator==1 and 0<=b<=12 and abs(a)<=50 and a!=0: cands.append((a**int(b),f'{ea}^{eb}'))
                for v,e in cands:
                    if abs(v)<10**6 and v.denominator<1000:
                        for vv,ee in un(v,e,1).items(): R.setdefault(vv,ee)
    return R
R=E(4)
for t in (3,53,73): print(t,R.get(F(t)))
