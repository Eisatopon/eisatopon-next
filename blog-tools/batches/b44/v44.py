import itertools, math
from fractions import Fraction as F
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
print('ducats sons 7 total',sum(range(1,15)))
# 1 tiles ILP
cells=[(r,c) for r in range(4) for c in range(6)]+[(4,c) for c in range(4)]
blue={(0,3),(1,2),(1,3),(2,2)}
base=[(0,1),(1,0),(1,1),(2,0)]
shapes=set()
for pts in [base]:
    for rot in range(4):
        for refl in (0,1):
            p=[(r,-c) if refl else (r,c) for r,c in pts]
            for _ in range(rot): p=[(c,-r) for r,c in p]
            mr=min(r for r,c in p);mc=min(c for r,c in p)
            shapes.add(frozenset((r-mr,c-mc) for r,c in p))
free=[c for c in cells if c not in blue];idx={c:i for i,c in enumerate(free)}
pl=[]
for s in shapes:
    for dr in range(6):
        for dc in range(7):
            q=[(r+dr,c+dc) for r,c in s]
            if all(x in idx for x in q): pl.append([idx[x] for x in q])
A=np.zeros((len(free),len(pl)))
for j,p in enumerate(pl):
    for i in p: A[i,j]=1
r=milp(-np.ones(len(pl)),constraints=LinearConstraint(A,0,1),integrality=np.ones(len(pl)),bounds=Bounds(0,1))
print('tiles placed',-r.fun,'uncolored',len(free)-4*int(round(-r.fun)))
print('vagia ratio',F(1,100)-F(1,160),'/',F(1,100),'=',(F(1,100)-F(1,160))/F(1,100))
for N in range(1,500):
    x=N;ok=True
    for _ in range(3):
        x-=1
        if x<=0 or x%3: ok=False;break
        x=x*2//3
    if ok:
        x-=1
        if x>0 and x%3==0: print('bread',N);break
print('tickets',[(c,s,30-c-s) for c in range(31) for s in range(31-c) for o in [30-c-s] if F(c,2)+F(5*s,2)+5*o==100 and c<o<2*c and c>s])
print('families',[(t,r,q) for t in range(27) for r in range(27) for q in [26-t-r] if q>=0 and 2*t==3*r==4*q])
print('stones H',[16*t*t for t in range(1,20) if 16*(t-3)**2*4==16*t*t])
print('triathlon',(9*F(167,2)/9)/1 , F(9,8)*F(167,2)/81)
print('bills',[(a,b,a+5*b) for a in range(150) for b in range(31) if 140<a+5*b<150 and 3*(b+5*a)==2*(a+5*b)])
# 12 charges grid
rows=['-','-','+'];cols=['+','-','0'];diag='0'
sg=lambda v:'+' if v>0 else '-' if v<0 else '0'
sols=[]
for g in set(itertools.permutations([1,1,1,-1,-1,-1,0,0,0])):
    G=[g[0:3],g[3:6],g[6:9]]
    if all(sg(sum(G[i]))==rows[i] for i in range(3)) and all(sg(sum(G[i][j] for i in range(3)))==cols[j] for j in range(3)) and sg(G[0][0]+G[1][1]+G[2][2])==diag: sols.append(G)
print('charges',sols)
# 16 video
X=None
sp=[1.25**k for k in range(6)]
def orig(X): return 17*sp[0]+48*sp[1]+192*sp[2]+(X-257)*sp[3]+(1217-X)*sp[4]+(2241-1217)*sp[5]
for x in range(257,1218):
    if abs(orig(x)-5502)<1.5: print('video X',x,divmod(x,60),orig(x))
print('nuts',F(71-64,F(7,10)))
# 18 ladder
for L in np.linspace(3.01,20,200000):
    h=math.sqrt(L*L-4);P=(-2+6/L,3*h/L)
    if abs(math.hypot(2-P[0],P[1])-(L-3))<1e-4: print('ladder',L);break
