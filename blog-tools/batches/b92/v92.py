from fractions import Fraction as F
# 1
print('1',8*50-7*45)
# 2
def digits(n): return sum(len(str(i)) for i in range(1,n+1))
print('2',[n for n in range(1,2000) if digits(n)==2808])
# 4 invariant: B-K mod 11; BFS small
from collections import deque
s=(1,0);seen={s};q=deque([s]);eq=False
while q:
    b,k=q.popleft()
    if b==k: eq=True;break
    for nb,nk in [(b-1,k+10),(b+10,k-1),(b+1,k-10),(b-10,k+1)]:
        if nb>=0 and nk>=0 and nb+nk<200 and (nb,nk) not in seen: seen.add((nb,nk));q.append((nb,nk))
print('4 equal reachable?',eq, len(seen))
# 6
print('6 more',F(30*250,70),'total',250+F(30*250,70))
# 7
import itertools
print('7',F(1,2),F(1,3))
# 8
import math
print('8',math.lcm(2,5,8,11))
# 9
print('9',[n for n in range(1,101) if str(n*n)==str(n*n)[::-1]])
# 11
print('11',150+50+70-200)
# 12 dog 34 steps each way = 68 steps; cat 100 steps; dog 2 steps per 3 cat steps
print('12 dog time in cat steps',F(68*3,2),'cat',100)
# 14
print('14',[(a,g) for a in range(1,20) for g in range(1,30) if 150*a+70*g==1110])
# 17 coprime check
print('17',all(math.gcd(a,101-a)==1 for a in range(1,101)))
# 18 inheritance
for T in range(100,100000,10):
    rem=T;shares=[];n=1;ok=True
    while rem>0:
        if rem<100*n: ok=False;break
        s=100*n+F(rem-100*n,10); 
        if s.denominator!=1: ok=False;break
        shares.append(s); rem-=s; n+=1
    if ok and len(set(shares))==1 and len(shares)>1: print('18',T,len(shares),shares[0]);break
# 19
print('19',[(A,G) for A in range(1,100) for G in range(1,100) if 6*A==8*G and 8*G+5==4*A+3*G])
