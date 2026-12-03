import itertools, heapq
from fractions import Fraction as F
# 4 bridge
times=(1,3,6,8,12)
start=(frozenset(range(5)),0)
dist={start:0};pq=[(0,start)]
while pq:
    d,(L,side)=heapq.heappop(pq)
    if d>dist[(L,side)]: continue
    if not L: print('4 bridge min',d);break
    if side==0:
        for c in itertools.combinations(L,2) if len(L)>=2 else [tuple(L)]:
            ns=(L-set(c),1);nd=d+max(times[i] for i in c)
            if nd<dist.get(ns,1e9): dist[ns]=nd;heapq.heappush(pq,(nd,ns))
    else:
        R=frozenset(range(5))-L
        for c in R:
            ns=(L|{c},0);nd=d+times[c]
            if nd<dist.get(ns,1e9): dist[ns]=nd;heapq.heappush(pq,(nd,ns))
# 8 liars
for v in itertools.product([0,1],repeat=5):
    A,B,G,D,E=v
    st=[all(v), (A and B and not G and not D and not E), (not A and not B), ((not G) or E), (5-sum(v))%2==1]
    if all(bool(x)==bool(y) for x,y in zip(v,st)): print('8 truth',v)
# 10 oxen
print('10',[(x,y) for x in range(1,100) for y in range(1,100) if x+2==y-2 and y+2==2*(x-2)])
print('11',1/sum(F(1,k) for k in range(1,5)))
N=F(3800,9);print('12',1000-N,N)
# 16 players
for n in range(2,200):
    if 300*n-10*(n*(n+1)//2-1)==300: print('16',n)
# 18
def ds(y): return sum(map(int,str(y)))
from collections import defaultdict
dd=defaultdict(list)
for b in range(1800,2100): dd[b+ds(b)].append(b)
print('18',[(y,bs) for y,bs in sorted(dd.items()) if len(bs)>1 and y>1926][:3], dd[1926])
# 3
print('3',[(15,20,100,95,19)])
