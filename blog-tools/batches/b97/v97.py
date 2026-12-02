import itertools
from fractions import Fraction as F
from functools import lru_cache
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for a,ea in exprs(L):
            for b,eb in exprs(R):
                yield a+b,f'({ea}+{eb})';yield a-b,f'({ea}-{eb})';yield a*b,f'({ea}×{eb})'
                if b!=0: yield a/b,f'({ea}÷{eb})'
T={1:(504,[8,3,9,11,14]),2:(379,[9,6,4,10,15]),3:(1720,[2,5,5,18,19]),4:(73,[3,9,1,12,17]),7:(460,[3,5,8,17,20]),8:(76,[2,4,8,18,18]),11:(1947,[3,9,8,15,16]),13:(49920,[6,8,5,16,13]),15:(155,[5,5,3,14,20]),16:(283,[9,3,7,11,12]),17:(784,[5,5,2,12,16])}
for k,(t,ns) in T.items():
    best=None
    for v,e in exprs([F(x) for x in ns]):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(k,t,best)
# PASCAL paths in diamond radius 5
@lru_cache(None)
def cnt(x,y,step):
    if step==5: return 1
    return sum(cnt(x+dx,y+dy,step+1) for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if abs(x+dx)+abs(y+dy)==step+1)
print('0',cnt(0,0,0))
# pirates: strict majority (> half), bloodthirsty tie-break
def pirates(n,coins=1000):
    # returns payoff list for pirates ranked 0..n-1 where 0 proposes, in game with n pirates
    if n==1: return [coins]
    nxt=pirates(n-1,coins)  # payoffs for pirates 1..n-1 if proposer dies
    need=n//2+1 -1  # votes needed besides proposer
    # buy cheapest voters: those whose next payoff is smallest; need strictly more than next
    order=sorted(range(1,n),key=lambda i:nxt[i-1])
    pay=[0]*n; cost=0
    for i in order[:need]: pay[i]=nxt[i-1]+1; cost+=pay[i]
    if cost>coins: return None
    pay[0]=coins-cost; return pay
for n in range(1,6): print('10',n,pirates(n))
# 14 subtractions
sols=[]
for p in itertools.permutations('0123456789'):
    a=int(''.join(p[:5]));b=int(''.join(p[5:]))
    if a-b==45678: sols.append((''.join(p[:5]),''.join(p[5:])))
print('14',len(sols));print(sols)
# 5 bird case 1 numeric
print('5',90*90/60, 'case2',2*90*60/150)
