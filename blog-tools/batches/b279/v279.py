from fractions import Fraction as F
from itertools import product, permutations, combinations
import math
# 0
print('0',[N for N in range(9,60) if 8==N-8])
# 1
S=set()
for k in range(19):
    lo=k*(k+1)//2; hi=k*(37-k)//2
    for s in range(lo,hi+1): S.add((k,s))
# έλεγχος ότι όλα τα αθροίσματα στο [lo,hi] επιτυγχάνονται (για μικρά k εξαντλητικά)
import random
for k in range(19):
    sums={sum(c) for c in combinations(range(1,19),k)} if k<=5 or k>=13 else None
    if sums is not None: assert sums==set(range(k*(k+1)//2,k*(37-k)//2+1))
print('1',len(S))
# 2
print('2',[n for n in range(10,100) if n==sum(map(int,str(n)))+math.prod(map(int,str(n)))])
# 3 κανονικό n-γωνο με πλευρά στον άξονα x, O και P πάνω της
import numpy as np
from scipy.optimize import fsolve
def poly(n,a,s):
    pts=[np.array([a,0.0])]; ang=0
    for i in range(n-1):
        pts.append(pts[-1]+s*np.array([math.cos(ang),math.sin(ang)])); ang+=2*math.pi/n
    return pts
def dist_to_boundary(pts,q):
    d=1e9
    for i in range(len(pts)):
        A=pts[i];B=pts[(i+1)%len(pts)]
        t=np.clip(np.dot(q-A,B-A)/np.dot(B-A,B-A),0,1); d=min(d,np.linalg.norm(A+t*(B-A)-q))
    return d
for n in range(3,13):
    for a0 in np.linspace(-3,0,7):
        for s0 in np.linspace(2,6,9):
            try:
                sol,info,ier,msg=fsolve(lambda v:[dist_to_boundary(poly(n,v[0],v[1]),np.array([2,1.])),dist_to_boundary(poly(n,v[0],v[1]),np.array([1,2.]))],[a0,s0],full_output=True)
            except Exception: continue
            a,s=sol
            if ier==1 and a<0 and a+s>2 and s>0:
                pts=poly(n,a,s)
                ok=all(dist_to_boundary(pts,np.array(q))<1e-7 for q in [(0,0),(2,0),(2,1),(1,2)])
                novert=all(min(np.linalg.norm(p-np.array(q)) for p in pts)>1e-4 for q in [(0,0),(2,0),(2,1),(1,2)])
                if ok and novert: print('3',n,round(a,6),round(s,6)); break
        else: continue
        break
# 4
print('4',min(k for k in range(1,10) if any(sum(c)==24 for c in product([2,5,9],repeat=k))))
# 5 GOLF/SKI=9
for p in permutations([1,2,3,4,5,6,7,8],7):
    G,O,L,Fv,Sx,K,I=p
    golf=1000*G+100*O+10*L+Fv; ski=100*Sx+10*K+I
    if golf==9*ski and ski%11==0: print('5',golf,ski)
# 6
rows=[];t=0;r=0;total=0
while True:
    r+=1
    kind=(r-1)%3
    if kind==0 and t+r>=25: total+=25-t; break
    if kind==0: t+=r
    total+=r
print('6',total)
# 7
nu=next(n for n in range(1,30) if (2**n-1)*math.log10(2)>=2025); print('7',nu)
from decimal import Decimal,getcontext
# 10
pr=[p for p in range(2,50) if all(p%q for q in range(2,p))]
print('10',[(a,b,c) for a in pr for b in pr for c in pr if a<=b<=c and a*a+b*b+c*c==2022])
# 11
import sympy as sp
n=sp.symbols('n'); print('11',sp.solve(sp.Eq(n*(n-1)/2,2*((n-10)*(n-11)/2+45)),n))
# 13 κόκκινο άκρο: διάνυσμα μήκους 2 με ακέραια: (±2,0),(0,±2)
print('13',[p for p in [(20,24),(2,-4),(-3,4),(12,22)] if p[0]%2==0 and p[1]%2==0])
# 14 πλαίσιο: k τραπέζια ανά πλευρά, μακριά >10
print('14',4*max(k for k in range(1,60,2) if (k+1)//2*10<105))
# 15
print('15',[(a,m) for m in range(2,100) for a in range(1,2023) if m*a+m*(m-1)//2==2022])
# 16 χελώνα
def ways(top):
    res=set()
    def go(pos,seq):
        for step in (3,2):
            p=min(pos+step,top); s2=seq+[p]
            if p==top: res.add(tuple(s2)); continue
            go(p-1,s2+[p-1])
    go(0,[]); return res
print('16',len(ways(3)),len(ways(6)),sorted(''.join(map(str,w)) for w in ways(6)))
# 17
print('17',[d for d in range(1,31) if d+9>22 and d+22>9 and 9+22>d])
# 18 σπηλιά
G=[".....###.....","..#...#...#..",".###.....###.","..#########..","...#.R#B.#...","#.....#.....#"]
start=(4,5); end=(4,7); cnt=0
def dfs(p,vis):
    global cnt
    if p==end: cnt+=1; return
    r,c=p
    for q in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)):
        if 0<=q[0]<6 and 0<=q[1]<13 and G[q[0]][q[1]]!='#' and q not in vis:
            dfs(q,vis|{q})
dfs(start,{start}); print('18',cnt)
# 19
r,d=6,3; seg=r*r*math.acos(d/r)-d*math.sqrt(r*r-d*d); print('19',36*math.pi-seg, 24*math.pi+9*math.sqrt(3))
