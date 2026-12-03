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
T={3:(92,[5,6,5,10,12]),7:(1208,[9,2,7,10,17]),8:(282,[3,2,8,18,13]),10:(359,[3,6,2,12,17]),12:(2002,[4,6,7,15,14]),14:(8,[1,5,5,13,20]),16:(118,[5,4,6,18,13]),18:(594,[7,7,5,17,19])}
for k,(t,ns) in T.items(): print('T',k,t,best(t,ns),flush=True)
for k,t,ns in [(1,330,[1,4,5,6,10,25]),(5,432,[8,12,19,19,20,48]),(9,747,[1,4,5,6,10,100]),(15,288,[1,4,6,7,8,100])]:
    print('C',k,t,'all:',best(t,ns),'| any:',best(t,ns,False),flush=True)
def take(c,vals):
    c=c.copy()
    for v in vals:
        if c[v]<=0: return None
        c[v]-=1
    return c
def L(ms,s1,s2,s3):
    M=Counter(ms);out=set()
    for A in range(s1+1):
        B=s1-A
        if A>B: continue
        for D in list(M):
            c1=take(M,[A,B,D+s1,D])
            if c1 is None: continue
            for E in range(s2+1):
                F=s2-E
                if E>F: continue
                for G in range(1,s2+1):
                    if s2%G or G>s2//G: continue
                    c2=take(c1,[E,F,G,s2//G])
                    if c2 is None: continue
                    for I in range(s3+1):
                        J=s3-I
                        if I>J: continue
                        for Lx in list(c2):
                            if Lx==0: continue
                            c3=take(c2,[I,J,s3*Lx,Lx])
                            if c3 is not None and sum(c3.values())==0: out.add((A,B,D+s1,D,E,F,G,s2//G,I,J,s3*Lx,Lx))
    return sorted(out)
print('L0',L([1,1,2,2,3,3,4,4,5,6,7,8],5,9,8))
print('L6',L([0,1,1,2,3,4,5,5,6,7,9,9],4,18,7))
print('L11',L([0,1,1,2,2,3,4,5,5,8,9,9],3,8,1))
def pairs(ms):
    sols=set()
    def rec(rem,acc):
        if not rem: sols.add(tuple(sorted(acc)));return
        c=max(rem);r=list(rem);r.remove(c)
        for i in range(len(r)):
            for j in range(i+1,len(r)):
                if r[i]+r[j]==c:
                    r2=r[:];a,b=r[i],r[j];r2.remove(a);r2.remove(b);rec(r2,acc+[(a,b,c)])
    rec(ms,[]);return sols
s=pairs([1,1,2,2,3,4,5,5,6,7,8,10]);print('L13',len(s),sorted(s)[:2])
# 19: digits 0-9 at most twice
sols=[]
D=Counter({d:2 for d in range(10)})
for A in range(10):
 for C in range(10):
  B=13-A;Dd=13-C
  if not(A<=B<=9 and C<=Dd<=9 and (A,B)<=(C,Dd)): continue
  c1=take(D,[A,B,C,Dd])
  if c1 is None: continue
  for E in range(4):
   for H in range(4):
    F=6-E;G=6+H
    if G>9: continue
    c2=take(c1,[E,F,G,H])
    if c2 is None: continue
    for I in range(5):
     for K in range(1,9):
      J=8-I
      if 8%K or K>8//K: continue
      c3=take(c2,[I,J,K,8//K])
      if c3 is None: continue
      for M in range(2):
       for R in range(1,4):
        N=3-M;Pp=3*R
        c4=take(c3,[M,N,Pp,R])
        if c4 is not None: sols.append(((A,B,C,Dd),(E,F,G,H),(I,J,K,8//K),(M,N,Pp,R)))
print('L19',len(sols),sols[:2])
print('melon',0.1/0.02)
