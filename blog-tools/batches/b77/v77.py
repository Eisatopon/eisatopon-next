from itertools import product,permutations,combinations
from fractions import Fraction as F
import math
# 0
s=[]
def rec(pref):
    if len(pref)==10:
        n=''.join(map(str,pref))
        if all(n.count(str(i))==pref[i] for i in range(10)): s.append(n)
        return
    if sum(pref)>10: return
    for d in range(10): rec(pref+[d])
rec([]);print('0',s)
# 4
print('4',143*2)
# 8 BFS
from collections import deque
D={1:0};q=deque([1])
while q:
    x=q.popleft()
    for y in (2*x,x-1):
        if 1<=y<=400 and y not in D: D[y]=D[x]+1;q.append(y)
print('8',D[100])
# 9
f=lambda a,b:a*a+a*b+b*b
ok=f(1,1)==3 and all(f(a,b+1)==f(a,b)+(a+1)+2*b for a in range(1,50) for b in range(1,50))
print('9',ok,f(2017,2018))
# 10
print('10 c,s,q',11,8,2,11+8==19,11+2==13,22==22,8+2==10)
# 11 pizza numeric
import numpy as np
N=4000;xs=(np.arange(N)+.5)/N*8;X,Y=np.meshgrid(xs,xs)
P=(5,1);ang=np.degrees(np.arctan2(Y-P[1],X-P[0]))%360
sector=(ang//45).astype(int)%2
sq_red=(sector==0).sum();sq_blue=(sector==1).sum()
circ=(X-4)**2+(Y-4)**2<16
print('11 square',sq_red/(N*N)*64,sq_blue/(N*N)*64,'circle',(circ&(sector==0)).sum()/(N*N)*64,(circ&(sector==1)).sum()/(N*N)*64)
# 13 composites
print('13',[n for n in range(12,24) if any(n%d==0 for d in range(2,n))])
# 15
print('15',[(g,b) for g in range(1,20) for b in range(1,20) if b==g-1 and b-1==g/2])
# 16
print('16',4*math.hypot(4,3))
# 14 search 10 5 6 4 = 8, order fixed? both
def ex(nums):
    if len(nums)==1: yield nums[0]; return
    for i in range(len(nums)):
        for j in range(len(nums)):
            if i==j: continue
            (a,ea),(b,eb)=nums[i],nums[j]; rest=[nums[k] for k in range(len(nums)) if k not in(i,j)]
            ops=[(a+b,f'({ea}+{eb})'),(a-b,f'({ea}-{eb})'),(a*b,f'{ea}*{eb}')]+([(a/b,f'{ea}/({eb})')] if b else [])
            for o in ops: yield from ex(rest+[o])
sol=set(e for v,e in ex([(F(n),str(n)) for n in (10,5,6,4)]) if v==8);print('14',len(sol),sorted(sol,key=len)[:8])
