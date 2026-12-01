import itertools, sympy as sp, networkx as nx
# 1 calculator
c=0
for n in range(100000,1000000):
    if str(n).replace('1','')=='2007': c+=1
print('calc',c)
# 5 eight circles
T1,T2,M1,M2,B1,B2=sp.symbols('T1 T2 M1 M2 B1 B2')
L=2;R=26
eqs=[sp.Eq(T1,(L+M2)/2),sp.Eq(T2,(M1+R)/2),sp.Eq(M1,(L+T2+B2)/3),sp.Eq(M2,(T1+R+B1)/3),sp.Eq(B1,(L+M2)/2),sp.Eq(B2,(M1+R)/2)]
s=sp.solve(eqs);print('circles',s,sum(s.values())+28)
# 7 sand
A=[873451230,873451227,873451213]
print('sand',[D for D in range(873451100,873451400) if sum(abs(a-D) for a in A)==29])
# 13 last two digits: graph mod 100, avoid targets
tg={(11*k)%100 for k in range(10)}
G=nx.DiGraph()
for r in range(100):
    if r in tg: continue
    for d in (54,77):
        s2=(r+d)%100
        if s2 not in tg: G.add_edge(r,s2)
print('cycle avoiding targets:',list(nx.simple_cycles(G))[:3])
# 14 football
teams=5; pairs=list(itertools.combinations(range(5),2)); res=set()
for o in itertools.product(range(3),repeat=10):
    p=[0]*5
    for (a,b),x in zip(pairs,o):
        if x==0:p[a]+=3
        elif x==1:p[b]+=3
        else:p[a]+=1;p[b]+=1
    if p[:4]==[9,4,8,2]: res.add(p[4])
print('football',res)
# 16 wrazy
w=lambda n:'0' not in str(n) and all(n%int(d)==0 for d in str(n))
print('wrazy',sum(w(n) for n in range(10,101)),sum(w(n) for n in range(10,1001)),[n for n in range(10,101) if w(n)])
# 12 herrings BFS parity check small: reachable all-in-one in exactly 30 moves?
from functools import lru_cache
start=(1,)*6
@lru_cache(None)
def reach(state,k):
    if k==0: return max(state)==6
    st=list(state)
    for i in range(6):
        if st[i]:
            for d in (1,-1):
                t=st[:];t[i]-=1;t[(i+d)%6]+=1
                if reach(tuple(t),k-1): return True
    return False
print('herring30',reach(start,30) if False else 'parity', reach(start,9), reach(start,10))
# 19 oranges
x=199
for _ in range(3): x=x-(x/2+0.5)
print('oranges',x)
