from itertools import permutations, product
from fractions import Fraction as F
import math
# 0
print('#0', (6.5*5-30))
# 2
T=F(264)/(F(4,7)+1+F(13,7)); P=F(4,7)*T; Tr=F(13,7)*T; print('#2',T,P,Tr, T-(T-P)==T and P-(T-P)==P/4, T-(Tr-T)==T/7)
# 3
r=[7,6,23,1,5]
rows=[r]
while len(rows[-1])>1: rows.append([abs(a-b) for a,b in zip(rows[-1],rows[-1][1:])])
print('#3',rows)
# 4
print('#4',8e9/6**11)
# 5
print('#5 angle 12-gon',180-360/12, 60+2*150)
# 6
nat=['Ir','Fr','Sp']; cols=['B','R','G']; job=['tailor','barber','doctor']
S=set()
for n in permutations(nat):
  for c in permutations(cols):
    for j in permutations(job):
      if c[n.index('Ir')]!='G' or n[1]!='Fr' or j[n.index('Sp')]!='barber' or abs(c.index('G')-c.index('R'))!=1 or j[0]!='tailor': continue
      S.add(n[j.index('doctor')])
print('#6',S)
# 7
s=''.join(str(i) for i in range(1,1998))
k=0
while len(s)>1:
    s = s[0::2] if k%2==0 else s[1::2]
    k+=1
print('#7',s,k)
# 9
def step(x):
    a,b,c,d=x//1000,(x//100)%10,(x//10)%10,x%10
    return 1000*b+100*c+10*d+(a+d)%10
def period(x):
    y=step(x);n=1
    while y!=x: y=step(y);n+=1
    return n
print('#9 1990',period(1990))
C=[x for x in range(1000,10000) if x%2 and period(x)<20]
print('#9',C,[period(x) for x in C])
# 10
def elem(i): # 1-indexed in flattened seq
    k=0
    while i>2**k: i-=2**k; k+=1
    j=i-1
    return 2**(1+bin(j).count('1'))
seq=[elem(i) for i in range(1,16)]; print('#10',seq,elem(1990))
# 13
print('#13',[(a,2024//a) for a in range(1,45) if 2024%a==0 and a%10==(2024//a)%10])
# 14
print('#14 NY', 2*60+50+80+155, divmod(2*60+50+80+155,60))
# 15
guess=['34567','13579','42160','33515']; sc=[2,13,1,33]
from collections import Counter
def s1(c,g):
    b=sum(x==y for x,y in zip(c,g)); m=sum((Counter(c)&Counter(g)).values()); return 10*b+m
def s2(c,g):
    b=sum(x==y for x,y in zip(c,g)); m=sum((Counter(c)&Counter(g)).values()); return 10*b+(m-b)
for f in (s1,s2):
    sol=[c for c in (f'{i:05d}' for i in range(100000)) if all(f(c,g)==v for g,v in zip(guess,sc))]
    print('#15',f.__name__,sol)
# 16
n=sum(10**k-1 for k in range(1,1000)); print('#16',str(n).count('1'),str(n)[:5],str(n)[-6:],len(str(n)))
# 17
y=-math.sqrt(3)/6; A=(0,math.sqrt(3)/2);B=(-.5,0);C=(.5,0)
d=lambda p,q:math.hypot(p[0]-q[0],p[1]-q[1]); Pp=(0,y)
print('#17',4/d(Pp,A)**2,1/d(Pp,B)**2,1/d(Pp,C)**2)
# general check: grid search minimal mismatch
best=min(((abs(4/d((x,yy),A)**2-1/d((x,yy),B)**2)+abs(1/d((x,yy),B)**2-1/d((x,yy),C)**2)),x,yy) for x in [i/400 for i in range(-1200,1201)] for yy in [i/400 for i in range(-1200,1201)] if min(d((x,yy),A),d((x,yy),B),d((x,yy),C))>0.01)
print('#17 grid best',best)
# 19
print('#19',20/(2*math.pi))
