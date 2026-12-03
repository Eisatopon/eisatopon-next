import itertools, math, random
from fractions import Fraction as F
T=F(1970,100)*5
print('choc',T,(T-6)/5,(T+F(13,2))/5,T-2*(T-6)/5-2*(T+F(13,2))/5)
rot={'0':'0','1':'1','2':'2','5':'5','6':'9','8':'8','9':'6'}
print('calc',sum(1 for n in range(100,1000) if all(c in rot for c in str(n)) and rot[str(n)[-1]]!='0'))
r=2; print('strap',(25-2*r)/2)
# rope: minimize height: point P=(x,y) with dist to (0,150)+(80,120)=100, minimize y
best=min((y,x) for x in [i/1000 for i in range(0,80001)] for y in [None] if False) if False else None
lo=0
def ymin(x):
    # find smallest y with d1+d2=100 (d decreasing in y below tops)
    a,b=0,120
    f=lambda y: math.hypot(x,150-y)+math.hypot(80-x,120-y)-100
    if f(b)>0: return None
    for _ in range(100):
        m=(a+b)/2
        if f(m)>0: a=m
        else: b=m
    return b
print('rope',min(ymin(i/100) for i in range(0,8001) if ymin(i/100) is not None))
# 8 coins
N=200
def hh(n):
    # P(first HH at toss n)
    from functools import lru_cache
    return None
# DP distributions
def dist(pat):
    p=[F(0)]*(N+1); states={'':F(1)}
    for n in range(1,N+1):
        new={}
        for s,pr in states.items():
            for c in 'HT':
                t=(s+c)[-2:]
                if t==pat: p[n]+=pr/2
                else: new[t[-1:]]=new.get(t[-1:],0)+pr/2
        states=new
    return p
A=dist('HH'); B=dist('HT')
pr=sum(A[i]*sum(B[j] for j in range(i+1,N+1)) for i in range(1,N+1)); print('coins',float(pr))
# exact guess via generating: check candidate fractions
for q in range(1,200):
    for pp in range(1,q):
        if abs(pp/q-float(pr))<1e-12: print('frac',pp,q); break
    else: continue
    break
# 10 needle MC
random.seed(2); M=2000000; h={math.sqrt(2):0,2:0,1:0}
for _ in range(M):
    t=random.uniform(0,2*math.pi); a,b=math.sin(t),math.cos(t)
    lo,hi=min(0,a,b),max(0,a,b); u=random.random()
    for d in h:
        y=u*d
        if math.floor((y+lo)/d)!=math.floor((y+hi)/d) or (y+lo)%d==0: h[d]+=1
print('needle',{round(d,3):v/M for d,v in h.items()}, (1+math.sqrt(2))/math.pi,(2+math.sqrt(2))/(2*math.pi),math.sqrt(2)/math.pi+.5)
print('ft',[n for n in range(1,100) if F(76,100)*n+5==F(80,100)*(n+5)])
print('glass',[(h,d) for h in range(1,40) for d in range(1,20) if h+4*d==34 and h+d==19])
x=sum([F(1,4)]*6+[F(1,2)]*3+[F(1,3)]*3); print('recip',1/x)
import datetime
we=[d for d in range(7,21) if datetime.date(2024,10,d).weekday()>=5]; print('meet',we,math.comb(14,2)-math.comb(len(we),2))
from collections import Counter
c=Counter()
for n in range(1,201):
    need=Counter(str(n))
    if any(c[k]+v>100 for k,v in need.items()): print('euclid',n); break
    c+=need
print('hw',sum(3*n+1 for n in range(5,13)))
