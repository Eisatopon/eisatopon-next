import itertools
coins=[1,2,3,4,5]
# balanced weighings: disjoint subsets L,R with equal nominal sum
W=[]
for mask in itertools.product((0,1,2),repeat=5):
    L=[c for c,m in zip(coins,mask) if m==1];R=[c for c,m in zip(coins,mask) if m==2]
    if L and R and sum(L)==sum(R) and min(L)<min(R): W.append((tuple(L),tuple(R)))
scen=[(c,s) for c in coins for s in (1,-1)]
def out(w,sc):
    L,R=w;c,s=sc
    if c in L: return s
    if c in R: return -s
    return 0
sols=[]
for w1 in W:
    groups={}
    for sc in scen: groups.setdefault(out(w1,sc),[]).append(sc)
    plan={};ok=True
    for o,g in groups.items():
        found=None
        if len({c for c,_ in g})==1: plan[o]=None;continue
        for w2 in W:
            gg={}
            for sc in g: gg.setdefault(out(w2,sc),set()).add(sc[0])
            if all(len(v)==1 for v in gg.values()): found=w2;break
        if not found: ok=False;break
        plan[o]=found
    if ok: sols.append((w1,plan))
print(len(W),'weighings;',len(sols),'strategies');print(sols[:3])
# R letters (9,3,8,2)
from collections import Counter
def take(c,vals):
    c=c.copy()
    for v in vals:
        if c[v]<=0: return None
        c[v]-=1
    return c
s1,s2,s3,s4=9,3,8,2
D=Counter({d:2 for d in range(10)});sols=[]
P1=[(a,s1-a) for a in range(10) if a<=s1-a<=9];P2=[(e,s2-e) for e in range(10) if e<=s2-e<=9]
Q2=[(h+s2,h) for h in range(10) if h+s2<=9];P3=[(i,s3-i) for i in range(10) if i<=s3-i<=9]
Q3=[(k,s3//k) for k in range(1,10) if s3%k==0 and k<=s3//k<=9];P4=[(m,s4-m) for m in range(10) if m<=s4-m<=9]
Q4=[(s4*r,r) for r in range(1,10) if s4*r<=9]
for x1 in P1:
 for x2 in P1:
  if x2<x1: continue
  for x in itertools.product(P2,Q2,P3,Q3,P4,Q4):
    if take(D,list(x1+x2+sum(x,()))) is not None: sols.append((x1,x2)+x)
print('R3',len(sols),sols[0])
# physics checks
bs,bh=3.6e-5,1.82e-4;rs,rh=7850,13534
for dT in (0,50,100): print('frac',dT,(rs/(1+bs*dT))/(rh/(1+bh*dT)))
# pingpong with quadratic drag
m=0.0027;k=0.5*1.2*0.47*3.1416*0.02**2;g=9.81;v=8.0;y=0;t=0;dt=1e-5
while v>0: a=-g-k/m*v*v;v+=a*dt;y+=v*dt;t+=dt
tu=t;t=0;yy=y
while y>0: a=-g+k/m*v*v;v+=a*dt;y+=v*dt;t+=dt
print('up',tu,'down',t,'h',yy)
# ants: simulate random
import random
def ants():
    S=[(random.uniform(0,1),1,random.uniform(.5,2)) for _ in range(55)] # from Socrates at 0 moving +
    return None
print('ants: identity-swap argument')
