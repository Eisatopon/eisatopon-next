import itertools
from fractions import Fraction as F
# 19 mobile uniqueness: slots: a(3 hanging), b,c,d (2,5,9 positions -2,-1,+1 under a), e,f,g (1,8,10 at -2,-1,+1), h (7 at +8 top), i,j (6 at -2, 4 at +3)
sols=[]
for p in itertools.permutations(range(1,11)):
    a,b,c,d,e,f,g,h,i,j=p
    if -2*b-c+d: continue
    if -2*e-f+g: continue
    if a+b+c+d!=e+f+g: continue
    if -2*i+3*j: continue
    WL=a+b+c+d+e+f+g; WB=i+j
    if -2*WL+2*WB+8*h==0: sols.append(p)
print('19',len(sols),sols[:4])
# targets
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for x,ex in exprs(L):
            for y,ey in exprs(R):
                yield x+y,f'({ex}+{ey})';yield x-y,f'({ex}-{ey})';yield x*y,f'({ex}×{ey})'
                if y!=0: yield x/y,f'({ex}÷{ey})'
T={2:(313,[3,5,7,13,16]),3:(97,[9,7,2,15,14]),6:(690,[2,9,4,12,14]),7:(144,[5,2,1,16,15]),9:(265,[7,4,2,11,19]),10:(73,[9,9,9,17,17])}
for k,(t,ns) in T.items():
    best=None
    for v,e in exprs([F(x) for x in ns]):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(k,t,best)
nums=[339,283,315,336,173,272,371,293,304,251,194,216,261,163,229,403]
c=[x for x in itertools.combinations(nums,4) if sum(x)==999];print('15',len(c),c)
print('14',[(f,sum(f%d==0 for d in range(1,8))) for f in range(1,31) if sum(f%d==0 for d in range(1,8))>=5])
print('1',F(15,11),15/11)
