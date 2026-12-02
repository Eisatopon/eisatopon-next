from fractions import Fraction as F
from itertools import product
import math
# 0
print('0',F(9,63))
# 5 sum & product
pairs=[(x,y) for x in range(2,100) for y in range(x+1,100) if x+y<100]
from collections import defaultdict
byP=defaultdict(list);byS=defaultdict(list)
for x,y in pairs: byP[x*y].append((x,y));byS[x+y].append((x,y))
s1=[p for p in pairs if len(byP[p[0]*p[1]])>1]
S_knew={s for s,l in byS.items() if all(len(byP[a*b])>1 for a,b in l)}
s2=[p for p in s1 if p[0]+p[1] in S_knew]
cntP=defaultdict(list)
for p in s2: cntP[p[0]*p[1]].append(p)
s3=[p for p in s2 if len(cntP[p[0]*p[1]])==1]
cntS=defaultdict(list)
for p in s3: cntS[p[0]+p[1]].append(p)
print('5',[p for p in s3 if len(cntS[p[0]+p[1]])==1])
# 8 min liars at round table of k, cyclic constraints
def minliars(k):
    best=None
    for a,b in product('TL',repeat=2):
        # dp over positions with first two fixed
        dp={(a,b):(a=='L')+(b=='L')}
        for i in range(2,k):
            nd={}
            for (x,y),v in dp.items():
                for z in 'TL':
                    ok=(x!=z) if y=='T' else (x==z)
                    if ok:
                        key=(y,z);val=v+(z=='L')
                        if val<nd.get(key,1e9): nd[key]=val
            dp=nd
        for (x,y),v in dp.items():
            ok1=(x!=a) if y=='T' else (x==a)
            ok2=(y!=b) if a=='T' else (y==b)
            if ok1 and ok2: best=v if best is None else min(best,v)
    return best
res=[(k,minliars(k)) for k in range(1001,1011)]
print('8',res, 'max truth',max(2017-m for k,m in [(k,minliars(k)) for k in range(1001,2018) ] if m is not None))
# 11
print('11',[n*(n+1)*(n+2) for n in range(1,7)],100*101*102)
# 12 BFS river: state (children left, adults left, boat side)
from collections import deque
start=(3,2,0);D={start:0};q=deque([start])
while q:
    c,a,s=q.popleft()
    if (c,a,s)==(0,0,1): print('12',D[(c,a,s)]);break
    loads=[(k,0) for k in (1,2,3)]+[(0,1)]
    for dc,da in loads:
        if s==0 and dc<=c and da<=a: n=(c-dc,a-da,1)
        elif s==1 and dc<=3-c and da<=2-a: n=(c+dc,a+da,0)
        else: continue
        if n not in D: D[n]=D[(c,a,s)]+1;q.append(n)
# 14
print('14',[(b,30-b) for b in range(0,31,2) if 30-b==b//2])
# 16
print('16',[(p,3193//p) for p in range(1,50) if 3193%p==0])
# 17
sol=[]
for a in range(2,17):
  for b in range(a+1,17):
    for c in range(b+1,17):
      for d in range(c+1,17):
        if (d-1)**2==(a-1)**2+(b-1)**2+(c-1)**2 and (d+1)**2+(a+1)**2==(b+1)**2+(c+1)**2: sol.append((a,b,c,d))
print('17',sol)
# 2 Hamming
print('2',2**105>=2**91*106, 2**14)
