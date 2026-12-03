import itertools,math
from fractions import Fraction as F
# 1 chairs
cost=lambda m:F(m)-F(m//4,2)
for n in range(1,200):
    if F(n//4,2)==F(15,2):
        mmax=max(m for m in range(n,n+50) if cost(m)<=n)
        print('chairs n',n,'max with budget n:',mmax)
# 2 cinemas
for N,S,E,W in itertools.product([0,1],repeat=4):
    pass
sols=[(N,S,E,W) for N,S,E,W in itertools.product([0,1],repeat=4) if (N or S or E or W) and (not S or not N) and not(N and E) and (not E or S or N) and not S]
print('cinemas',sols)
# 6 wall
best=None
for k in range(1,8):  # number of segments used = 7 always (6 breaks)
    pass
fast=7*1.25; print('wall hours',7+(26-fast)+3)
# 8 bridge
from sympy import symbols,solve,Rational
x,l=symbols('x l'); s=solve([352*x+160*l-82,352*x+192*l-83],[x,l]); print('bridge',s, 'arrive N at min after 10:18',192*s[x])
# 10
print('10101',[d for d in range(1,30) if 10101%d==0], all((ab*10101)%7==0 for ab in range(10,100)))
# 12
ds=lambda n:sum(map(int,str(n)))
print('18window',all(any(n%ds(n)==0 for n in range(a,a+18)) for a in range(100,1000-17)), [a for a in range(100,1000-16) if not any(n%ds(n)==0 for n in range(a,a+17))][:5])
# 14
cnt=0;good=0
for pos in set(itertools.permutations('DDDNNNNPPP')):
    cnt+=1
    P=[i for i,c in enumerate(pos) if c=='P']; ok=True
    for a,b in zip(P,P[1:]):
        seg=pos[a+1:b]
        if 'D' not in seg or 'N' not in seg: ok=False
    good+=ok
fr=F(good,cnt); print('row',good,cnt,fr,fr.numerator+fr.denominator)
# 17
import numpy as np
A=np.array([[1,1,2],[1,2,1],[2,1,1]]);b=np.array([11,14,15]); print('shapes C,R,B',np.linalg.solve(A,b))
# 19 rhombus lattice points: (i,j) i,j in 0..4 with basis u=(1,0), v=(1/2,sqrt3/2)
pts=[(i,j) for i in range(5) for j in range(5)]
def xy(p): return (p[0]+p[1]/2, p[1]*math.sqrt(3)/2)
def d2(p,q): a,b=p[0]-q[0],p[1]-q[1]; return a*a+a*b+b*b
c=0
for a,b,cc in itertools.combinations(pts,3):
    if d2(a,b)==d2(b,cc)==d2(a,cc): c+=1
print('triangles',c)
