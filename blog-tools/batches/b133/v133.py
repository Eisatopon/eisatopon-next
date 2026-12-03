from fractions import Fraction as F
from itertools import permutations
from collections import Counter
import math
# 5
D=sorted('76841')
print('5',[(a,b,c) for a in range(10,100) for b in range(1,10) for c in [a*b] if 10<=c<100 and sorted(f'{a}{b}{c}')==D])
# 7
pairs=[(x,y) for x in range(2,21) for y in range(x,21)]
P=Counter(x*y for x,y in pairs)
sums={}
for x,y in pairs: sums.setdefault(x+y,[]).append((x,y))
Sgood=[s for s,l in sums.items() if all(P[x*y]>1 for x,y in l)]
cand=[(x,y) for x,y in pairs if x+y in Sgood]
pc=Counter(x*y for x,y in cand)
cand2=[(x,y) for x,y in cand if pc[x*y]==1]
sc=Counter(x+y for x,y in cand2)
print('7',Sgood,[p for p in cand2 if sc[p[0]+p[1]]==1])
# 10 hourglass BFS: states (time, sand top in 7, sand top in 11) events flip
from collections import deque
seen=set();q=deque([(0,0,0)]);found=None
while q:
    t,a,b=q.popleft()
    if t==15: found=True;break
    if t>15 or (t,a,b) in seen: continue
    seen.add((t,a,b))
    for fa in (0,1):
        for fb in (0,1):
            na=7-a if fa else a; nb=11-b if fb else b
            # wait until one empties (nonzero)
            nz=[x for x in (na,nb) if x>0]
            if not nz: continue
            d=min(nz); q.append((t+d,max(na-d,0),max(nb-d,0)))
print('10',found)
# 11
sols=[]
for p in permutations('123456789'):
    s=''.join(p)
    for k in range(1,9):
        n,d=int(s[:k]),int(s[k:])
        if 3*n==d: sols.append((n,d))
print('11',len(sols),sols)
# 13 pyramid
for c in range(0,100):
  for d in range(0,100):
    r4=[11,5+c,c+d,d+3];r3=[r4[i]+r4[i+1] for i in range(3)]
    if r3[0]==21 and r3[2]==28:
        r2=[r3[0]+r3[1],r3[1]+r3[2]];top=sum(r2)
        print('13',c,d,r4,r3,r2,top)
print('16',1000*F(1,2)*F(7,10)*F(4,5))
x=F(1)
for k in range(1,101): x*= (1+F(1,k))
print('17',x-1)
print('18',15**2+20**2==25**2)
print('19',[F(3,4)**n for n in (10,50)][1]<1e-6)
# 0 clock: hands angular positions in revolutions: h=t/12h, m=t/1h, s=60t ; t in hours, 0<t<12
best=None
for k in range(1,11):
    t=F(12*k,11)  # h=m
    s=(60*t)%1; h=(t/12)%1
    ang=min(abs(s-h),1-abs(s-h))*360
    print('0 h=m',k,float(t),float(ang))
