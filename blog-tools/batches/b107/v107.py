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
import sys
def best(t,ns,allused=True):
    b=None
    subs=[ns] if allused else [list(c) for r in range(1,len(ns)+1) for c in itertools.combinations(ns,r)]
    for s in subs:
        for v,e in exprs(s):
            if v==t and (b is None or len(e)<len(b)): b=e
    return b
T={0:(70,[3,9,6,16,13]),4:(184,[1,2,6,18,12]),7:(1536,[2,8,8,10,12]),8:(99,[7,1,4,13,12]),12:(780,[7,5,8,12,12]),14:(247,[8,2,3,17,12]),17:(47628,[7,9,3,18,14]),19:(1,[1,5,5,12,12])}
for k,(t,ns) in T.items(): print('T',k,t,best(t,ns),flush=True)
for k,t,ns in [(1,960,[1,2,2,3,4,75]),(2,136,[5,10,25,50,75,100]),(6,500,[1,4,8,9,10,50]),(11,724,[3,4,8,8,12,87]),(16,888,[2,2,4,7,8,25])]:
    print('C',k,t,'all:',best(t,ns),'| any:',best(t,ns,False),flush=True)
# 15
cube=[(x,y,z) for x in range(3) for y in range(3) for z in range(3)]
print('15 even',sum((x+y+z)%2==0 for x,y,z in cube),'center parity',(1+1+1)%2)
import networkx  # may not exist
