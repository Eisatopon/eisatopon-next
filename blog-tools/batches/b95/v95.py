import itertools, random, math
from fractions import Fraction as F
nums=[293,383,274,476,359,347,457,367,164,250,352,269,481,379,364,176]
c=[t for t in itertools.combinations(nums,3) if sum(t)==1000];print('18',len(c),c)
# 11
def ex(ns):
    if len(ns)==1: yield ns[0],str(ns[0]);return
    for i in range(1,2**len(ns)-1):
        L=[ns[j] for j in range(len(ns)) if i>>j&1];R=[ns[j] for j in range(len(ns)) if not i>>j&1]
        for a,ea in ex(L):
            for b,eb in ex(R):
                yield a+b,f'({ea}+{eb})';yield a-b,f'({ea}-{eb})';yield a*b,f'({ea}×{eb})'
                if b: yield a/b,f'({ea}÷{eb})'
                if b.denominator==1 and 0<=b<=6 and abs(a)<1000 and a!=0: yield a**int(b), f'({ea}^{eb})'
sols=set()
for v,e in ex([F(6),F(2),F(3),F(3),F(5)]):
    if v==903: sols.add(e)
print('11',len(sols),sorted(sols,key=len)[:5])
# 15 frog
N=400000;cnt=0
for _ in range(N):
    x=y=0
    for _ in range(3):
        t=random.uniform(0,2*math.pi);x+=math.cos(t);y+=math.sin(t)
    cnt+= x*x+y*y<=1
print('15',cnt/N)
# 3 division
print('3',divmod(1091889708,12))
# 12 coins
print('12',[n for n in range(2,100,2) if F(n,2)-2==F(n,3)])
print('14',F(20,11),float(F(20,11)))
