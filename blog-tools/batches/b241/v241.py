import itertools, math, random
from fractions import Fraction as F
# #0
seq=[n for n in range(1,100) for _ in range(n)][:105]; print('#0',seq[-1],sum(1 for x in seq if x%3==0))
# #1
import numpy as np
A=np.zeros((10,10));b=np.arange(1,11)*2.0
for i in range(10): A[i,(i-1)%10]=1;A[i,(i+1)%10]=1
print('#1 rank',np.linalg.matrix_rank(A),np.round(np.linalg.solve(A,b),6))
# #3 chess pieces
def attacks(p,a,occ,W,H):
    x,y=a;res=set()
    if p=='N':
        for dx,dy in [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]: res.add((x+dx,y+dy))
        return res
    if p=='K':
        return {(x+dx,y+dy) for dx in (-1,0,1) for dy in (-1,0,1) if dx or dy}
    dirs=[]
    if p in 'QR': dirs+= [(1,0),(-1,0),(0,1),(0,-1)]
    if p in 'QB': dirs+= [(1,1),(1,-1),(-1,1),(-1,-1)]
    for dx,dy in dirs:
        cx,cy=x+dx,y+dy
        while 0<=cx<W and 0<=cy<H:
            res.add((cx,cy))
            if (cx,cy) in occ: break
            cx+=dx;cy+=dy
    return res
def sols(W,H):
    sq=[(x,y) for x in range(W) for y in range(H)];out=[]
    for pos in itertools.permutations(sq,5):
        occ=dict(zip(pos,'KQBNR'))
        if all(not (attacks(p,a,occ,W,H)&(set(occ)-{a})) for a,p in occ.items()): out.append(occ)
    return out
for W,H in [(4,2),(4,4)]:
    s=sols(W,H); print('#3',W,H,len(s), s[0] if s else None)
# #4
print('#4',[(a,a+k) for a in range(1,1000) for k in range(10) if 10*a+45-(a+k)==2017])
# #5
print('#5',3*math.sqrt(2)/4)
# #7
for _ in range(3):
    a,b=random.randint(-50,50),random.randint(-50,50); s=[a,b]
    for i in range(8): s.append(s[-1]+s[-2])
    assert sum(s)==11*s[6]==55*a+88*b
print('#7 ok')
# #8 secretary n=100
def p(n,r): return F(1,n) if r==0 else F(r,n)*sum(F(1,i-1) for i in range(r+1,n+1))
best=max(range(100),key=lambda r:p(100,r)); print('#8 skip',best,float(p(100,best)))
# #10
import datetime
print('#10',sum(1 for y in range(1901,2001) for m in range(1,13) if datetime.date(y,m,1).weekday()==6), datetime.date(1900,1,1).weekday())
# #12
for k in range(2,8):
    G1=F(21,3*4**(k-2))
    B1=2*G1; Bsum=2*G1; Gsum=G1; kids={'b':[B1],'g':[G1]}
    # build until girl k added
    print('#12 k',k,'G1',G1,'first boy',B1)
# #14 coconuts, morning exact
def ok(N):
    for _ in range(5):
        if N%5!=1: return False
        N=N-1-(N-1)//5
    return N%5==0 and N>0
print('#14',next(N for N in range(1,100000) if ok(N)))
# #16 prisoners: simulate cycle strategy with Alice's one swap
def run(perm):
    n=52
    # Alice: find longest cycle, if >26 swap to split
    seen=[False]*n;cycles=[]
    for i in range(n):
        if not seen[i]:
            c=[];j=i
            while not seen[j]: seen[j]=True;c.append(j);j=perm[j]
            cycles.append(c)
    L=max(cycles,key=len)
    if len(L)>26:
        a,b=L[0],L[26]  # swap contents so cycle splits into 26 and rest
        perm[a],perm[b]=perm[b],perm[a]
    for t in range(n):
        pos=t
        for _ in range(26):
            if perm[pos]==t: break
            pos=perm[pos]
        else: return False
    return True
print('#16',all(run(random.sample(range(52),52)) for _ in range(20000)))
# #19
print('#19',[s for s in range(1,30) if 20*s<500-21*s<=23*(s-1)])
# #2 Bart: statement S="you will shave my head"; Nelson must paint if S true, shave if S false
for act in ('paint','shave'):
    S=(act=='shave'); required='paint' if S else 'shave'; print('#2',act,'consistent' if act==required else 'contradiction')
# #15 min breaks = mn-1 for any strategy (each break +1 piece), brute check small
from functools import lru_cache
@lru_cache(None)
def mb(m,n):
    if m*n==1: return 0
    c=[mb(i,n)+mb(m-i,n)+1 for i in range(1,m)]+[mb(m,j)+mb(m,n-j)+1 for j in range(1,n)]
    assert max(c)==min(c); return min(c)
print('#15',all(mb(m,n)==m*n-1 for m in range(1,7) for n in range(1,7)))
