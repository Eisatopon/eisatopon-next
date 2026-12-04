import itertools, heapq, math
from fractions import Fraction as F
from functools import lru_cache
# 0
print(0,[(a,b,a*b) for a in range(-50,60) for b in range(-50,60) if a+7+b-5==40 and 2*a+1+3-b==32])
# 2 symbols
sol=[]
for x,y,z,w in itertools.product(range(-5,40),repeat=4):
    if x+2*y+w==31 and z+2*w+x==46 and x+y+2*z==52 and y+w+2*z==47 and 2*x+z+y==48 and 2*y+x+z==40 and 2*w+2*z==50:
        sol.append((x,y,z,w))
print(2,sol,[y+2*w+z for x,y,z,w in sol])
# 3 graph
E=[('S','A',2,'r'),('S','F',5,'k'),('S','H',6,'k'),('A','F',2,'g'),('A','B',7,'k'),('B','C',10,'g'),('B','G',2,'r'),('F','G',6,'r'),('F','H',2,'k'),
   ('G','C',2,'k'),('G','I',3,'k'),('G','K',4,'g'),('C','D',5,'k'),('D','K',3,'k'),('D','E',8,'k'),('E','T',2,'r'),('H','T',64,'g'),('H','J',4,'r'),
   ('J','I',1,'k'),('J','K',7,'k'),('K','L',4,'r'),('L','T',20,'g')]
adj={}
for a,b,w,c in E:
    t=F(w)*{'r':2,'g':F(1,2),'k':1}[c];adj.setdefault(a,[]).append((b,t));adj.setdefault(b,[]).append((a,t))
dist={'S':F(0)};prev={};pq=[(F(0),'S')]
while pq:
    d,u=heapq.heappop(pq)
    if d>dist[u]:continue
    for v,w in adj[u]:
        if d+w<dist.get(v,F(10**9)): dist[v]=d+w;prev[v]=u;heapq.heappush(pq,(d+w,v))
p=['T']
while p[-1]!='S': p.append(prev[p[-1]])
print(3,dist['T'],p[::-1])
# 4 game: positions numbers; player to move says next; >1000 wins
@lru_cache(None)
def win(n):  # player to move from n wins?
    for k in range(2,10):
        for m in (n*k,n+k):
            if m>1000: return True
            if not win(m): return True
    return False
good=[s for s in range(2,11) if not win(s)];print(4,good,sum(good))
# 7
a=(2*1+6)+(1-2*1);print(7,a,(2*a+1)+(a-5),a*((2*a+1)+(a-5)))
# 10
e=F(1,3)*(F(1,8)+F(8,27)+F(125,216));v=343*e**4;print(10,e,v,v.numerator+v.denominator)
# brute
tot=F(0)
for seq in itertools.product((F(1,2),F(2,3),F(5,6)),repeat=4):
    x=F(7)
    for c in seq: x*=c
    tot+=x**3
print(10,tot/81)
# 12 Babis
for N in range(1,2000):
    r=N;day=1;ok=True;eaten=[]
    while r>0:
        if r<day: ok=False;break
        r-=day;give=F(r,10)
        if give.denominator!=1: ok=False;break
        eaten.append(day+int(give));r-=int(give);day+=1
        if r==0: break
    if ok and r==0 and len(set(eaten))==1: print(12,N,day-1,eaten[0])
# 13
print(13,20/10*100)
# 14,9
print(14,5*(3-F(2,5)),9,(25+7)/(8-4))
# 15 hats brute
from itertools import product
hats=[h for h in product('RG',repeat=3) if h.count('R')<=2]
def L_knows(h): return len({x[0] for x in hats if x[1:]==h[1:]})==1
c1=[h for h in hats if not L_knows(h)]
def S_knows(h): return len({x[1] for x in c1 if x[2]==h[2]})==1
c2=[h for h in c1 if not S_knows(h)]
print(15,{h[2] for h in c2})
# 16
x=300;print(16,2*x+210==3*(x-30))
# 17 chocolate game: rows r, cols c, almonds at top-left & top-right
@lru_cache(None)
def g(r,c,alm):  # alm: frozenset of (row,col) almonds in current piece; player to move; returns True if player can avoid eating almond forever (wins)
    moves=[]
    for k in range(1,r):
        top=frozenset(a for a in alm if a[0]<k);bot=frozenset((a[0]-k,a[1]) for a in alm if a[0]>=k)
        moves+= [((k,c,top),bot),((r-k,c,bot),top)]
    for k in range(1,c):
        L=frozenset(a for a in alm if a[1]<k);R=frozenset((a[0],a[1]-k) for a in alm if a[1]>=k)
        moves+=[((r,k,L),R),((r,c-k,R),L)]
    safe=[keep for keep,eat in moves if not eat]
    if not safe: return False
    return any(not g(*keep) for keep in safe if keep[2]) or any(not keep[2] for keep in safe) and False or any(not g(*keep) for keep in safe)
print(17,'4x6 breaks',4*6-1,'8x6 first wins?',g(8,6,frozenset({(0,0),(0,5)})),[ (r,g(r,6,frozenset({(0,0),(0,5)}))) for r in range(1,9)])
# 18 gossip BFS
def gossip(n):
    start=tuple(1<<i for i in range(n));full=(1<<n)-1
    frontier={start};d=0
    while True:
        if any(all(k==full for k in s) for s in frontier): return d
        nf=set()
        for s in frontier:
            for i in range(n):
                for j in range(i+1,n):
                    t=list(s);u=s[i]|s[j];t[i]=t[j]=u;nf.add(tuple(sorted(t)))
        frontier=nf;d+=1
print(18,[(n,gossip(n)) for n in range(3,7)])
# 19
print(19,2*2613*math.sin(math.radians(87)))
