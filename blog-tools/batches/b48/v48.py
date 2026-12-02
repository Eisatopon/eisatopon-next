import itertools,math
from fractions import Fraction as F
import sympy as sp
# 0 paint
print('0', F(5,3))
# 1 rooms
print('1',sum(1 for r in range(1,511) if r%2==0 and r%3!=0))
# 2
a,d=sp.symbols('a d');s=sp.solve([5*a+10*d-100,7*(2*a+d)-(3*a+9*d)],[a,d]);print('2',[s[a]+k*s[d] for k in range(5)])
# 3
S,V=sp.symbols('S V',positive=True)
sol=sp.solve([12/(S-2)+12/(V+2)-4,12/(V-2)+12/(S+2)-3],[S,V],dict=True);print('3',sol)
# 4
a_=sp.symbols('a',positive=True);e=9/a_;d_=12/e;g=11/d_;b=8/g;h=10/a_;c=13/h;f=7/b;print('4',sp.simplify(f*c),float(f*c))
# 5 horse
A=sp.symbols('A');aa=sp.solve(sp.Eq(A/8+(32-A)/3,A/4+(32-A)/8),A)[0];T=aa/8+(32-aa)/3;print('5',aa,T,2*T+3)
# 6 bug
dirs={'U':(0,1),'D':(0,-1),'L':(-1,0),'R':(1,0)};p=F(0)
for seq in itertools.product('UDLR',repeat=4):
  if any(seq[i]==seq[i+1] for i in range(3)): continue
  x=sum(dirs[c][0] for c in seq);y=sum(dirs[c][1] for c in seq)
  if (x,y)==(2,2): p+=F(1,4)*F(1,3)**3
print('6',p)
# 8
print('8',2**4)
# 9 lake
def tot(R): return sum(2*math.asin(c/(2*R)) for c in (1798,1798,2162))-math.pi
lo,hi=1081.0001,10000
for _ in range(200):
  m=(lo+hi)/2
  (lo,hi)=(m,hi) if tot(m)>0 else (lo,m)
R=(lo+hi)/2;print('9 R',R,'AE',math.sqrt((2*R)**2-1922**2))
# 10 wallets
types=set(itertools.permutations('GSBMM'))
def outs(k):
  return [(g,s,k-g-s) for g in range(k+1) for s in range(k+1-g)]
def ok(t,o):
  if t=='M': return all(c<=10 for c in o)
  i='GSB'.index(t);return o[i]==sum(o)
best=None
for tot_ in range(0,12):
  for ks in itertools.product(range(tot_+1),repeat=5):
    if sum(ks)!=tot_: continue
    # adversary wins if exists outcome with all wallets ambiguous
    adv=False
    for O in itertools.product(*[outs(k) for k in ks]):
      cons=[t for t in types if all(ok(t[i],O[i]) for i in range(5))]
      if not cons: continue
      if all(len({t[i] for t in cons})>1 for i in range(5)): adv=True;break
    if not adv: best=(tot_,ks);break
  if best: break
print('10',best)
# 12 reasoning only
# 13 hats
from collections import defaultdict
N=200
pairs=[(x,y) for x in range(2,N) for y in range(x,N) if x+y<=N]
byP=defaultdict(list);byS=defaultdict(list)
for p in pairs: byP[p[0]*p[1]].append(p);byS[p[0]+p[1]].append(p)
def st1(p): return len({q[0]+q[1] for q in byP[p[0]*p[1]]})>1
def st2(p): return len({q[0]*q[1] for q in byS[p[0]+p[1]] if st1(q)})>1
def st3(p): return len({q[0]+q[1] for q in byP[p[0]*p[1]] if st1(q) and st2(q)})>1
def st4(p): return len({q[0]*q[1] for q in byS[p[0]+p[1]] if st1(q) and st2(q) and st3(q)})==1
res=[p for p in pairs if p[0]+p[1]<=N//2 and st1(p) and st2(p) and st3(p) and st4(p)]
print('13',res[:10])
# 15 zoo
ani=['Τίγρη','Ζέβρα','Λεοπάρδαλη','Ρινόκερος','Καμηλοπάρδαλη','Αντιλόπη','Στρουθοκάμηλος','Αγριογούρουνο','Κροκόδειλος','Ερωδιός','Φίδι']
E_=[('Τίγρη',x) for x in ['Ζέβρα','Λεοπάρδαλη','Ρινόκερος','Καμηλοπάρδαλη','Αντιλόπη','Στρουθοκάμηλος']]+[('Λεοπάρδαλη',x) for x in ['Ζέβρα','Αγριογούρουνο','Αντιλόπη','Καμηλοπάρδαλη','Στρουθοκάμηλος']]+[('Κροκόδειλος',x) for x in ['Στρουθοκάμηλος','Ερωδιός']]+[('Αγριογούρουνο',x) for x in ['Τίγρη','Κροκόδειλος','Ζέβρα']]+[('Φίδι',x) for x in ['Αγριογούρουνο','Τίγρη','Κροκόδειλος','Λεοπάρδαλη']]
for k in range(1,6):
  f=None
  for col in itertools.product(range(k),repeat=len(ani)):
    c=dict(zip(ani,col))
    if all(c[a]!=c[b] for a,b in E_): f=c;break
  if f: print('15',k,f);break
# 16
print('16',sum(1 for n in range(1000,2000) if all(int(a)+int(b)<10 for a,b in zip(str(n),str(n+1)))))
# 17 gerrymander
G=['DDDRD','DRDRD','RDRDR','RDRRD','RRDDR']
cells=[(r,c) for r in range(5) for c in range(5)]
def nb(p): r,c=p;return [(r+a,c+b) for a,b in ((1,0),(-1,0),(0,1),(0,-1)) if 0<=r+a<5 and 0<=c+b<5]
# enumerate connected 5-sets
polys=set()
def grow(s):
  if len(s)==5: polys.add(frozenset(s));return
  for p in s:
    for q in nb(p):
      if q not in s and q>min(s): grow(s|{q})
for c0 in cells: grow(frozenset([c0]))
polys=list(polys)
def solve(party,need=4):
  out=[]
  def rec(left,chosen):
    if out: return
    if not left:
      if sum(sum(G[r][c]==party for r,c in p)>=3 for p in chosen)>=need: out.append(chosen)
      return
    first=min(left)
    for p in polys:
      if first in p and p<=left: rec(left-p,chosen+[p])
  rec(frozenset(cells),[]);return out
for party in 'RD':
  s=solve(party);print('17',party,[sorted(p) for p in s[0]] if s else None)
# 9 exact check
import mpmath as mp
mp.mp.dps=40
print('9 exact', 2*mp.asin(mp.mpf(899)/1922)*2+2*mp.asin(mp.mpf(1081)/1922)-mp.pi, mp.mpf(1922)*mp.sqrt(3))
# 13 bigger N, restrict sums<=60
N=1500
pairs=[(x,y) for x in range(2,N) for y in range(x,N) if x+y<=N]
byP=defaultdict(list);byS=defaultdict(list)
for p in pairs: byP[p[0]*p[1]].append(p);byS[p[0]+p[1]].append(p)
print('13 big',[p for p in pairs if p[0]+p[1]<=60 and st1(p) and st2(p) and st3(p) and st4(p)])
# 7 torches: polygon visibility by sampling
poly=[(0,0),(13,0),(13,4),(11,4),(11,2),(9,2),(9,4),(4,4),(4,2),(2,2),(2,4),(0,4)]
notches=[(2,4,2,4),(9,11,2,4)]
def inside(x,y): 
  if not(0<=x<=13 and 0<=y<=4): return False
  return not any(a<x<b and c<y<=d for a,b,c,d in notches)
def vis(p,q,n=200):
  return all(inside(p[0]+(q[0]-p[0])*t/n,p[1]+(q[1]-p[1])*t/n) for t in range(n+1))
pts=[(x/4,y/4) for x in range(53) for y in range(17) if inside(x/4,y/4)]
corners=[(0,4),(13,4)]
both=[p for p in pts if vis(p,(0,4)) and vis(p,(13,4))]
print('7 points seeing both bottom corners:',both[:5])
def covers(T):
  return all(any(vis(t,q) for t in T) for q in pts)
print('7 two torches (4,2),(9,2) cover:',covers([(4,2),(9,2)]))
# 15 verify given partition
part=[['Τίγρη','Κροκόδειλος'],['Λεοπάρδαλη','Ρινόκερος','Ερωδιός'],['Αγριογούρουνο','Καμηλοπάρδαλη','Αντιλόπη','Στρουθοκάμηλος'],['Φίδι','Ζέβρα']]
assert sorted(sum(part,[]))==sorted(ani)
assert not any((a,b) in E_ or (b,a) in E_ for g in part for a in g for b in g);print('15 partition ok')
# 18 cube sections
import numpy as np
def section(n,d):
  V=[np.array(v,float) for v in itertools.product([0,1],repeat=3)]
  pts=[]
  for a in V:
    for b in V:
      if sum(abs(a-b))==1 and tuple(a)<tuple(b):
        fa,fb=n@a-d,n@b-d
        if fa*fb<0: pts.append(a+(b-a)*fa/(fa-fb))
        elif fa==0: pts.append(a)
  P=np.unique(np.round(pts,9),axis=0);c=P.mean(0);u=P[0]-c;u/=np.linalg.norm(u);w=np.cross(n/np.linalg.norm(n),u)
  P=sorted(P,key=lambda p:math.atan2((p-c)@w,(p-c)@u))
  L=[round(float(np.linalg.norm(P[i]-P[i-1])),4) for i in range(len(P))]
  return len(P),L
for name,n,d in [('equi',(1,1,1),0.5),('isos',(1,1,2),0.6),('scal',(1,2,3),0.9),('square',(0,0,1),0.5),('rect',(1,1,0),1),('rhombus',(2,1,1),2),('trapez',(1,1,2),2.3),('pent',(1,2,3),2),('hexreg',(1,1,1),1.5)]:
  print('18',name,section(np.array(n,float),d))
for name,n,d in [('trapez',(1,0,2),1.5),('trapez2',(2,1,0),1.5),('pent2',(1,2,3),2.5),('pent3',(2,2,1),3)]:
  print('18',name,section(np.array(n,float),d))
