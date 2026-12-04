import itertools, math
from fractions import Fraction as F
# 0
ok=sum(1 for h in range(24) for m in range(60) if '1' not in f'{h:02d}{m:02d}')
print('#0 correct',F(ok,1440),'wrong',1-F(ok,1440))
# 2
print('#2',max(400-len([n for n in range(1,401) if n%3==0]),400-200))
# 3
print('#3',sum(1 for n in range(100,1000) if math.prod(map(int,str(n)))<sum(map(int,str(n)))))
# 5
print('#5',[(a,2*a+a+1) for a in range(1,100) if 2*a-8==a+8])
# 6 brute small: sequences periodic
print('#6',[ (a1,a2,a3,a4,a5) for a1 in [0] for a2 in [0] for a3 in [103] for a4 in [96] for a5 in [0]][:0], 199-103)
# 8 cube: vertices (x,y,z) bits; 1 at (0,0,0) front-bottom-left, 4 at (1,0,0), 6 at (0,0,1) back-bottom-left, x at (1,1,1) back-top-right
V=list(itertools.product([0,1],repeat=3))
faces=[[v for v in V if v[i]==b] for i in range(3) for b in (0,1)]
xs=set()
for p in itertools.permutations(range(1,9)):
    lab=dict(zip(V,p))
    if lab[(0,0,0)]!=1 or lab[(1,0,0)]!=4 or lab[(0,0,1)]!=6: continue
    if len({sum(lab[v] for v in f) for f in faces})==1: xs.add(lab[(1,1,1)])
print('#8',xs)
# 10
print('#10',[(p,q) for q in range(1,200) for p in range(1,200) if (95-1)//q+1==3 and (987-1)//q+1==21 and (1999-1)//q+1==p and p*q>=1999])
# 13 solved analytically: X=0
# 15
sol=[]
for c in itertools.product(range(10),repeat=3):
    def chk(g,right,wrong):
        r=sum(c[i]==int(g[i]) for i in range(3)); com=sum(min(c.count(d),[int(x) for x in g].count(d)) for d in set(c))
        return r==right and com-r==wrong
    if chk('571',1,0) and chk('503',0,1) and chk('195',0,2) and chk('627',0,0) and chk('679',0,1): sol.append(c)
print('#15',sol)
# 16
x=1.0
best=min(math.hypot(sum(s*(0.5**k) for s,k in zip((1,)+sh,range(0,100,2))), sum(s*(0.5**k) for s,k in zip((1,)+sv,range(1,100,2)))) for sh in [tuple([-1]*49)] for sv in [tuple([-1]*49)])
print('#16',best,math.sqrt(5)/3)
# 18
s=['κόκκινο','πράσινο','μπλε','μωβ']
for r in range(12):
    if r%2==0: s=[s[1],s[0],s[3],s[2]]
    else: s=[s[0],s[2],s[1],s[3]]
print('#18',s)
# 6 brute: periodic with period 5 forced; enumerate a1..a5 summing 199, check total 700
import random
vals=set()
for _ in range(20000):
    a=[random.randint(0,199) for _ in range(4)]; a.append(199-sum(a))
    if a[4]<0: continue
    seq=[a[i%5] for i in range(18)]
    if sum(seq)==700: vals.add(seq[8]+seq[9])
print('#6',vals)
