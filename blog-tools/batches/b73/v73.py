from fractions import Fraction as F
from itertools import permutations,product
import math,random
# 0 polygon
print('0',[n for n in range(3,40) if (n-2)*180==n*120+5*n*(n-1)//2])
# 3
print('3',sum(range(101))**2-sum(i*i for i in range(101)))
# 4 lengths with r=1 (AB=2)
print('4 C',2+math.sqrt(2),'D',math.pi,'E',2*math.pi/2)
# 5 hats exact for n up to 9 by recursion: prob last gets own
def p(n):
    # first takes random among n hats not his own? classic: first takes random hat (any of n?) -- here: did not take his own -> uniform among other n-1
    from functools import lru_cache
    @lru_cache(None)
    def f(m):  # m hats remaining incl. "first's" hat role; prob last gets own when a displaced person picks random among m
        if m==1: return F(0)  # only remaining hat... handled below
        # picks first's hat (1/m): chain ends, last gets own -> 1 ; picks last's hat: 0; picks other: recursion m-1
        return F(1,m)*1+F(m-2,m)*f(m-1)
    # first picks among n-1 non-own: prob 1/(n-1) last's hat ->0; else displaced person at stage with m remaining
    return sum(F(1,n-1)*(f(n-k) if True else 0) for k in range(1,n-1))  # placeholder
def sim(n,T=200000):
    c=0
    for _ in range(T):
        hats=list(range(n)); hats.remove(0); h=random.choice(hats); avail=set(range(n))-{h}
        for i in range(1,n):
            if i in avail: avail.remove(i); got=i
            else: got=random.choice(sorted(avail)); avail.remove(got)
        c+= got==n-1
    return c/T
print('5 sim n=100',sim(100,20000))
# exact via small n brute force
def exact(n):
    from functools import lru_cache
    def rec(i,avail):
        if i==n: return F(1)
        if i in avail:
            if i==n-1: return F(1) if True else 0
            return rec(i+1,avail-{i})
        tot=F(0)
        for h in avail:
            if i==n-1: tot+=F(h==n-1,len(avail))
            else: tot+=rec(i+1,avail-{h})*F(1,len(avail))
        return tot
    # returns prob? need last-own indicator: restructure
    def r2(i,avail):
        if i==n-1: return F(1) if (n-1) in avail else F(0)
        if i in avail: return r2(i+1,avail-{i})
        return sum(r2(i+1,avail-{h}) for h in avail)/len(avail)
    a=frozenset(range(n))
    return sum(r2(1,a-{h}) for h in range(1,n))/(n-1)
print('5 exact',[exact(n) for n in range(3,9)])
# 6 weighings: items (color,idx) heavy assignment 3 bits; one weighing outcomes
items=[(c,i) for c in range(3) for i in range(2)]
worlds=list(product([0,1],repeat=3))
def w(world,item): c,i=item; return 1 if world[c]==i else 0
import itertools
weighs=[]
for k in range(1,4):
    for L in itertools.combinations(items,k):
        rest=[x for x in items if x not in L]
        for R in itertools.combinations(rest,k):
            weighs.append((L,R))
def out(world,wg):
    a=sum(w(world,x) for x in wg[0]);b=sum(w(world,x) for x in wg[1]); return (a>b)-(a<b)
def solvable(ws,d):
    if len(ws)<=1: return True
    if d==0: return False
    for wg in weighs:
        g={}
        for x in ws: g.setdefault(out(x,wg),[]).append(x)
        if len(g)>1 or len(ws)<=1:
            if all(solvable(v,d-1) for v in g.values()): return wg
    return False
print('6 one',bool(solvable(worlds,1)),'two',solvable(worlds,2))
# 7 latin
R1={(0,2),(0,3),(0,4),(1,3),(1,4),(2,4)};R3={(2,0),(3,0),(3,1),(4,0),(4,1),(4,2)}
sols=set();cnt=0
for r0 in permutations(range(1,6)):
  for r1 in permutations(range(1,6)):
    if any(a==b for a,b in zip(r0,r1)): continue
    for r2 in permutations(range(1,6)):
      if any(r2[j] in (r0[j],r1[j]) for j in range(5)): continue
      for r3 in permutations(range(1,6)):
        if any(r3[j] in (r0[j],r1[j],r2[j]) for j in range(5)): continue
        r4=tuple(15-r0[j]-r1[j]-r2[j]-r3[j] for j in range(5))
        if sorted(r4)!=[1,2,3,4,5] or r4[0]!=2: continue
        g=[r0,r1,r2,r3,r4]
        if sum(g[i][j] for i,j in R1)==25 and sum(g[i][j] for i,j in R3)==25: sols.add(r0[4]);cnt+=1
print('7',sols,cnt)
# 9 overlaps in [0,24h)
print('9',len([k for k in range(30) if k*12*60/11<24*60]))
# 10
r=F(1,1)/F(3,2)  # eggs per hen per day
print('10',10*10*r, F(10)/(10*r), F(10)/(10*r))
# 13
a=5;pp=7.5;print('13',3/a+3/pp,pp-a)
# 14
t=F(12)/F(5,4);print('14',t,t/4+(24-t)/2)
# 15
h,g,c=[None]*3
S=(1+F(4,3)+3)/2;print('15',S-F(4,3),S-3,S-1)
# 18
print('18',math.sqrt(50**2-40**2),50+5*30)
# 19
print('19',[(a,b,c) for a in range(5) for b in range(4) for c in range(3) if 3*a+4*b+5*c==13])
# 6 tree
first=(((0, 0), (1, 0)), ((0, 1), (2, 0)))
g={}
for x in worlds: g.setdefault(out(x,first),[]).append(x)
for o,v in g.items(): print('6 outcome',o,v,solvable(v,1))
# 11/16 hand-written expressions (r = sqrt9 = 3); check digits and values
from math import isqrt
E11={100:'99+2-1',99:'99*(2-1)',98:'99-2+1',97:'99-2*1',96:'99-2-1',95:'92+r*1',94:'92+r-1',93:'92+1**9',92:'92*1**9',91:'92-1**9',
90:'92-r+1',89:'92-r*1',88:'92-r-1',87:'29*r*1',86:'91-2-r',85:'91-2*r',84:'9*9+2+1',83:'9*9+2*1',82:'9*9+2-1',81:'9*9*(2-1)'}
import re
for t,e in E11.items():
    v=eval(e.replace('r','3'))
    ds=sorted(re.sub(r'\*\*9','9',e).replace('r','9').translate(str.maketrans('','','+-*()')))
    assert v==t and ds==sorted('1299'),(t,e,v,ds)
print('11/16 ok')
print('8',99+9/9, 77/0.77)
