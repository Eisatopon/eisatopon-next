from fractions import Fraction as F
from itertools import permutations
pairs=[(n,m) for n in range(1,200) for m in range(1,n) if n*n-m*m==175]; print(0,pairs)
for men in permutations([p[0] for p in pairs]):
  A,B,C=men
  for wom in permutations([p[1] for p in pairs]):
    L,M,N=wom
    if A-M==73 and C-L==11: print(0,'A',A,'B',B,'C',C,'Lita',L,'Minda',M,'Nancy',N)
print(3,48/6+7*4-(12/3))
# 5
print(5,'97: τριάδα+97 μονά')
# 7 σύνδρομο
import random
ok=True
for _ in range(2000):
    b=[random.randint(0,1) for _ in range(15)]; t=random.randint(0,15)
    s=0
    for i,x in enumerate(b,1):
        if x: s^=i
    k=s^t
    if k: b[k-1]^=1
    s2=0
    for i,x in enumerate(b,1):
        if x: s2^=i
    ok&=s2==t
print(7,ok)
# 8 τρένα (λεπτά)
D=F(23+59,60)*51; tA=D/F(23,60); tB=D/F(59,60)
# θέσεις από Α
def posA(t):
    if t<=tA: return F(23,60)*t
    if t<=tA+27: return D
    return D-F(23,60)*(t-tA-27)
def posB(t):
    if t<=tB: return D-F(59,60)*t
    if t<=tB+27: return 0
    return F(59,60)*(t-tB-27)
import math
lo=52;prev=None
t=F(52)
while t<600:
    d=posA(t)-posB(t)
    if prev is not None and (d>=0)!=(prev>=0): break
    prev=d; t+=F(1,60)
# ακριβής: B επιστρέφει από Α, A επιστρέφει από B
# λύση: μετά από max(tA+27,tB+27) αν και τα δύο κινούνται: B(t)=59/60(t-tB-27), A(t)=D-23/60(t-tA-27)
T=(D+F(23,60)*(tA+27)+F(59,60)*(tB+27))/F(82,60)
print(8,float(D),float(tA),float(tB),float(T),'λεπτά',divmod(float(T),60),'σάρωση',float(t))
print(11,(((0*2+1)*2+1)*2+1)*2+1)
x=1029
for _ in range(7): x=(x+5)/2
print(12,x)
for t1 in range(0,40,2):
  for t2 in range(0,40,4):
    if 6*t1+F(11,2)*t2==100: print(13,'Ρ',6*t1,'Ντ',F(11,2)*t2)
for b in range(7,40):
  for c in (b,b+4):
    if 2*c+5==(2*b+6)+(2*b+2)-(c+3)+1: print(16,'b',b,'c',c,'N',2*c+5)
# 10 οικογένεια Miller
from itertools import combinations
W=[200,150,110,90,20]; HUM=[1,1,1,1,0]; U=10  # μονάδα προμηθειών 5 λίβρες
start=(31,250//U,0); goal=(0,0,1); dist={start:0}; q=[start]
for st in q:
    m,s,b=st
    if st==goal: break
    side=[i for i in range(5) if ((m>>i)&1)==(1 if b==0 else 0)]
    supp=s if b==0 else 250//U-s
    for k in range(1,len(side)+1):
        for g in combinations(side,k):
            if not any(HUM[i] for i in g): continue
            w=sum(W[i] for i in g)
            if w>200: continue
            for x in range(0,min(supp,(200-w)//U)+1):
                nm=m
                for i in g: nm^=(1<<i)
                ns=(nm, s-x if b==0 else s+x, 1-b)
                if ns not in dist: dist[ns]=dist[st]+1; q.append(ns)
print(10,dist.get(goal))
