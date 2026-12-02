import math,random
from fractions import Fraction as F
# 0
sig=lambda n:tuple(n%p==0 for p in (2,3,5,7))
from collections import Counter
c=Counter(sig(n) for n in range(1,100))
uniq=[n for n in range(1,100) if c[sig(n)]==1]
print('0 unique-signature numbers',uniq,[sig(n) for n in uniq])
for q in range(4):
    for v in (True,False):
        m=[n for n in uniq if sig(n)[q]==v]
        if len(m)==1: print('0 answer q',q,'=',v,'->',m)
# 3
print('3',[n for n in range(100000,1000000) if 7*n==6*int(str(n)[3:]+str(n)[:3]) and len(set(str(n)))==6])
# 4
f=lambda t:math.hypot(5,math.sin(t)-math.cos(t-5))
print('4',max(f(5+i*1e-4) for i in range(70000)),math.sqrt(27-2*math.sin(5)))
# 5
s=''.join(str(i) for i in range(1,2100));print('5',s.index('2023',0) +1, sum(len(str(i)) for i in range(1,2023))+1)
# 9
for h in range(1,13):
  for m in range(60):
    n=int(f'{h}{m:02d}')
    if n<1000 and sum(map(int,str(n)))==6 and n%6==0:
        q=n//6
        if q>1 and all(q%d for d in range(2,int(q**.5)+1)): print('9',f'{h}:{m:02d}',n,q)
# 11
for name,L,E in [('A',175,41),('B',92,22),('C',46,10)]:
    sols=[]
    for s in range(0,60):
      for o in range(0,30):
        for l in range(0,30):
          n=s+o+l
          if 5*s+8*o+10*l==L and s+2*o+2*l==E and n>1 and all(n%d for d in range(2,n)): sols.append((s,o,l,n))
    print('11',name,sols)
# 12
days=sum(366 if y%4==0 else 365 for y in range(2000,2100));print('12',days,days//7,days%7)
# 13
print('13',[(528//r, r) for r in range(17,529,2) if 528%r==0])
# 14
g,c=9.8,340
lo,hi=0,500
for _ in range(200):
    d=(lo+hi)/2; t=math.sqrt(2*d/g)+d/c
    if t<5.8: lo=d
    else: hi=d
print('14',d,'free fall only',g*5.8**2/2)
# 16
x=11111112222222-3333333;r=math.isqrt(x);print('16',r,r*r==x)
# 18 caves
def caught(seq,n=16):
    S=set(range(1,n+1))
    for day,c in enumerate(seq):
        S.discard(c)
        if not S: return day+1
        S={y for x in S for y in (x-1,x+1) if 1<=y<=n}
    return None
print('18',caught(list(range(2,16))+list(range(15,1,-1))))
# 10
print('10 v',800/4,'top at',600/(800/4))
# 6 billiard search
import numpy as np
A=np.array([0.,0.]);Bp=np.array([math.cos(math.radians(-20)),math.sin(math.radians(-20))]);Cp=np.array([math.cos(math.radians(20)),math.sin(math.radians(20))])
sides=[('AB',A,Bp),('AC',A,Cp),('BC',Bp,Cp)]
def run(p,d,maxb=20):
    cnt=0;last=None
    for _ in range(maxb):
        best=None
        for nm,P0,P1 in sides:
            if nm==last: continue
            e=P1-P0;M=np.array([d,-e]).T
            if abs(np.linalg.det(M))<1e-12: continue
            t,s=np.linalg.solve(M,P0-p)
            if t>1e-9 and -1e-9<=s<=1+1e-9 and (best is None or t<best[0]): best=(t,s,nm,e)
        if best is None: return cnt
        t,s,nm,e=best
        if nm=='BC' or s<1e-6 or s>1-1e-6: return cnt
        p=p+t*d;cnt+=1;last=nm
        n=np.array([-e[1],e[0]]);n/=np.linalg.norm(n);d=d-2*(d@n)*n
    return cnt
best=0;random.seed(1)
for _ in range(100000):
    r=random.random()**3*0.9;th=math.radians(random.uniform(-20,20))
    p=np.array([r*math.cos(th),r*math.sin(th)])
    if p[0]>math.cos(math.radians(20)): continue
    a=random.uniform(0,2*math.pi);d=np.array([math.cos(a),math.sin(a)])
    b=run(p,d);best=max(best,b)
print('6 max bounces',best)
# 17
V=[(1,0),(0.9,40),(1,120),(0.9,160),(1,240),(0.9,280)]
pts=[(r*math.cos(math.radians(a)),r*math.sin(math.radians(a))) for r,a in V]
n=len(pts);cr=[]
for i in range(n):
    a,b,c=pts[i],pts[(i+1)%n],pts[(i+2)%n]
    cr.append((b[0]-a[0])*(c[1]-b[1])-(b[1]-a[1])*(c[0]-b[0]))
print('17 convex',all(x>0 for x in cr))
def key(P):
    return sorted((round(x,9),round(y,9)) for x,y in P)
rot=lambda P,a:[(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a)) for x,y in P]
print('17 rot120',key(rot(pts,2*math.pi/3))==key(pts),'rot180',key(rot(pts,math.pi))==key(pts))
refl=0
for k in range(3600):
    al=math.radians(k/10);c2,s2=math.cos(2*al),math.sin(2*al)
    R=[(x*c2+y*s2,x*s2-y*c2) for x,y in pts]
    if key(R)==key(pts): refl+=1
print('17 reflection axes',refl)
