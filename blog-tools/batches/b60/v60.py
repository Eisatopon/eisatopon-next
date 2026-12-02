import itertools
from fractions import Fraction as F
from collections import deque
# 0
print('0',99/99,(9*9+9)/9,99+9/9,999/9)
# 2 jealous husbands 5 couples, car cap 3 (needs >=1 driver)
n=5
def ok(group):
  men={i for t,i in group if t=='m'}; women={i for t,i in group if t=='w'}
  return all((i in men) or not men for i in women)
people=[('m',i) for i in range(n)]+[('w',i) for i in range(n)]
start=(frozenset(people),0)
dist={start:0};q=deque([start])
while q:
  s=q.popleft();L,side=s
  here=L if side==0 else frozenset(people)-L
  if not L and side==1: print('2',dist[s]);break
  for k in (1,2,3):
    for g in itertools.combinations(sorted(here),k):
      g=frozenset(g)
      if not ok(g): continue
      nL=L-g if side==0 else L|g
      R=frozenset(people)-nL
      if not ok(nL) or not ok(R): continue
      t=(nL,1-side)
      if t not in dist: dist[t]=dist[s]+1;q.append(t)
# 3 wine
for N in range(2,10**6):
  b=N-1;good=True
  for d in range(2,8):
    if b%5: good=False;break
    b-=b//5;b-=1
  if good and b%5!=0: print('3',N,b);break
# 5 Hector
def seg_overlap(p,q,r,s):
  # axis-aligned segments; return True if they share any point
  (x1,y1),(x2,y2)=p,q;(x3,y3),(x4,y4)=r,s
  ax0,ax1=sorted([x1,x2]);ay0,ay1=sorted([y1,y2]);bx0,bx1=sorted([x3,x4]);by0,by1=sorted([y3,y4])
  return max(ax0,bx0)<=min(ax1,bx1) and max(ay0,by0)<=min(ay1,by1)
dirs=[(0,1),(1,0),(0,-1),(-1,0)]
pos=(F(0),F(0));tot=F(0);segs=[];k=0
while True:
  L=F(1) if k==0 else F(2,3)*tot
  stop=None
  if tot+L>=5280: L=5280-tot;stop='mile'
  d=dirs[k%4];npos=(pos[0]+d[0]*L,pos[1]+d[1]*L)
  # check overlap with earlier non-adjacent segments: find first contact point along new seg
  hit=None
  for j,(a,b) in enumerate(segs[:-1]):
    if seg_overlap(pos,npos,a,b): hit=(j,a,b);break
  if hit:
    # compute first point of contact along direction
    j,a,b=hit
    if d[0]==0: # vertical move at x=pos0; earlier seg horizontal at y=a1 or vertical
      if a[1]==b[1]: c=(pos[0],a[1])
      else: c=(pos[0],max(a[1],b[1]) if d[1]<0 else min(a[1],b[1]))
    else:
      if a[0]==b[0]: c=(a[0],pos[1])
      else: c=(max(a[0],b[0]) if d[0]<0 else min(a[0],b[0]),pos[1])
    print('5 hit at seg',k,'point',c,'dist',float((c[0]**2+c[1]**2)**0.5),'tot',float(tot));break
  segs.append((pos,npos));tot+=L;pos=npos;k+=1
  if stop: print('5 mile',[float(x) for x in pos],float((pos[0]**2+pos[1]**2)**0.5),k);break
# 6
sols=[]
for p in itertools.permutations(range(10),8):
  H,O,C,U,S,P,R,E=p  # T missing -> 9 letters: H O C U S P R E T
  pass
L='HOCUSPRET'
for p in itertools.permutations(range(10),9):
  m=dict(zip(L,p))
  if m['H']==0 or m['P']==0: continue
  v=lambda w:int(''.join(str(m[c]) for c in w))
  if v('HOCUS')+v('POCUS')==v('PRESTO'): sols.append((v('HOCUS'),v('POCUS'),v('PRESTO')))
print('6',sols)
# 8
from collections import defaultdict
sc=defaultdict(set)
for C in range(31):
  for W in range(31-C): sc[30+4*C-W].add(C)
cand=[s for s in sc if s>80 and len(sc[s])==1 and all(len(sc[t])>1 for t in sc if 80<t<s)]
print('8',cand[:3],[sc[s] for s in sorted(cand)[:1]])
# 10
for n in range(30):
  if 6*n+8>=97: print('10 day',n,'hour after noon',97-6*n,'weekday',['Δευ','Τρι','Τετ','Πεμ','Παρ','Σαβ','Κυρ'][n%7]);break
# 16 sweatshirts epistemic
worlds=[w for w in itertools.product([35,21],repeat=3) if w.count(21)<=2]  # (you,Fred,Anna); 3x35 2x21 so at most 2 of 21, at most 3 of 35
def fred_knows(w):
  poss={x[1] for x in worlds if x[0]==w[0] and x[2]==w[2]};return len(poss)==1
W2=[w for w in worlds if not fred_knows(w)]
def anna_knows(w):
  poss={x[2] for x in W2 if x[0]==w[0] and x[1]==w[1]};return len(poss)==1
W3=[w for w in W2 if not anna_knows(w)]
print('16',[w for w in W3 if w[1]==35 and w[2]==35])
# 18 family
res=set()
for g0 in range(0,60):   # John's age at that birthday
  s0=4*g0
  m1=3*(g0+1)-1  # Martha age at year0
  for gap in range(1):
    pass
  ages=sorted([g0,s0,m1])
  # children ages at year0: John g0, Sotiria s0, Martha m1
  if len({g0,s0,m1})<3 or min(ages)<0: continue
  if ages[2]-ages[1]!=1: continue  # two oldest one year apart
  mid=ages[1]
  for now_j in range(g0,120):
    d=now_j-g0
    J,Sx,M=now_j,s0+d,m1+d
    E=2*J
    if E-[J,Sx,M][[g0,s0,m1].index(mid)]!=21 : continue
    T=J+34
    # never after John's birth T == sum others
    bad=any(T-k==(J-k)+(Sx-k)+(M-k)+(E-k) for k in range(0,J+1) if J-k>=0)
    # also future? 'σε καμία στιγμή' -> check up to now only and future
    badf=any(T+k==(J+k)+(Sx+k)+(M+k)+(E+k) for k in range(0,200))
    if not bad and not badf: res.add((T,E,J,Sx,M))
print('18',res)
print('19',1-2+4)
