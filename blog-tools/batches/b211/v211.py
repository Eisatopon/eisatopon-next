from fractions import Fraction as F
from itertools import permutations, product
import math
# 0 survey: find nonneg integer pair counts and triples/quads
S=(508+383+377+346)//2; print('#0 pairs',S,'total',610+S+325+280)
# pair feasibility GL,GA,GO,LA,LO,AO
found=None
for GL in range(0,509):
    for GA in range(0,509-GL):
        GO=508-GL-GA
        for LA in range(0,384-GL):
            LO=383-GL-LA
            AO=377-GA-LA
            if LO>=0 and AO>=0 and GO+LO+AO==346: found=(GL,GA,GO,LA,LO,AO);break
        if found:break
    if found:break
print('#0 pair example',found)
# 1
sols=[]
for k in range(7):
    for d in range(10):
        for A in range(10**(6-k-1) if k<6 else 1, 10**(6-k)):
            rest=7654321-A*(10**(k+1)+10**k)-d*10**k
            if rest<0 or rest%2: continue
            B=rest//2
            if B>=10**k: continue
            n=A*10**(k+1)+d*10**k+B
            if 10**6<=n<10**7 and n+(A*10**k+B)==7654321: sols.append((n,k))
print('#1',set(sols))
# 2
h=F(4,7); print('#2',(h),'top long',max(F(1,4),h),'bottom long',max(F(1,3),1-h),max(F(1,4),h)/max(F(1,3),1-h))
# 3 fish: blue,green,others list
res=set()
for b in range(0,40):
  for g in range(0,40):
    for oth in product(range(0,25),repeat=2):
      cols=[b,g]+[x for x in oth if x>0]
      T=sum(cols)
      if T-b+2!=11 or b<2: continue
      if T-g+2!=18 or g<2: continue
      if max(cols)+1!=13: continue
      res.add((T,b,g))
print('#3',res)
# 4,5
print('#4',F(24)*(1-F(5,15)))
w=16; print('#5',3*w-8,w-8,(3*w-8)==5*(w-8))
# 6 two eggs, 6 drops: max testable floors
def f(e,d): return 0 if e==0 or d==0 else f(e-1,d-1)+1+f(e,d-1)
print('#6 testable floors',f(2,6),'building floors',f(2,6)+1)
# 8 FORTY+TEN+TEN=SIXTY
L='FORTYENSIX'; L=sorted(set('FORTYTENSIXTY'))
out=[]
for p in permutations(range(10),len(L)):
    m=dict(zip(L,p))
    if m['F']==0 or m['T']==0 or m['S']==0: continue
    v=lambda w:int(''.join(str(m[c]) for c in w))
    if v('FORTY')+2*v('TEN')==v('SIXTY'): out.append((v('FORTY'),v('TEN'),v('SIXTY')))
print('#8',out)
# 9
a=3*5**.5;b=5**.5; print('#9',a*a,b*b,(a+b)**2)
# 10
print('#10',[(n,n+1) for n in range(3,200) if n*(n-3)//2+(n+1)*(n-2)//2==2023])
# 13
print('#13',sum(F(i,55)*F(i,210) for i in range(1,11)))
# 16
import numpy as np
M=np.array([[1,-0.9,0],[0,1,-0.85],[-0.8,0,1]]); r=np.array([1,2,3.]); t=np.linalg.solve(M,r); print('#16',t,t.max()-t.min())
tA,tB,tC=[F(x) for x in (0,0,0)]
# exact
from sympy import symbols, solve, Rational as R
a,b,c=symbols('a b c'); s=solve([a-1-R(9,10)*b,b-2-R(85,100)*c,R(8,10)*a-(c-3)],[a,b,c]); print('#16 exact',s, max(s.values())-min(s.values()))
# 19
from collections import defaultdict
dist={(1,0):F(1)}
E=[F(1)]
for n in range(12):
    nd=defaultdict(F)
    for (D,T),p in dist.items():
        R_=2*D+3*T
        if D: nd[(D-1,T+1)]+=p*F(2*D,R_)
        if T: nd[(D+2,T-1)]+=p*F(3*T,R_)
    dist=nd; E.append(sum(p*D for (D,T),p in dist.items()))
print('#19',[str(e) for e in E],[str(F(2*(n+2),7)) for n in range(13)])
# 18: n=20 impossible (only opposite corners possible), n=19 construction
N=6
cells=[(i,j) for s in range(11) for i in range(N) for j in range(N) if i+j==s]
def search(n):
    g={}
    def rec(k):
        if k==len(cells): return set(g.values())==set(range(1,n+1))
        i,j=cells[k]; s=i+j
        lo=max(1,n-2*(10-s)); hi=min(n,1+2*s)
        if s==0: lo=hi=1
        if s==10: lo=hi=n
        for v in range(lo,hi+1):
            if all(abs(v-g[c])<=2 for c in ((i-1,j),(i,j-1)) if c in g):
                g[(i,j)]=v
                if rec(k+1): return True
                del g[(i,j)]
        return False
    return g if rec(0) else None
print('#18 n=20',bool(search(20)),'n=19',bool(search(19)))
# 11 garden brute force
import math
sol=[]
Bp=(0.0,0.0); Cp=(13.0,0.0)
for be in range(1,10):
    for ce in range(1,15):
        if not (abs(be-ce)<13<be+ce): continue
        x=(be*be-ce*ce+169)/26; y=math.sqrt(be*be-x*x)
        E=(x,y)
        Fp=(x*10/be,y*10/be); Dp=(13+(x-13)*15/ce,y*15/ce)
        # A = intersection of line B-D and line C-F
        d1=(Dp[0],Dp[1]); d2=(Fp[0]-13,Fp[1])
        den=d1[0]*d2[1]-d1[1]*d2[0]
        if abs(den)<1e-12: continue
        t=((13)*d2[1]-0*d2[0])/den
        A=(t*d1[0],t*d1[1])
        if t<=1: continue
        u=((A[0]-13)/d2[0]) if abs(d2[0])>1e-9 else A[1]/d2[1]
        if u<=1: continue
        dist=lambda P,Q:math.hypot(P[0]-Q[0],P[1]-Q[1])
        L=[dist(A,Dp),dist(A,Fp),dist(Bp,Dp),dist(Cp,Fp)]
        if all(abs(l-round(l))<1e-6 for l in L):
            angB=math.degrees(math.atan2(A[1],A[0]))
            area=13*A[1]/2
            sol.append((be,ce,[round(l) for l in L],round(angB,3),area))
print('#11',sol)
