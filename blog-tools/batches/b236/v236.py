import random, math, itertools
from fractions import Fraction as F
import numpy as np
# #0 (1) random plane: each point side independent 1/2
print('#0',F(2*(1+5),32))
cnt=0;N=200000
for _ in range(N):
    pts=np.random.normal(size=(5,3)); n=np.random.normal(size=3); s=(pts@n>0).sum()
    cnt+= s>=4 or s<=1
print('#0 sim',cnt/N)
# (2) always: plane through two points; check random
for _ in range(2000):
    pts=np.random.normal(size=(5,3)); pts/=np.linalg.norm(pts,axis=1)[:,None]
    n=np.cross(pts[0],pts[1]); s=pts[2:]@n
    assert (s>0).sum()>=2 or (s<0).sum()>=2
print('#0 (2) ok')
# #1 rank with k=7 on 300 circle
n=300
for k in [7,2,3,5,10]:
    M=np.zeros((n,n))
    for i in range(n):
        for j in range(k): M[i,(i+j)%n]=1
    print('#1 k',k,'rank',np.linalg.matrix_rank(M))
# #3
from scipy.integrate import quad
L=quad(lambda x: math.sqrt(1+math.cos(x)**2),0,2*math.pi)[0]
print('#3',L,2*math.pi,L/(2*math.pi), 'John time',2*math.pi*5280/4,'Paul',L*5280/6)
# #4
print('#4',2**10)
# #7 epistemic
W=[(e,h) for e in range(1950,2100) for h in range(1950,2100) if abs(e-h)==1]
def knows_E(w,W): return len({x[1] for x in W if x[0]==w[0]})==1
def knows_H(w,W): return len({x[0] for x in W if x[1]==w[1]})==1
seq=['E','H','E','H','E','H']
for s in seq:
    f=knows_E if s=='E' else knows_H
    W=[w for w in W if not f(w,W)]
W2=[w for w in W if knows_E(w,W)]
W3=[w for w in W2 if knows_H(w,W2)]
print('#7',W3)
# #8
print('#8',[(P,I,E) for P,I,E in itertools.permutations(range(1,10),3) if abs(math.sqrt(10*P+I)+E-math.sqrt(100*P+10*I+E))<1e-9])
# #10 solve
a=10; b=5; p=5; g=5; G=0; m=4
assert 3*a==30 and b*b+a==35 and ((p+b)/b)**(p+b)==1024 and g+a==(a/p)*g+b and g*G==(g+a)*G and m**G+m==5
print('#10',math.factorial(a//b)+p+g**G+m)
# #11 exact DP: state (last flip, alice-bob diff)
from collections import defaultdict
st=defaultdict(F); st[(None,0)]=F(1)
for i in range(100):
    ns=defaultdict(F)
    for (last,d),pr in st.items():
        for c in 'HT':
            dd=d+(1 if last=='H' and c=='T' else 0)-(1 if last=='T' and c=='T' else 0)
            ns[(c,dd)]+=pr/2
    st=ns
A=sum(v for (l,d),v in st.items() if d>0); B=sum(v for (l,d),v in st.items() if d<0)
print('#11 Alice',float(A),'Bob',float(B),'tie',1-float(A+B))
# #14 sim p=0.3
for p in [0.3,0.5,0.7]:
    hits=0;N=4000
    for _ in range(N):
        s=0
        for t in range(4000):
            s+=1 if random.random()<p else -1
            if s==0: hits+=1;break
    print('#14',p,hits/N,1-abs(2*p-1))
# #15
l=52*46//math.gcd(52,46); print('#15',l,[ (k,k*l*math.pi/100) for k in range(20,30) if 970<=k*l*math.pi/100<=1000])
# #16
from math import comb
print('#16',[(d,sum(comb(d,i) for i in range(1,4))) for d in (8,9)])
# #17
import sympy
N_=43252003274489856000-1; print('#17',N_,sympy.factorint(N_))
# #18
print('#18',(3**4-1)//2,(3**5-1)//2, all(any(sum(c*w for c,w in zip(cs,[1,3,9,27,81]))==t for cs in itertools.product((-1,0,1),repeat=5)) for t in range(1,121)))
# #6 construction for 7 hours: check known construction distance 12
# #6 construction check: 12 observers [6i/11, 6i/11+1], turtle moves 1 mile in private window of each
obs=[(F(6*i,11),F(6*i,11)+1) for i in range(12)]
bursts=[(F(6*i+5,11),F(6*i+6,11)) if i<11 else (F(6*i+5,11),F(7)) for i in range(12)]
def dist(a,b): # movement inside [a,b]
    return sum(max(F(0),min(b,y)-max(a,x))/(y-x) for x,y in bursts)
assert all(dist(a,b)==1 for a,b in obs)
# coverage of [0,7]
assert obs[0][0]==0 and obs[-1][1]==7 and all(obs[i+1][0]<=obs[i][1] for i in range(11))
print('#6 construction total',dist(F(0),F(7)))
