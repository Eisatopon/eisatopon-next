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
for k,(t,ns) in T.items():
    best=None
    for v,e in exprs(ns):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(k,t,best)
# 1: 880, each op once
for sub in itertools.combinations([4,5,6,25,100,2],5):
    for v,e in exprs(list(sub)):
        if v==880 and all(e.count(o)==1 for o in '+-×÷'): print('1',e)
# 3 letters
for B in range(1,33):
  for D in range(1,33):
    if (D-B)%2 or D%3 or (D//3)%2: continue
    for G in (B+16,B+17):
      if G>32 or G%2: continue
      C=G//2
      if C%2: continue
      E_=C//2
      if B%3: continue
      H=B//3
      if D!=C+H: continue
      for Fv in (18,20):
        A=120-(B+C+D+E_+Fv+G+H)
        if 1<=A<=32: print('3',dict(A=A,B=B,C=C,D=D,E=E_,F=Fv,G=G,H=H))
for B in range(1,51):
  for E_ in (B-14,B-15):
    if not(1<=E_<=50) or B%4 or E_%7 or E_%3 or (E_//3)%2==0: continue
    C=B//4;Fv=E_//7
    if B%2: continue
    D=B//2
    if D%3: continue
    H=D//3;G=H+C
    A=150-(B+C+D+E_+Fv+G+H)
    if 1<=A<=50 and G<=50: print('5',dict(A=A,B=B,C=C,D=D,E=E_,F=Fv,G=G,H=H))
# 10 world cup
teams=['R','E','C','T'];games=list(itertools.combinations(range(4),2))
GF=[4,5,1,1];GA=[2,2,3,4];PT=[7,6,3,1];sols=[]
for sc in itertools.product(itertools.product(range(4),repeat=2),repeat=6):
    gf=[0]*4;ga=[0]*4;pt=[0]*4
    for (i,j),(a,b) in zip(games,sc):
        gf[i]+=a;ga[i]+=b;gf[j]+=b;ga[j]+=a
        if a>b: pt[i]+=3
        elif a<b: pt[j]+=3
        else: pt[i]+=1;pt[j]+=1
    if gf==GF and ga==GA and pt==PT: sols.append(sc)
print('10',len(sols),sols)
# 17 sicherman
from collections import Counter
a=Counter(x+y for x in (1,3,4,5,6,8) for y in (1,2,2,3,3,4));b=Counter(x+y for x in range(1,7) for y in range(1,7));print('17',a==b)
