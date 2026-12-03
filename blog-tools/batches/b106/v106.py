from fractions import Fraction as F
import itertools
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for x,ex in exprs(L):
            for y,ey in exprs(R):
                yield x+y,f'({ex}+{ey})';yield x-y,f'({ex}-{ey})';yield x*y,f'({ex}×{ey})'
                if y!=0 and x%y==0: yield x//y,f'({ex}÷{ey})'
T={2:(2016,[9,5,9,17,18]),4:(124,[9,2,5,16,19]),6:(627,[3,9,2,15,20]),8:(412,[7,9,9,15,13]),9:(82,[2,5,2,11,14]),11:(882,[9,2,5,16,18]),13:(2736,[9,7,9,18,19]),14:(137,[3,3,5,14,15]),15:(69,[5,1,5,11,19]),18:(362,[7,8,7,17,13]),19:(120,[7,4,6,12,15])}
import math
def best(t,ns,allused=True):
    b=None
    subs=[ns] if allused else [list(c) for r in range(1,len(ns)+1) for c in itertools.combinations(ns,r)]
    for s in subs:
        for v,e in exprs(s):
            if v==t and (b is None or len(e)<len(b)): b=e
    return b
print('0 lcm',math.lcm(*range(1,8)))
# 1 pirates
from itertools import combinations
coins='GGGSSS'
for pete in ['GG','GS','SS']:
    rest=list(coins)
    for c in pete: rest.remove(c)
    ans=set()
    for zi in set(combinations(sorted(rest),2)):
        ans.add(zi.count('G')>pete.count('G'))
    print('1',pete,ans)
print('1c cuts',12/2*3)
T={3:(1180,[2,2,6,14,14]),4:(732,[3,4,4,15,12]),7:(391,[6,6,1,18,13]),11:(48,[8,1,1,10,12]),12:(1638,[2,4,9,11,14]),18:(117,[8,6,3,15,12])}
for k,(t,ns) in T.items(): print('T',k,t,best(t,ns))
for k,t,ns in [(8,456,[19,8,19,48,20,12]),(9,480,[8,12,19,19,20,48]),(13,319,[3,8,9,10,25,50]),(17,555,[1,3,7,8,10,50])]:
    print('C',k,t,'all:',best(t,ns),'| any:',best(t,ns,False))
