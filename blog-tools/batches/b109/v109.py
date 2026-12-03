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
from collections import Counter
def best(t,ns,allused=True):
    b=None
    subs=[ns] if allused else [list(c) for r in range(1,len(ns)+1) for c in itertools.combinations(ns,r)]
    for s in subs:
        for v,e in exprs(s):
            if v==t and (b is None or len(e)<len(b)): b=e
    return b
print('T2',best(850,[6,2,8,11,17]),flush=True)
for k,t,ns in [(1,144,[2,5,7,7,9,9]),(3,1000,[2,4,6,8,10,75]),(4,927,[1,2,3,4,5,100]),(6,952,[3,6,25,50,75,100]),(7,880,[2,4,5,6,25,100]),(9,600,[2,4,6,8,10,12]),(10,566,[2,4,5,9,10,100]),(12,402,[2,4,6,8,10,12]),(14,333,[4,5,7,25,50,75]),(16,408,[8,12,19,19,20,48]),(18,130,[1,5,7,10,12,62]),(19,915,[3,7,9,9,75,100])]:
    print('C',k,t,'all:',best(t,ns),'| any:',best(t,ns,False),flush=True)
def take(c,vals):
    c=c.copy()
    for v in vals:
        if c[v]<=0: return None
        c[v]-=1
    return c
def R(s1,s2,s3,s4):
    D=Counter({d:2 for d in range(10)});sols=[]
    P1=[(a,s1-a) for a in range(10) if a<=s1-a<=9]
    P2=[(e,s2-e) for e in range(10) if e<=s2-e<=9]
    Q2=[(h+s2,h) for h in range(10) if h+s2<=9]
    P3=[(i,s3-i) for i in range(10) if i<=s3-i<=9]
    Q3=[(k,s3//k) for k in range(1,10) if s3%k==0 and k<=s3//k<=9]
    P4=[(m,s4-m) for m in range(10) if m<=s4-m<=9]
    Q4=[(s4*r,r) for r in range(1,10) if s4*r<=9]
    for x1 in P1:
     for x2 in P1:
      if x2<x1: continue
      for x3 in P2:
       for x4 in Q2:
        for x5 in P3:
         for x6 in Q3:
          for x7 in P4:
           for x8 in Q4:
            if take(D,list(x1+x2+x3+x4+x5+x6+x7+x8)) is not None: sols.append((x1,x2,x3,x4,x5,x6,x7,x8))
    return sols
for k,s in [(5,(10,1,15,5)),(8,(16,7,15,6)),(11,(12,6,18,4))]:
    r=R(*s);print('R',k,len(r),r[:2])
# 13: 7/a+7/b+7/c=19/84
sol=[]
for a in range(1,2000):
  for b in range(a,20000):
    rem=F(19,84)-F(7,a)-F(7,b)
    if rem<=0: 
        if F(7,b)<F(19,84)-F(7,a): pass
        continue
    if F(7,b)*2< rem and False: break
    c=F(7)/rem
    if c.denominator==1 and c>=b: sol.append((a,b,int(c)))
    if 2*F(7,b) < rem: break
print('13',len(sol),sol[:20])
# 17
for G in range(1,46):
  for F_ in (G-10,G-11):
    if not 1<=F_<=45 or G%4 or F_%9 or F_%3 or (F_//3)%2==0: continue
    E=G//4
    if G%E: continue
    H=G//E;B=F_*E;C=F_//9;D=B-G
    A=150-(B+C+D+E+F_+G+H)
    if all(1<=v<=45 for v in (A,B,C,D,E,F_,G,H)): print('17',dict(A=A,B=B,C=C,D=D,E=E,F=F_,G=G,H=H))
