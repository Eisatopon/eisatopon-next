import itertools, random, networkx as nx
from scipy.optimize import milp, LinearConstraint, Bounds
import numpy as np
# 0 zebra graph
V=[(r,c) for r in range(8) for c in range(8)];idx={v:i for i,v in enumerate(V)}
G=nx.Graph()
for (r,c) in V:
    for dr,dc in [(3,2),(2,3)]:
        for sr in (1,-1):
            for sc in (1,-1):
                q=(r+sr*dr,c+sc*dc)
                if q in idx: G.add_edge((r,c),q)
print('zebra connected',nx.is_connected(G),'components',[len(c) for c in nx.connected_components(G)])
inner=[(r,c) for r,c in V if 2<=r<=5 and 2<=c<=5]
print('inner neighbors all outer?',all(not(2<=a<=5 and 2<=b<=5) for v in inner for (a,b) in G[v]))
outer_inner_corner=[(r,c) for r,c in V if (r in(0,1,6,7)) and (c in (0,1,6,7))]
# Hall-type: find set S of independent vertices with |N(S)|<|S| -> no Ham cycle
# check classic: inner 16 squares neighbors
N=set(u for v in inner for u in G[v]);print('inner',len(inner),'their neighbours',len(N))
# 1 cut: random test of the four staircase orderings
def orders():
    rm=[(r,c) for r in range(8) for c in range(8)]
    rm2=[(r,7-c) for r in range(8) for c in range(8)]
    cm=[(r,c) for c in range(8) for r in range(8)]
    cm2=[(7-r,c) for c in range(8) for r in range(8)]
    return [rm,rm2,cm,cm2]
O=orders()
for t in range(100000):
    a=[1]*32+[-1]*32;random.shuffle(a);g={V[i]:a[i] for i in range(64)}
    ok=False
    for o in O:
        s=0
        for k in range(63):
            s+=g[o[k]]
            if s==0: ok=True;break
        if ok:break
    assert ok
print('cut ok 1e5')
# 2 flowers
from fractions import Fraction as F
print('flowers',[(x,y) for x in range(1,200) for y in range(1,10) if F(12*y,x)-F(24,x+10)==F(4,5)])
# 3 shoes brute force
best=0
def dfs(kids,shoes):
    global best
    if kids and shoes and max(shoes)<min(kids): best=max(best,len(shoes))
    for k in kids:
        for s in shoes:
            if s>=k: dfs(kids-{k},shoes-{s})
from functools import lru_cache
@lru_cache(None)
def f(kids,shoes):
    b=len(shoes) if (kids and max(shoes)<min(kids)) else 0
    for k in kids:
        for s in shoes:
            if s>=k: b=max(b,f(kids-{k},shoes-{s}))
    return b
print('shoes',f(frozenset(range(1,11)),frozenset(range(1,11))))
# 7 squarland
for n in range(2,60):
    for a2 in range(1,200):
        a=a2/2
        if abs(4*a-(a+2*(n-1)))<1e-9:
            m=sum((a+2*i)**2 for i in range(n))/n
            if abs(m-116)<1e-9: print('squarland n',n,'a',a,'max',a+2*(n-1))
# 8 jars
res=[]
for c in itertools.combinations(range(14,72),5):
    if sum(c)==250-72-13: res.append(max(c))
print('jar2 max',max(res),'min',min(res),'diff',max(res)-min(res))
# 9 circles
sol=set()
for p in itertools.permutations(range(1,10)):
    a1,b12,a2,b23,a3,b34,a4,b45,a5=p
    if a1+b12==11 and b12+a2+b23==11 and b23+a3+b34==11 and b34+a4+b45==11 and b45+a5==11: sol.add(a3)
print('X',sol)
# 13 truck
print('truck d',(4-12+2/3)*0 + (12+2/3-4)/((18-(12+2/3))/40))
# 18 coins: question = membership in 3-set
def solvable(C,q):
    if len(C)<=1: return True
    if q==0: return False
    for T in itertools.combinations(range(5),3):
        y=C&set(T);n=C-set(T)
        if y and n and solvable(y,q-1) and solvable(n,q-1): return True
    return False
print('coins 3 q',solvable(set(range(5)),3),'2 q',solvable(set(range(5)),2))
