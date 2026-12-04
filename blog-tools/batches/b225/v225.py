import math, itertools
from fractions import Fraction as F
print('#0',[(d,t) for d in range(1,100) for t in range(1,100) if 2*d+3*t==150 and 3*d+2*t==120])
print('#4',[(f,s) for f in range(1,100) for s in range(1,100) if f==(1999-s)%100 and s==(1999-f)%100 and (1999-s)-(1999-f)==25])
print('#5',[(a,a+d,a+2*d,a+3*d) for a in range(100,200) for d in range(1,20) if a+2*d==184 and (4*a+6*d)==4*178])
# 6 trout: k middle fish feasible?
ok=[]
for k in range(0,20):
    lo=F(25,3)*k; hi=F(35,3)*k   # need k*min<=40<=k*max with weights between bottom-max>=25/3 and top-min<=35/3
    if k>0 and lo<=40<=hi: ok.append(k+6)
print('#6',ok)
tri=[v*(v+1)//2 for v in range(1,30)]
print('#8',min(360//t for t in tri if 360%t==0 and max(range(1,tri.index(t)+2))*(360//t)<180))
print('#9',[(m,15+m) for m in range(1,47) if m+15+m==47])
print('#10',[(n,180-360/n) for n in range(4,40) if n*(n-3)//2==54])
print('#12',[(p,k) for p in range(1,50) for k in range(1,50) if p+1==2*(k-1) and p-1==k+1])
c=lambda s:sum(1 for t in itertools.product(range(1,7),repeat=3) if sum(t)==s)
print('#13',c(9),c(10))
print('#14',[n*n for n in range(1,200) if (n*n)%(n+5)==0])
print('#16',[n for n in range(1,20) if 3*(n-2)==n])
# 17
import random
cnt=0;N=200000
for _ in range(N):
    th=random.uniform(0,2*math.pi); x,y=5*math.cos(th),5*math.sin(th)
    cnt+= math.hypot(x-5,y)<5
print('#17',cnt/N)
# 18 brute random check
bad=0
for _ in range(2000):
    n=random.choice([3,5,7,9])
    P=[(random.random(),random.random()) for _ in range(n)]
    obs=set(min((j for j in range(n) if j!=i),key=lambda j:math.dist(P[i],P[j])) for i in range(n))
    if len(obs)==n: bad+=1
print('#18 counterexamples',bad)
print('#19',15+27-math.gcd(15,27))
