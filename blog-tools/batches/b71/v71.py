import itertools,math
from fractions import Fraction as F
# 1 primes multiplication
P='2357'
for a in itertools.product(P,repeat=3):
  for b in itertools.product(P,repeat=2):
    x=int(''.join(a));y=int(''.join(b))
    p1=x*int(b[1]);p2=x*int(b[0]);pr=x*y
    if all(set(str(v))<=set(P) for v in (p1,p2,pr)) and len(str(p1))==4 and len(str(p2))==4 and len(str(pr))==5: print('1',x,y,p1,p2,pr)
# 5
print('5',8.7*6.3/2.9+2.9*6.3/8.7)
# 8
print('8',7.45+7.70-8.45)
# 10
for k in range(1,200):
  if pow(10,k,69)==7:
    M=(7*10**k-49)//69;N=7*10**k+M;print('10 k',k,N,N//7==int(str(N)[1:]+'7'),len(str(N)));break
# 11 ants
best=9
s2=math.sqrt(2);h=s2/2
# coordinates: diagonal from (0,0) to (1,1) is base; C1=(1,0), C2=(0,1). Wall triangle in vertical plane over base with apex at midpoint height h.
import random
def tri_point(t,u):
  # point on wall at base param t in [0,1] along diagonal, height u ; within triangle: u <= h - |t-0.5|*s2
  return None
def L(P,Q,R):
  # P,R base params; Q on top edge param q in [0,1]: position along base q, height h-|q-0.5|*s2 ; wall is planar so distances in plane coords (s,z) s=along base*s2
  p=(P*s2,0);r=(R*s2,0);qs=Q*s2;qz=h-abs(Q-0.5)*s2;
  C1=(s2/2,-s2/2);C2=(s2/2,-s2/2)  # floor coords relative: (along base, perpendicular distance)
  d1=math.hypot(C1[0]-p[0],C1[1]);d4=math.hypot(C2[0]-r[0],C2[1])
  d2=math.hypot(qs-p[0],qz);d3=math.hypot(qs-r[0],qz)
  return d1+d2+d3+d4
import itertools
m=min((L(p/200,q/200,r/200),p,q,r) for p in range(201) for q in range(201) for r in range(201) if True)
print('11 over',m,'around',2.0)
# 13 search
from itertools import product
import math
vals7={'7':7,'.7':0.7,'77':77,'7!':5040,'√7':math.sqrt(7)}
def un(v):
  out={v}
  if v>=0: out.add(math.sqrt(v))
  if abs(v-round(v))<1e-9 and 0<=v<=10: out.add(math.factorial(int(round(v))))
  return out
def comb(a,b):
  r=set()
  for x in a:
    for y in b:
      r|={x+y,x-y,x*y}
      if y: r.add(x/y)
  return r
base={7,0.7,math.sqrt(7)}
S1=set();[S1.update(un(v)) for v in base]
S2=set()
for v in comb(S1,S1): S2|=un(v)
S2|={77,7.7}
S3=set()
for v in comb(S2,S1)|comb(S1,S2): S3|=un(v)
print('13',any(abs(v-10)<1e-9 for v in S3))
for x in S1:
  for y in S2:
    for v in [x+y,x-y,x*y,(x/y if y else None),y-x,(y/x if x else None)]:
      if v is not None and abs(v-10)<1e-9: print('13 found',x,y)
print('14',sum(str(i).count('1') for i in range(1,1000)))
print('15',sum(k*k for k in range(1,9)),math.comb(9,2)**2)
