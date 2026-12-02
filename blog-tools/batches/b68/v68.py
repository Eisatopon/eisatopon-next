import itertools,math,heapq
from fractions import Fraction as F
print('0',[g for g in range(12) if math.gcd(g,12)==1])
# 1 hex tiles: perfect matchings of 6 sides
def matchings(items):
  if not items: yield [];return
  a=items[0]
  for i in range(1,len(items)):
    b=items[i];rest=items[1:i]+items[i+1:]
    for m in matchings(rest): yield [(a,b)]+m
Ms=[frozenset(frozenset(p) for p in m) for m in matchings(list(range(6)))]
rot=lambda m,r:frozenset(frozenset((x+r)%6 for x in p) for p in m)
orb=set(frozenset(rot(m,r) for r in range(6)) for m in Ms)
print('1 tiles',len(orb),'orientations',len(Ms),[len(o) for o in orb])
sq=[frozenset(frozenset(p) for p in m) for m in matchings(list(range(4)))]
print('1 square check',len(set(frozenset(frozenset(frozenset((x+r)%4 for x in p) for p in m) for r in range(4)) for m in sq)),len(sq))
# 3
t=[100,50,20,10];start=(frozenset(range(4)),0);dist={start:0};pq=[(0,0,start)];c=0
while pq:
  d,_,s=heapq.heappop(pq);L,side=s
  if not L and side==1: print('3',d);break
  here=L if side==0 else frozenset(range(4))-L
  for k in (1,2):
    for g in itertools.combinations(here,k):
      nL=L-set(g) if side==0 else L|set(g);st=(frozenset(nL),1-side);nd=d+max(t[i] for i in g)
      if nd<dist.get(st,1e9):dist[st]=nd;c+=1;heapq.heappush(pq,(nd,c,st))
# 4
m,n=4,2023;print('4',sum(k*(m-k)*(n-k) for k in range(1,m)))
# brute check small
def sqcount(m,n):
  P={(x,y) for x in range(n) for y in range(m)};c=0
  for a in P:
    for b in P:
      if a<b:
        dx,dy=b[0]-a[0],b[1]-a[1];c3=(b[0]-dy,b[1]+dx);d=(a[0]-dy,a[1]+dx)
        if c3 in P and d in P:c+=1
  return c//2
print('4 check',sqcount(4,9),sum(k*(4-k)*(9-k) for k in range(1,4)))
# 5 Catalan
print('5',math.comb(10,5)//6)
# 7
for nn in range(1,12,2):
  blk=sum(2*k+1 for k in range(1,nn+1,2));wh=sum(2*k+1 for k in range(0,nn+1,2) if k<nn+1 and k%2==0 and k<=nn-1)
  print('7',nn,F(blk,(nn+1)**2),F(wh,(nn+1)**2))
# 10
for p in itertools.permutations(range(10),4):
  M,A,T,H=p
  if M and 1000*M+200*A+30*T+4*H==7906: print('10',p,sum(p))
# 12 ant: unfold box; use known nets via brute force rectangles? compute candidates known
cands={'shown':1+30+11,'floor/ceiling+ walls':math.hypot(30+1+11,0)}
# Dudeney known unfoldings for room 30x12x12 with points 1 from ceiling/floor, centered: 
L,W,Hh=30,12,12
c1=math.hypot(L+1+11,0) # 42
c2=math.hypot(W/2+L+W/2, (Hh-1)+ (1)+0)  # via side wall: 
c3=math.hypot(1+L+11, W/2+W/2)  # ceiling, side wall?? 
c4=math.hypot(W/2+Hh+W/2, 1+L+1)  # 
print('12',c1,c3,c4,math.hypot(32,24))
# 13
t1=F(2023,1)/(F(68)+F(51));print('13',t1)
# 15
for a in range(1,10):
  for b in range(0,10):
    v=(100*b+a)-(10*a+b)
    if b==0 or v<=0: continue
    x=100*b+a+2*v
    if x<1000 and x//100==b and x%10==a and (x//10)%10!=0: print('15',10*a+b,100*b+a,x,v)
# 16
for p in itertools.permutations(range(10),3):
  J,E,P=p
  if J==0: continue
  n=1000*J+110*E+P;s=str(n*n)
  if len(s)==7 and s[1]==s[2]==s[4]==s[5]==str(E) and s[6]==str(P) and s[0]==s[3] and s[0] not in (str(J),str(E),str(P)): print('16',n,n*n)
# 17 sum-product (Γ=product, A=sum), 1<x<=y, x+y<100
def isprime(k): return k>1 and all(k%d for d in range(2,int(k**.5)+1))
pairs=[(x,y) for x in range(2,100) for y in range(x,100) if x+y<100]
from collections import defaultdict
byP=defaultdict(list);byS=defaultdict(list)
for p in pairs: byP[p[0]*p[1]].append(p);byS[sum(p)].append(p)
S1=[s for s in byS if all(len(byP[x*y])>1 for x,y in byS[s])]
P2=[p for p in pairs if sum(p) in S1 and sum(1 for q in byP[p[0]*p[1]] if sum(q) in S1)==1]
S3=[s for s in S1 if sum(1 for p in byS[s] if p in P2)==1]
print('17',[p for p in P2 if sum(p) in S3])
# 19 sushi
cnt=0
for perm in itertools.permutations(range(8)):
  d=[(perm[i]-i)%8 for i in range(8)]
  if max(d.count(r) for r in range(8))<=3: cnt+=1
print('19',cnt,cnt//8,cnt%8)
