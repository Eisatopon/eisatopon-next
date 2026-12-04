import itertools,math,sys
from fractions import Fraction as F
sys.setrecursionlimit(10000)
# 0 squared rectangle 65x47 packing
S=[25,24,23,22,19,17,11,6,5,3]; W,H=65,47
assert sum(s*s for s in S)==W*H
grid=[[0]*W for _ in range(H)]
def first_empty():
    for y in range(H):
        for x in range(W):
            if not grid[y][x]: return x,y
def fits(x,y,s):
    if x+s>W or y+s>H: return False
    return all(not grid[y+j][x+i] for j in range(s) for i in range(s))
def put(x,y,s,v):
    for j in range(s):
        for i in range(s): grid[y+j][x+i]=v
sol=[]
def solve(rem):
    if not rem: return True
    x,y=first_empty()
    for s in list(rem):
        if fits(x,y,s):
            put(x,y,s,s); rem.remove(s); sol.append((s,x,y))
            if solve(rem): return True
            rem.add(s); sol.pop(); put(x,y,s,0)
    return False
print('0 tiling 65x47:',solve(set(S)),sol)
# 1
print('1',max(15,12,9,(15+12+9+1)//2))
# 2 train graph
E=[('O','P'),('P','Q'),('Q','R'),('R','S'),('R','T'),('T','X'),('U','V'),('V','W'),('W','X'),('X','Y'),('Y','Z')]
adj={}
for a,b in E: adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
V=sorted(adj)
from heapq import heappush,heappop
# state (pos, visited frozenset, counts tuple) -> min number of stations visited >1 ; use Dijkstra on (pos,visited,multi set)
best=None
import collections
start=[(0,v,frozenset([v]),frozenset()) for v in V]
pq=list(start); seen=set()
import heapq; heapq.heapify(pq)
while pq:
    c,p,vis,multi=heapq.heappop(pq)
    key=(p,vis,multi)
    if key in seen: continue
    seen.add(key)
    if len(vis)==len(V): best=c;break
    for q in adj[p]:
        if q in vis:
            nm=multi|{q}; nc=len(nm)
        else: nm=multi; nc=c
        heapq.heappush(pq,(len(nm),q,vis|{q},nm))
print('2',best)
# 5
M=60;Wm=48;print('5',M+Wm,(Wm-30)/2,0.6*M/4)
# 6
D=[2,5,6,8,9,15,17,20,22]; ks=set()
for a,b,c in itertools.combinations(range(1,22),3):
    d=sorted(y-x for x,y in itertools.combinations([0,a,b,c,22],2))
    for k in range(9,16):
        if d==sorted(D+[k]): ks.add(k)
print('6',ks)
# 7 Feynman
sols=[]
for A in range(10):
  for d in range(100,1000):
    ds=str(d)
    if ds[1]!=str(A) or str(A) in ds[0]+ds[2]: continue
    for q in range(1000,10000):
        qs=str(q)
        if qs[2]!=str(A) or str(A) in qs[0]+qs[1]+qs[3]: continue
        N=d*q; ns=str(N)
        if len(ns)!=7 or ns[4]!=str(A) or str(A) in ns[:4]+ns[5:]: continue
        p1=str(d*int(qs[0])); p2=str(d*int(qs[1])); p3=str(d*A); p4=str(d*int(qs[3]))
        if not(len(p1)==4 and p1[2:]==str(A)*2 and str(A) not in p1[:2]): continue
        if not(len(p2)==3 and p2[2]==str(A) and str(A) not in p2[:2]): continue
        if not(len(p3)==4 and p3[1]==str(A) and str(A) not in p3[0]+p3[2:]): continue
        if not(len(p4)==4 and str(A) not in p4): continue
        sols.append((N,d,q,p1,p2,p3,p4))
print('7',sols)
# 9
from math import comb
def atleast(k,n): return sum(comb(n,i)*F(1,6)**i*F(5,6)**(n-i) for i in range(k,n+1))
print('9',[float(atleast(k,6*k)) for k in (1,2,3)])
# 10 Poisson
print('10',(1+math.exp(-40))/2)
print('11',int(1000**.5),[i*i for i in range(1,32)][-1])
a=F(16);b=F(12); assert 3*a==4*b and 4*a+5*b==124; print('12',3*a)
print('15',F(8,26))
h=math.sqrt(50**2-14**2); L2=46+math.sqrt(80**2-h*h); print('16',h,L2,L2-60)
# 17 josephus starting by removing first
def surv(n):
    c=list(range(1,n+1)); i=0
    while len(c)>1:
        c.pop(i); i%=len(c); i=(i+1)%len(c)
    return c[0]
for n in range(1,65):
    k=1<<(n.bit_length()-1); m=n-k
    pred= n if m==0 else 2*m
    assert surv(n)==pred,(n,surv(n),pred)
print('17 formula ok: survivor = 2m (n=2^k+m, m>0), or n if power of two')
