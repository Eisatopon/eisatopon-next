import itertools,math
from fractions import Fraction as F
# calculators: use given keys each at most once; find expressions (standard precedence)
def exprs(digits,ops,target,use_all=False):
  keys=list(digits)+list(ops);res=set()
  for r in range(1,len(keys)+1):
    for perm in itertools.permutations(keys,r):
      s=''.join(perm)
      if s[0] in '+-*/' or s[-1] in '+-*/' or any(a in '+-*/' and b in '+-*/' for a,b in zip(s,s[1:])): continue
      if use_all and r<len(keys): continue
      if any(t.startswith('0') and len(t)>1 for t in __import__('re').split(r'[+\-*/]',s)): continue
      try:
        if abs(eval(s)-target)<1e-9: res.add(s)
      except ZeroDivisionError: pass
  return sorted(res,key=len)
print('0',exprs('12345','+',168,True)[:5])
print('2',exprs('347','*',148,True)[:5])
print('5 any',exprs('78410','-/',13)[:8]);print('5 all',exprs('78410','-/',13,True)[:8])
# 1 greek months
m=['Ιανουάριος','Φεβρουάριος','Μάρτιος','Απρίλιος','Μάιος','Ιούνιος','Ιούλιος','Αύγουστος','Σεπτέμβριος','Οκτώβριος','Νοέμβριος','Δεκέμβριος'];print('1',[len(x) for x in m])
# 3: 278 from 1..6 each once with + - * / and parentheses (brute small)
from itertools import permutations
def allvals(nums):
  if len(nums)==1: return {nums[0]:str(nums[0])}
  out={}
  for i in range(1,len(nums)):
    for a,ea in allvals(nums[:i]).items():
      for b,eb in allvals(nums[i:]).items():
        for v,e in [(a+b,f'({ea}+{eb})'),(a-b,f'({ea}-{eb})'),(a*b,f'{ea}*{eb}')]+([(a/b,f'{ea}/{eb}')] if b!=0 else []):
          out.setdefault(v,e)
  return out
found=None
for p in permutations([1,2,3,4,5,6]):
  v=allvals([F(x) for x in p])
  if F(278) in v: found=v[F(278)];break
print('3',found)
# 4 May
for start in range(7):
  days=[(start+i)%7 for i in range(31)]
  if days.count(4)==4 and days.count(0)==4: print('4 may1 weekday (0=Mon)',start)
# 6
print('6',[(x,y) for x in range(0,20) for y in range(0,30) if 3500*x+2000*y==55000])
# 8 DP
N={0:1,1:1}
for e in range(2,20): N[e]=N[e-1]+N[e-2]
print('8',[e for e in N if N[e]>=377][0])
from functools import lru_cache
@lru_cache(None)
def cost(n):
  if n==1: return 0
  return min(max(2+cost(a),1+cost(n-a)) for a in range(1,n))
print('8 dp',cost(377))
# 10 thieves
r=F(1);sh=[]
for k in range(1,101): s=r*F(k,100);sh.append(s);r-=s
k=max(range(100),key=lambda i:sh[i]);den=1
for s in sh: den=den*s.denominator//math.gcd(den,s.denominator)
print('10 largest thief',k+1,'min total',den,'share',sh[k]*den)
# 12
c=[t for t in itertools.combinations_with_replacement(range(1,37),3) if t[0]*t[1]*t[2]==36]
from collections import Counter
cs=Counter(sum(t) for t in c);print('12',[t for t in c if cs[sum(t)]>1])
# 13 bridge
print('13',min(10+5+25+10+10,20+5+25+5+25))
# 15 coffee
def seqs():
  S=['B' if (i%4==3) else 'W' for i in range(400)]
  out={'STACO':[S[o:] for o in range(4)],'TRUCK':[['B','W']*200,['W','B']*200]}
  return out
res=set()
for mname,lst in seqs().items():
  for s in lst:
    for n in range(1,40):
      if s[:n].count('W')==3: res.add((mname,n,s[n:2*n].count('W')))
print('15',sorted(res),sorted({r[2] for r in res}))
# 16 football
sol=[]
for g in itertools.product(range(1,8),repeat=6):
  hd,dh,hr,rh,dr,rd=g
  def pts(a,b): return a+(10 if a>b else 5 if a==b else 0)
  H=pts(hd,dh)+pts(hr,rh);D=pts(dh,hd)+pts(dr,rd);R=pts(rh,hr)+pts(rd,dr)
  if (H,D,R)==(8,14,9): sol.append(g)
print('16',sol)
# 17 pizza
for cm in range(0,10):
  x=9-cm;mo=6-cm
  if mo>=3 and x>=0 and mo+2*x+5+2+2+cm+1==32: print('17 CM',cm,'chicken only',x,'plain',x,'mushroom only',mo,'pep only',5)
# 18
print('18',[(a,b,c) for a in range(1,10) for b in range(10) for c in range(10) if 11*(a+b+c)==100*a+10*b+c and len({a,b,c})==3])
# 16 with subsets of matches
sol=[]
pairs=[('H','D'),('H','R'),('D','R')]
for sub in [s for r in range(1,4) for s in itertools.combinations(pairs,r)]:
  for g in itertools.product(range(1,10),repeat=2*len(sub)):
    P={'H':0,'D':0,'R':0}
    for (a,b),(x,y) in zip(sub,zip(g[::2],g[1::2])):
      P[a]+=x+(10 if x>y else 5 if x==y else 0);P[b]+=y+(10 if y>x else 5 if x==y else 0)
    if (P['H'],P['D'],P['R'])==(8,14,9): sol.append((sub,g))
print('16 subsets',sol[:10],len(sol))
# 9 tandem: simulate strategies
import random
V={'A':3,'S':2,'O':1.5};B=20;L=20
def sim(order,xs):
  # order: list of (pair riding, who dismounts); xs increasing switch points
  t={p:0.0 for p in V};pos={p:0.0 for p in V};bike=0.0;tb=0.0
  riders=set(order[0][0])
  for (pair,drop),x in zip(order,xs+[L]):
    riders=set(pair)
    start=max([tb]+[t[p]+ (bike-pos[p])/V[p] if pos[p]<bike else t[p] for p in riders])
    for p in riders:
      if pos[p]>bike+1e-9: return 1e9
    tb=start+(x-bike)/B;bike=x
    for p in riders: t[p]=tb;pos[p]=x
    walkers=[p for p in V if p not in riders]
    for w in walkers:
      pass
    if drop:
      pos[drop]=pos[drop];  # drop walks from x
  # compute finish: last pair rides to L; walkers walk to L from their pos
  return None
best=(1e9,None)
names=list(V)
def evaluate(plan):
  # plan: list of phases; each phase: (riders tuple, endpoint x). Persons not riding walk forward continuously from where they left.
  wpos={p:0.0 for p in V};wt={p:0.0 for p in V};bike=0.0;tb=0.0;last=None
  for riders,x in plan:
    if x<bike: return 1e9
    # riders must reach bike: those behind walk to it; those ahead impossible
    st=tb
    for p in riders:
      if wpos[p]>bike+1e-9: return 1e9
      st=max(st,wt[p]+(bike-wpos[p])/V[p])
    tb=st+(x-bike)/B;bike=x
    for p in riders: wpos[p]=x;wt[p]=tb
  fin=0
  for p in V:
    fin=max(fin,wt[p]+(L-wpos[p])/V[p]) if True else 0
  return fin if bike>=L-1e-9 or True else 1e9
for it in range(300000):
  k=random.randint(1,4);xs=sorted(random.uniform(0,L) for _ in range(k-1))+[L]
  plan=[(tuple(random.sample(names,2)),x) for x in xs]
  # last phase must end at L (riders arrive); walkers not on final pair must walk to L
  f=evaluate(plan)
  if f<best[0]: best=(f,plan)
print('9 random best',best)
