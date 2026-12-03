from fractions import Fraction as F
import itertools
def th(x):
    x=x%360;return min(x,360-x)
sol=[F(8*k,11) for k in range(33)]
print('3 check',all(th(330*t)==th(165*t) for t in sol),len(sol))
# also scan rational grid to confirm no others: equality iff 165t or 495t multiple of 360
cnt=0
for n in range(0,24*1980):
    t=F(n,1980)
    if th(330*t)==th(165*t): cnt+=1
print('grid count',cnt)
# 4: 12 coins classic scheme verify
W=[((1,2,3,10),(4,5,6,11)),((1,2,7,11),(3,4,8,12)),((1,5,8,10),(2,6,9,12))]
# Dyson style non-adaptive: verify unique outcome per (coin,sign)
def out(w,c,s):
    L,R=w
    return s if c in L else (-s if c in R else 0)
sig={}
for c in range(1,13):
    for s in (1,-1):
        o=tuple(out(w,c,s) for w in W);sig.setdefault(o,[]).append((c,s))
print('4 distinct',len(sig),all(len(v)==1 for v in sig.values()))
# 7 sailors
def ok(n):
    for _ in range(5):
        if n%5!=1: return False
        n=(n-1)//5*4
    return n%5==1
print('7',next(n for n in range(1,10**6) if ok(n)))
# 11
print('11',[(a+b)*(a+b+1) for a,b in [(1,1),(8,2),(2,5),(3,18),(13,4),(11,17)]])
# 15
for R in range(1,200):
    divs=[d for d in (3,4,5,7,9) if R%d==0]
    if len(divs)>=4 and 300-R>100: print('15 R',R,divs, 'escaped peacocks', 3*(R//9)-R//5)
# 16
from math import comb
for tot in range(4,60):
    for b in range(4,tot+1):
        for w in range(1,tot-b+1):
            for u in range(1,tot-b-w+1):
                g=tot-b-w-u
                if g<1: continue
                e=[b*w*u*g,comb(b,2)*w*u,comb(b,3)*w,comb(b,4)]
                if len(set(e))==1: print('16',tot,b,w,u,g);break
            else: continue
            break
        else: continue
        break
    else: continue
    break
# 0.2 steaks 15 min, 0.3 parity white odd
print('6 sheep', sorted({(n*n)%100 for n in range(1,1000) if (n*n//10)%2==1}))
import random
random.seed(1)
def sig_ok(W):
    sig=set()
    for c in range(1,13):
        for s in (1,-1):
            o=tuple((s if c in L else (-s if c in R else 0)) for L,R in W)
            if o in sig or o==(0,0,0): return False
            sig.add(o)
    return True
found=None
for _ in range(200000):
    W=[]
    for i in range(3):
        p=random.sample(range(1,13),8);W.append((tuple(sorted(p[:4])),tuple(sorted(p[4:]))))
    if sig_ok(W): found=W;break
print('4 scheme',found)
