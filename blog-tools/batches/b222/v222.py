import itertools, math, random
from fractions import Fraction as F
# 1 Alberto
def stm(n):
    d=str(n)
    return ['2' in d, n>50, n%2==0, n<30, n%3==0, '7' in d]
for mode in ('blocks','sliding'):
    sol=[]
    for n in range(10,100):
        s=stm(n)
        if mode=='blocks': ok=all(sum(not x for x in s[i:i+3])==1 for i in (0,3))
        else: ok=all(sum(not x for x in s[i:i+3])==1 for i in range(4))
        if ok: sol.append((n,sum(map(int,str(n)))))
    print('#1',mode,sol)
# 2 bridge BFS
import heapq
T={'A':1,'B':2,'C':5,'D':10}
start=(frozenset('ABCD'),0); goal=(frozenset(),1)
dist={start:0}; pq=[(0,start)]
while pq:
    d,(L,side)=heapq.heappop(pq)
    if (L,side)==goal: print('#2',d); break
    here=L if side==0 else frozenset('ABCD')-L
    for k in (1,2):
        for g in itertools.combinations(here,k):
            c=max(T[x] for x in g)
            nl=L-set(g) if side==0 else L|set(g)
            st=(frozenset(nl),1-side)
            if d+c<dist.get(st,1e9): dist[st]=d+c; heapq.heappush(pq,(d+c,st))
# 3
tr=[(a,b,c) for a in range(1,2451) for b in range(a,2451) if 2450%(a*b)==0 for c in [2450//(a*b)] if c>=b]
from collections import Counter
cnt=Counter(sum(t) for t in tr)
amb=[t for t in tr if cnt[sum(t)]>1 and sum(t)%4==0]
print('#3 ambiguous',amb)
# 4
for k in range(0,10):
    st=[k>=4, k<=3, k>=1]
    if sum(st)==1: print('#4',k)
# 6
W=[101,102,103,104,105,106]; c=0;t=0
for L in itertools.combinations(W,3):
    R=[w for w in W if w not in L]; t+=1
    heavy=L if sum(L)>sum(R) else R
    c+=106 in heavy
print('#6',F(c,t))
# 8
rare=set()
for a in range(100,1000):
    for b in range(10,100):
        if a//b>=0 and a%b==(a//b)**5: rare.add(a)
print('#8',len(rare))
# 9
r=(5*math.pi+math.sqrt(25*math.pi**2+800*math.pi))/(2*math.pi); print('#9 r<',r,'d<',2*r)
# 10 random check: inside hull iff max angular gap < 180
from math import atan2,pi
def inside_hull(pts):
    # point origin inside convex hull? use LP-ish: check via angles of hull - use cross-product test against all triangles
    for a,b,c in itertools.combinations(pts,3):
        def cr(p,q): return p[0]*q[1]-p[1]*q[0]
        s1=cr(a,b);s2=cr(b,c);s3=cr(c,a)
        if (s1>0 and s2>0 and s3>0) or (s1<0 and s2<0 and s3<0): return True
    return False
bad=0
for _ in range(3000):
    pts=[(random.uniform(-1,1),random.uniform(-1,1)) for _ in range(random.randint(3,7))]
    angs=sorted(atan2(y,x) for x,y in pts)
    gaps=[angs[i+1]-angs[i] for i in range(len(angs)-1)]+[angs[0]+2*pi-angs[-1]]
    if (max(gaps)<pi)!=inside_hull(pts): bad+=1
print('#10 mismatches',bad)
# 11
cnt=0
for a in range(1,180):
    for b in range(1,180-a):
        c=180-a-b
        if max(a,b,c)>=90: continue
        A=sorted([a,b,c])
        near_right=any(abs(x-90)<=15 for x in A)
        near_iso=any(abs(A[i]-A[j])<=15 for i in range(3) for j in range(i+1,3))
        if not (near_right or near_iso): cnt+=1
print('#11 counterexamples (integer)',cnt)
# 14
print('#14',F(152*51-152*41,16))
# 15
def s(n): return sum(map(int,str(n)))
P=[(n,n+1) for n in range(10000,99999) if s(n)+s(n+1)==62]
print('#15 pairs',len(P),P[:10])
yes=[p for p in P if 35 in (s(p[0]),s(p[1]))]; no=[p for p in P if 35 not in (s(p[0]),s(p[1]))]
print('#15 yes',yes,'no',len(no))
# 19
L='ABCD'
for ans in itertools.product(L,repeat=5):
    a=dict(zip(range(1,6),ans))
    def q1():
        first=[i for i in range(1,6) if a[i]=='C']
        opt={'A':2,'B':3,'C':4,'D':5}[a[1]]
        return bool(first) and first[0]==opt
    def q2():
        pairs=[i for i in range(1,5) if a[i]==a[i+1]]
        opt={'A':1,'B':2,'C':3,'D':4}[a[2]]
        return pairs==[opt]
    def q3(): return sum(x=='A' for x in ans)=={'A':0,'B':1,'C':2,'D':3}[a[3]]
    def q4(): return a[4]==a[{'A':5,'B':1,'C':2,'D':3}[a[4]]]
    def q5(): return a[5]==a[5]
    if q1() and q2() and q3() and q4() and q5(): print('#19',ans)
