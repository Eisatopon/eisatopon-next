import math, random, datetime, itertools
from fractions import Fraction as F
# 0
print('#0',2*math.pi*1.8)
# 3
random.seed(1); N=2_000_000; s=0; c=0
def pt():
    while True:
        x,y=random.uniform(-1,1),random.uniform(-1,1)
        if x*x+y*y<=1: return x,y
for _ in range(N):
    a=pt();b=pt(); d=math.dist(a,b); s+=d; c+=d<1
print('#3 MC',s/N,c/N,'exact',128/(45*math.pi),1-3*math.sqrt(3)/(4*math.pi))
# 5 order-6 Latin squares: any with orthogonal mate (6 disjoint transversals)?
n=6
def reduced():
    sq=[[None]*n for _ in range(n)]
    for j in range(n): sq[0][j]=j
    for i in range(n): sq[i][0]=i
    cells=[(i,j) for i in range(1,n) for j in range(1,n)]
    def rec(k):
        if k==len(cells): yield [r[:] for r in sq]; return
        i,j=cells[k]
        used=set(sq[i][:j])|{sq[r][j] for r in range(i)}
        for v in range(n):
            if v not in used:
                sq[i][j]=v; yield from rec(k+1); sq[i][j]=None
    yield from rec(0)
def transversals(L):
    res=[]
    def rec(i,cols,syms,path):
        if i==n: res.append(tuple(path)); return
        for j in range(n):
            if j not in cols and L[i][j] not in syms:
                rec(i+1,cols|{j},syms|{L[i][j]},path+[j])
    rec(0,frozenset(),frozenset(),[])
    return res
def has_mate(L):
    T=transversals(L)
    # need 6 disjoint transversals covering all cells; disjoint = differ in every row
    T0=[t for t in T if t[0]==0]
    def rec(chosen,start):
        if len(chosen)==n: return True
        k=len(chosen)
        for t in T:
            if t[0]!=k: continue
            if all(all(t[r]!=c[r] for r in range(n)) for c in chosen):
                if rec(chosen+[t],0): return True
        return False
    return rec([],0)
cnt=0; mates=0
for L in reduced():
    cnt+=1
    if has_mate(L): mates+=1
print('#5 reduced squares',cnt,'with mate',mates)
# 6
sq={i*i for i in range(2,9)}
adj={a:[b for b in range(1,33) if b!=a and a+b in sq] for a in range(1,33)}
cycles=set()
def dfs(path,used):
    if len(path)==32:
        if path[0]+path[-1] in sq:
            c=path[:]; k=c.index(1); c=c[k:]+c[:k]
            if c[1]>c[-1]: c=[c[0]]+c[1:][::-1]
            cycles.add(tuple(c))
        return
    for b in adj[path[-1]]:
        if b not in used:
            used.add(b); path.append(b); dfs(path,used); path.pop(); used.remove(b)
dfs([1],{1})
print('#6 cycles',len(cycles),list(cycles)[:2])
# 8
x=F(84); print('#8',x/6+x/12+x/7+5+x/2+4==x)
# 9 ping pong: 17 games, sequences
res=set()
def sim(seq_losers):
    pass
for first in [('A','B'),('A','C'),('B','C')]:
    for outcomes in itertools.product([0,1],repeat=17):
        p=list(first); out={'A','B','C'}-set(p); out=out.pop()
        games={'A':0,'B':0,'C':0}; log=[]
        for o in outcomes:
            for q in p: games[q]+=1
            w=p[o]; l=p[1-o]; log.append((tuple(sorted(p)),w))
            p=[w,out]; out=l
        if games=={'A':12,'B':8,'C':14} and all('A' in g for g,_ in log[-7:]):
            res.add(log[3])
print('#9 game4',res)
# 11
sols=[]
for m in range(1,10):
  if m*(m-1)//2!=6: continue
  for w in range(1,10):
    for k in range(1,min(m,w)+1):
        if w*(w-1)//2+w*m-k==12: sols.append((m,w,k))
print('#11',sols)
# 12
out=[]
for y in range(1900,2000):
    for mo in (1,6,7):
        d=datetime.date(y,mo,27)
        if d.weekday()>=5:
            d8=datetime.date(y+8,mo,27)
            if d8.weekday()==0: out.append((d,d.strftime('%a'),d8))
print('#12',out)
# 15
print('#15',sum(1 for n in range(0,2025) if ((3**(n+1)-1)//2)%7==0))
# 16 hats
from itertools import product as P
worlds=[w for w in P('BW',repeat=3) if w.count('W')<=2]  # back,mid,front
k1=[w for w in worlds if not len({v for v in worlds if v[1:]==w[1:]} and {v[0] for v in worlds if v[1:]==w[1:]})==1]
k1=[w for w in worlds if len({v[0] for v in worlds if v[1:]==w[1:]})>1]
k2=[w for w in k1 if len({v[1] for v in k1 if v[2]==w[2]})>1]
print('#16 front colors',{w[2] for w in k2})
# 18
r=10/(1+math.sqrt(2)); s=r/2; print('#18 diameter',2*s, 10*(math.sqrt(2)-1))
