import itertools,random,math
from fractions import Fraction as F
from functools import lru_cache
W=[1,3,9,27]
rep={sum(c*w for c,w in zip(cs,W)) for cs in itertools.product([-1,0,1],repeat=4)}
assert all(n in rep for n in range(1,41)); print('1 ok; three weights max',(3**3-1)//2)
# 2 milk: feed bottles 1,2,3 at hours 0,1,2
for p in range(4):
    death={0:10,1:11,2:12}.get(p); print('2 poison',p+1,'mouse dies at',death)
print('3',29, 2**29)
# 4 ants simulation: ghost argument -> max time = max over ants of distance to its exit end
for _ in range(300):
    n=25; pos=[random.uniform(0,100) for _ in range(n)]; d=[random.choice([-1,1]) for _ in range(n)]
    t=max((100-p) if s==1 else p for p,s in zip(pos,d)); assert t<=100
print('4 max <= 100 s (ghost argument)')
# 5 cards
sides=[('B','B'),('B','B'),('W','W'),('W','W'),('B','W'),('W','B')]
up_black=[s for s in sides if s[0]=='B']; print('5',F(sum(s[1]=='B' for s in up_black),len(up_black)))
# 7 pyramids: square pyramid side 1, tetrahedron glued on triangular face; count faces after merging coplanar
import numpy as np
F_=np.array([0,0,0.]);G=np.array([1,0,0.]);H=np.array([1,1,0.]);I=np.array([0,1,0.]);E=np.array([.5,.5,1/math.sqrt(2)])
# tetra on face E F G: fourth vertex X = reflection of centroid outward
c=(E+F_+G)/3; nrm=np.cross(F_-E,G-E); nrm/=np.linalg.norm(nrm)
if np.dot(nrm,c-np.array([.5,.5,0.2]))<0: nrm=-nrm
X=c+nrm*math.sqrt(2/3)
faces=[(E,G,H),(E,H,I),(E,I,F_),(F_,G,H,I),(X,E,F_),(X,F_,G),(X,G,E)]
faces=[f for f in faces if not (len(f)==3 and any((f[0]==E).all() and 0 for _ in [0]))]
glued=[(X,E,F_),(X,F_,G),(E,G,H),(E,H,I),(E,I,F_),(F_,G,H,I)]  # EFG removed
def normal(f): n=np.cross(f[1]-f[0],f[2]-f[0]); return n/np.linalg.norm(n), np.dot(n/np.linalg.norm(n),f[0])
ns=[normal(f) for f in glued]
planes=[]
for n,dd in ns:
    if not any(np.allclose(n,m) and abs(dd-e)<1e-9 for m,e in planes): planes.append((n,dd))
print('7 faces',len(planes))
# 11
s=[p for p in itertools.permutations([2,3,4,8]) if p[0]+p[1]*p[2]-p[3]==22]; print('11',s)
# 12 square of 8 circles: corners a,b,c,d ; sides a x b, b y c, c z d, d w a
sol=[]
for p in itertools.permutations(range(1,9)):
    a,x,b,y,c,z,d,w=p
    if a+x+b==b+y+c==c+z+d==d+w+a==13: sol.append(p)
print('12 count',len(sol), sol[0], sorted({tuple(sorted((s[0],s[2],s[4],s[6]))) for s in sol}))
# 13
print('13',[(a,b) for a in range(-20,21) for b in range(a+1,21) if a and b and F(a)**b==F(b)**a])
# 14
t=F(24217,100000); best=min(((abs(F(L,N)-t),N,L) for N in range(1,400) for L in range(N+1)))
print('14',best[1],best[2],float(365+F(best[2],best[1])), float(best[0]), float(abs(F(97,400)-t)))
# 18 pills DP
@lru_cache(None)
def P(w,h,day):
    if day==10:
        assert 2*w+h==3
        return F(1) if (w,h)==(1,1) else F(0)
    tot=w+h; res=F(0)
    if w>=2: res+=F(w*(w-1),tot*(tot-1))*P(w-2,h+1,day+1)
    if w>=1 and h>=1: res+=F(2*w*h,tot*(tot-1))*P(w-1,h-1,day+1)
    if h>=2:
        pr=F(h*(h-1),tot*(tot-1)); rest=w+h-2
        if h-2>0: res+=pr*F(h-2,rest)*P(w,h-3,day+1)
        if w>0: res+=pr*F(w,rest)*P(w-1,h-1,day+1)
    return res
p=P(15,0,1); print('18',p,float(p))
