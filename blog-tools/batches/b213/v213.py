from itertools import permutations, product
import math
from collections import deque
# 2 fewest signs
d='987654321'; best={}
for ops in product(['','+','-'],repeat=8):
    e=''.join(d[i]+ops[i] for i in range(8))+d[8]
    if eval(e)==100:
        k=sum(o!='' for o in ops); best.setdefault(k,[]).append(e)
print('#2',min(best),best[min(best)])
# 3
from fractions import Fraction as F
print('#3',sum(1 for k in range(0,800) if 0< (k+F(1,12))/719 <1))
# 4
sols=[]
for p in permutations(range(1,10)):
    g=[p[0:3],p[3:6],p[6:9]]
    if [sum(r) for r in g]==[16,17,12] and [sum(g[i][j] for i in range(3)) for j in range(3)]==[14,18,13] and g[0][0]+g[1][1]+g[2][2]==15:
        s8=g[0][2]+g[1][1]+g[2][0]
        sols.append((g,s8))
print('#4',sols)
# 5
for k in range(1,10):
    x=k*k
    if x%2: continue
    S=x*x+2*x+(x+2)+(x-2)+x//2+k
    print('#5 x',x,'S',S)
# 10
print('#10',sorted({(n*(n+1)//2)%10 for n in range(1,1000)}), [(n*(n+1)//2)%10 for n in range(1,21)])
# 11 x=a.b, two digits; show units and tenths of x^3
res=[]
for k in range(1,100):
    x=F(k,10); c=x**3
    shown=(math.floor(c*10))%100
    if shown==k: res.append(float(x))
print('#11 decimals',res)
res2=[n for n in range(10,100) if (n**3)%10==n%10 and False]
# 12 knights BFS
sq=[(c,r) for r in range(4) for c in range(3)]
idx={s:i for i,s in enumerate(sq)}
nb={i:[idx[(c+dc,r+dr)] for dc,dr in [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)] if (c+dc,r+dr) in idx] for i,(c,r) in enumerate(sq)}
W=frozenset(idx[(c,0)] for c in range(3)); B=frozenset(idx[(c,3)] for c in range(3))
start=(W,B); goal=(B,W)
def bfs(single=True):
    dist={start:0}; q=deque([start])
    while q:
        s=q.popleft()
        if s==goal: return dist[s]
        w,b=s; occ=w|b
        for side in (0,1):
            pcs=s[side]
            for p in pcs:
                # single move
                for t in nb[p]:
                    if t in occ: continue
                    ns=list(s); ns[side]=pcs-{p}|{t}; ns=tuple(ns)
                    if ns not in dist: dist[ns]=dist[s]+1; q.append(ns)
print('#12 single knight moves',bfs())
# 16
best=None
for a in range(1,50):
    if 2016%(a*a): continue
    cd=-2016//(a*a); e=F(a*a,2016)
    if e.denominator==1: continue
    pairs=[(c,cd//c) for c in range(-abs(cd),abs(cd)+1) if c and cd%c==0 and c<cd//c and len({a,-a,c,cd//c,e})==5]
    print('#16 a',a,'e',e,'pairs',pairs)
# 17
groups=[([7,4,9,12,6],[10,3,14,5,1],0),([9,3,13,8,5],[15,11,12,4,10],1),([10,4,15,9,6],[13,8,7,11,14],1)]
ans=[]
for ball in range(1,16):
    for dlt in (1,-1):
        ok=True
        for L,R,res in groups:
            w=(dlt if ball in R else 0)-(dlt if ball in L else 0)
            r=0 if w==0 else (1 if w>0 else -1)
            if r!=res: ok=False
        if ok: ans.append((ball,'heavy' if dlt>0 else 'light'))
print('#17',ans)
# 18
print('#18',[n for n in range(10,100) if n+(n//10)*(n%10)+(n//10+n%10)+abs(n//10-n%10)==100])
# 19
L=[0]*101
for s in range(1,101):
    for k in range(s,101,s): L[k]^=1
print('#19',[i for i in range(1,101) if L[i]])
# 14
t=math.cos(math.radians(30))/6; off=0.5-3*t; print('#14 nm',off, off*1852)
# 15
a,b,c=2,15,1; r=[3,a,b,c,6]
while len(r)>0: print('#15',r); r=[x+y for x,y in zip(r,r[1:])] if len(r)>1 else []
