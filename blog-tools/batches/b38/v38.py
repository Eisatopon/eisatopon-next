import itertools, math, sys
from fractions import Fraction as F
import numpy as np
print('candies',[N for N in range(100,200) if abs(N-135)<abs(N-150)<abs(N-152)<abs(N-131)])
print('horses',[N for N in range(1,200) if N%15==0 and N//5+N//3+3*(N//3-N//5)+2==N])
print('decimals',[(a,b,a+b) for a in range(100,1000) for b in range(100,1000) if a+10*b==5013 and 10*a+b==3402])
# 5 signs: path p is correct (exactly one leads)
for p in range(1,5):
    for lie in [None]:
        pass
res=[]
for p in range(1,5):
    s1= p==1; s2= p!=3; s4= p==2
    # s3: exactly 2 inscriptions false -> self-referential; try both truth values
    for s3 in (True,False):
        vals=[s1,s2,s3,s4]
        if (sum(1 for v in vals if not v)==2)==s3 and sum(vals)==1: res.append((p,vals))
print('signs',res)
# 6 bridge with George 11:40
x,y=F(0),F(0)
import sympy as sp
X,Y=sp.symbols('x y')
s=sp.solve([78+192*X-160*(1-X-Y), 78+192*(X+Y)-(160*(1-X)+1)],[X,Y]);print('bridge',s,78+192*s[X])
s2=sp.solve([78+192*X-280*(1-X-Y), 78+192*(X+Y)-(280*(1-X)+1)],[X,Y]);print('bridge as written',s2)
print('bees',sum([1,1,2,3,5,8,13,21]))
# 8 rook longest path DFS
sys.setrecursionlimit(10000)
N=8;best=[0,None]
start=(0,0);goal=(7,7)
import random
def search():
    # randomized DFS with time limit for 63
    seen={start};path=[start]
    def nb(c):
        r,cc=c;return [(r+dr,cc+dc) for dr,dc in((1,0),(-1,0),(0,1),(0,-1)) if 0<=r+dr<8 and 0<=cc+dc<8]
    cnt=[0]
    def dfs(c):
        cnt[0]+=1
        if cnt[0]>2_000_000: return False
        if c==goal:
            if len(path)>best[0]: best[0]=len(path);best[1]=list(path)
            return len(path)==63
        opts=[n for n in nb(c) if n not in seen]
        opts.sort(key=lambda n:len([m for m in nb(n) if m not in seen]))
        for n in opts:
            seen.add(n);path.append(n)
            if dfs(n): return True
            seen.discard(n);path.pop()
        return False
    return dfs(start)
print('rook 63 found',search(),best[0])
print('pearls',(65000+250*136)/33)
print('trains',98/(2*math.pi))
print('ages',F(126+140+20,11)*F(7,2),200-10-F(126+140+20,11)*F(7,2))
v=10
for g in (30,20,10): v=(v+g)*2
print('nikolaos',v)
print('states',[(f,c,c-f-1) for f in range(1,51) for c in range(1,51) if c-1==2*(f-1) and 50-f==4*(50-c)])
# 16 circle
for n in range(3,30):
    A=np.zeros((n,n));b=np.arange(1,n+1,dtype=float)
    for i in range(n): A[i,(i-1)%n]+=0.5;A[i,(i+1)%n]+=0.5
    if abs(np.linalg.det(A))<1e-9:
        # singular: check consistency
        try:
            xs,res_,rk,_=np.linalg.lstsq(A,b,rcond=None)
            if np.allclose(A@xs,b): print('circle n',n,'singular consistent')
        except: pass
        continue
    xs=np.linalg.solve(A,b)
    hits=[i+1 for i in range(n) if abs(xs[i]-10*(i+1))<1e-9]
    if hits: print('circle n',n,'person',hits,xs.round(3))
# 18 bridge man
print('man mph',60*(F(2,8)))
# 19 dog
R=120;T=lambda t:2*R*math.cos(t/2)/6+R*t/12
ts=[i*math.pi/10000 for i in range(10001)];vals=[T(t) for t in ts]
print('dog min',min(vals),ts[vals.index(min(vals))],'max at',math.degrees(ts[vals.index(max(vals))]))
