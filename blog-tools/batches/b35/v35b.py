import itertools, math
from fractions import Fraction as F
# 6 graph degrees: vertex i degree i+1 for i<6, vertex 6 free
pairs=list(itertools.combinations(range(7),2));res=set()
def rec(k,deg):
    if k==len(pairs):
        if deg[:6]==[1,2,3,4,5,6]: res.add(deg[6])
        return
    a,b=pairs[k]
    rec(k+1,deg)
    if a<6 and deg[a]>=a+1: return
    if b<6 and deg[b]>=b+1: return
    deg[a]+=1;deg[b]+=1;rec(k+1,deg);deg[a]-=1;deg[b]-=1
rec(0,[0]*7);print('pingpong7',res)
# 7 cards: exact enumeration: ordered 3 distinct cards, each shows random side
cards=[(s,n) for s in 'SDHC' for n in range(1,5)]
num=F(0);den=F(0)
for A,B,Cc in itertools.permutations(cards,3):
    for sides in itertools.product((0,1),repeat=3):
        shown=[(A,B,Cc)[i][1] if sides[i] else (A,B,Cc)[i][0] for i in range(3)]
        if shown==[2,'H',2]:
            den+=1
            if A[0]=='H' or Cc[0]=='H': num+=1
print('cards',num/den)
# 8 spiral
segs=[100]+[k for k in range(99,0,-1) for _ in (0,1)]
print('turns',len(segs)-1,sum(segs))
c=0
for i,s in enumerate(segs):
    if c+s>=5000: print('5000th tile in segment',i+1,'turns before',i,'(at end of seg?)',c+s==5000);break
    c+=s
# 10 zap BFS
from collections import deque
start=(F(3),F(1),F(4));seen={start};q=deque([(start,0)]);found=False
while q:
    t,dpt=q.popleft()
    if sum(t)==0: found=True;print('zap found',t,dpt);break
    if dpt>=12: continue
    for i,j in ((0,1),(0,2),(1,2)):
        m=(t[i]+t[j])/2;u=list(t);u[i]-=m;u[j]-=m;u=tuple(u)
        if u not in seen: seen.add(u);q.append((u,dpt+1))
print('zap reachable states',len(seen),'found',found)
# 11 partitions of 100: odd number of parts vs odd largest part
from functools import lru_cache
@lru_cache(None)
def P(n,k,par):  # partitions of n into parts <=k with number of parts parity par
    if n==0: return 1 if par==0 else 0
    return sum(P(n-p,p,par^1) for p in range(1,min(n,k)+1))
odd_parts=P(100,100,1)
odd_first=sum(P(100-f,f,0)+P(100-f,f,1) for f in range(1,101,2))
print('donuts odd days',odd_parts,'odd first',odd_first, 40+25+25+8+2)
# 12 rabbit
d=0;k=0;seq=[35,15,61]
while d<20240: d+=seq[k%3];k+=1
print('rabbit jumps',k,'last leg',['L','R','B'][(k-1)%3])
# 13 candies both orientations
for o in (1,-1):
    a=[4,6,8,4,6,8]
    for _ in range(2012):
        b=[a[i]//2 + a[(i-o)%6]//2 for i in range(6)]  # keep half, receive half from neighbour
        a=[x-1 if x%2 else x for x in b]
    print('candies',o,a)
# 14 derangements
print('derang5',sum(1 for p in itertools.permutations(range(5)) if all(p[i]!=i for i in range(5))))
# 16 M
s=''.join(str(n) for n in range(1,10000) if '3' not in str(n));print('M digits',len(s),'mod3',sum(map(int,s))%3)
# 17 phone
best=None
for n in range(999999,99999,-1):
    ds=sorted(str(n))
    ok2=any(sorted(f'{a}{a+1}{a+2}')==ds for a in range(10,98))
    ok3=any(sorted(f'{a}{a+1}')==ds for a in range(100,999))
    if ok2 and ok3: best=n;break
print('phone6',best)
print('chem',F(math.comb(6,3)-2,math.comb(9,3)))
