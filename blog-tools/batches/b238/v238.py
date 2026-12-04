import itertools, random
from fractions import Fraction as F
# #0
x=F(1); 
import sympy as sp
X=sp.symbols('x'); print('#0',sp.solve(X/6+X/7+X/12+5+X/2+4-X,X))
# #1
print('#1',[F(1+3*k,2+4*k) for k in range(5)])
# #2
ys=[y for y in range(1,2000) if all(int(d)%2==0 for d in str(y)) and len(set(str(y)))==len(str(y))]
print('#2',max(ys))
# #3
print('#3',{(n*n)%100 for n in range(5,10000,10)})
# #7 random bottle profile: area A(h) h in [0,1]; mark level m with volume V; inverted liquid from top
for _ in range(1000):
    A=[random.uniform(0.1,2) for _ in range(100)]; T=sum(A); V=random.uniform(0.01,0.99)*T
    # upright mark index m: cumulative from bottom reaches V
    c=0;m=0
    while c+A[m]<V: c+=A[m]; m+=1
    mark=m+(V-c)/A[m]   # height
    # inverted: liquid fills from top (index 99) down
    c=0;k=99
    while c+A[k]<V: c+=A[k]; k-=1
    surf=k+1-(V-c)/A[k]   # height of surface (in bottle coords)
    covers = surf < mark  # liquid extends below mark -> covers mark
    assert covers == (V>T/2) or abs(V-T/2)<1e-9
print('#7 ok')
# #8 brute force best strategy
seen=[(a,b) for a in (0,1) for b in (0,1)]
best=0
opts=list(itertools.product((0,1,None),repeat=4))
for s0 in opts:
  for s1 in opts:
    for s2 in opts:
      w=0
      for h in itertools.product((0,1),repeat=3):
        g=[s0[seen.index((h[1],h[2]))],s1[seen.index((h[0],h[2]))],s2[seen.index((h[0],h[1]))]]
        if any(x is not None for x in g) and all(x is None or x==h[i] for i,x in enumerate(g)): w+=1
      best=max(best,w)
print('#8 best wins of 8:',best)
# #9
print('#9',30+30-1)
# #10
print('#10',[(o,p,o+p) for o in range(0,30) for p in range(1,30) if 2**o+17==p*p and o*o+p*p==610])
# #11
print('#11 t^2=4 -> walked',2+1,2+4)
# #12 forward check
a,b,c=26,14,8
for L in range(3):
    v=[a,b,c]; oth=[i for i in range(3) if i!=L]
    for i in oth: v[L]-=v[i]; v[i]*=2
    a,b,c=v
print('#12',a,b,c)
# #14 symbolic
Bp,bp=sp.symbols('Bp bp'); B=2*Bp-bp; b=5*Bp-3*B
print('#14',sp.simplify(B+2*b-5*bp), sp.simplify(3*B+b-5*Bp), sp.simplify(2*B+b-3*Bp-bp))
# #15 consistent assignments for n=2000 using count logic
def solve(n,kind,target):
    sols=[]
    for t in range(n+1):  # number of true statements
        f=n-t
        cnt = f if target=='F' else t
        truth=[ (cnt==k if kind=='eq' else cnt>=k if kind=='ge' else cnt<=k) for k in range(1,n+1)]
        if sum(truth)==t: sols.append([k for k in range(1,n+1) if truth[k-1]][:3]+(['...'] if sum(truth)>3 else []) if t else [])
    return sols
for kind in ('eq','ge','le'):
    for tg in ('F','T'):
        s=solve(2000,kind,tg); print('#15',kind,tg,len(s),[ (x[:2] if x else x) for x in s][:4])
