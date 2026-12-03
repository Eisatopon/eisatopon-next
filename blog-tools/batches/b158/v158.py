import itertools,math
from fractions import Fraction as F
from functools import lru_cache
print('squares 5x5',sum(k*k for k in range(1,6)), sum(k*k for k in range(1,3)))
# 2: 3 3 3 3 with + - * / and parentheses -> 3..10
ops=['+','-','*','/']
def exprs(nums):
    if len(nums)==1: yield (F(nums[0]),str(nums[0])); return
    for i in range(1,len(nums)):
        for a,ea in exprs(nums[:i]):
            for b,eb in exprs(nums[i:]):
                yield (a+b,f'({ea}+{eb})'); yield (a-b,f'({ea}-{eb})'); yield (a*b,f'({ea}×{eb})')
                if b!=0: yield (a/b,f'({ea}:{eb})')
found={}
for v,e in exprs([3,3,3,3]):
    if v.denominator==1 and 3<=v<=10 and int(v) not in found: found[int(v)]=e
print('3333',found)
# 9
t=F(18,2); print('alice',t,t/20)
# 11 BFS
from collections import deque
start=(17,55,6); seen={start}; q=deque([start]); best=0
while q:
    d,w,l=q.popleft(); moves=[]
    if d and w: moves.append((d-1,w-1,l+1))
    if d and l: moves.append((d-1,w+1,l-1))
    if w and l: moves.append((d+1,w-1,l-1))
    if not moves: best=max(best,d+w+l)
    for m in moves:
        if m not in seen: seen.add(m); q.append(m)
print('kangaroo',best)
# 13
print('candies all coprime', all(math.gcd(a,101-a)==1 for a in range(1,101)))
# 14 egg drop
@lru_cache(None)
def f(n,k):
    if n==0: return 0
    if k==1: return n
    return 1+min(max(f(x-1,k-1),f(n-x,k)) for x in range(1,n+1))
print('drops',f(75,2), f(78,2), f(79,2))
# 15
D=1
print('ship1',2*D/35,'ship2',D/30+D/40)
# 18
for h in range(11):
    J=50-4*h+3*(10-h); G=50-4*6+3*4
    if J-G==42: print('coin heads G',h,J,G)
