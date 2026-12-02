import itertools,math,calendar
from fractions import Fraction as F
# 0
res=set()
for y in range(2000,2030):
  for m in range(1,13):
    th=[d for d in range(1,calendar.monthrange(y,m)[1]+1) if calendar.weekday(y,m,d)==3]
    if th[1] in (1,4,9,16,25):
      we=[d for d in range(1,calendar.monthrange(y,m)[1]+1) if calendar.weekday(y,m,d)==2]
      res.add((th[1],we[-1],m==2))
print('0',res)
# 1 triangles 2x4 grid
pts=[(x,y) for x in range(4) for y in range(2)]
cls=set()
for a,b,c in itertools.combinations(pts,3):
  if (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])==0: continue
  d=sorted([(p[0]-q[0])**2+(p[1]-q[1])**2 for p,q in ((a,b),(b,c),(a,c))]);cls.add(tuple(d))
print('1',len(cls),sorted(cls))
# 3
from datetime import date,timedelta
d0=date(2023,1,4);ds=[d0+timedelta(42*k) for k in range(9)];print('3',math.lcm(3,6,14),[str(x) for x in ds])
# 7
on=[i for i in range(1,101) if sum(1 for k in range(1,101) if i%k==0)%2];print('7',on,len(on))
# 9
print('9',2/(1/40000+1/60000),3/(1/40000+1/60000),3/(1/40000+1/60000+1/72000))
# 10 search numerically on fine grid: exact rational
amb=[]
for t in range(0,720*60):  # seconds resolution check via fractions
  pass
sol=[]
for k in range(5):
  u=F(k,5); t=720*u; s=1020*u
  assert (t-s)%60==0; sol.append((t,s))
# brute check: for t in minutes rational multiples of 1/5... general proof: u=u', 300u in 60Z
print('10',[(divmod(int(t),60),divmod(int(s),60)) for t,s in sol])
# 11
print('11',(30*6+20*3)/6)
# 13 knights
n=6
out={}
for a in range(3):
  cfg=[]
  for c in itertools.product([0,1],repeat=n):
    if c[0]!=1: continue  # seat0=Rabbit knight
    ok=True
    for i in range(n):
      k=c[(i-1)%n]+c[(i+1)%n]
      if c[i]==1 and k!=a: ok=False
      if c[i]==0 and k==a: ok=False
    if ok: cfg.append(c)
  out[a]=cfg
  print('13 a=',a,[(c,sum(c)) for c in cfg])
# birthday: exists adjacent pair (both guests, i.e. not seat0? speaker is guest; neighbor any) same type
for a,cfg in out.items():
  ks=set(sum(c) for c in cfg)
  if len(ks)>1:
    good=set()
    for c in cfg:
      if any(c[i]==c[(i+1)%n] for i in range(n)): good.add(sum(c))
    print('13 after birthday a=',a,ks,'->',good)
# 14 cryptarithm
sols=[]
for X in range(10):
  for A in range(1,10):
    for D in range(10):
      m1=A*1000+X*100+X*10+D
      for m2 in range(100,1000):
        c,b,a_=m2//100,(m2//10)%10,m2%10
        p1=m1*a_;p2=m1*b;p3=m1*c;pr=m1*m2
        s1,s2,s3,sp=str(p1),str(p2),str(p3),str(pr)
        if len(s1)!=5 or len(s2)!=5 or len(s3)!=5 or len(sp)!=7: continue
        if s1[2]!=str(X) or s2[4]!=str(X) or s3[0]!=str(X) or s3[4]!=str(X): continue
        sols.append((X,m1,m2,s1,s2,s3,sp))
print('14 any-dots',len(sols))
strict=[s for s in sols if all((ch==str(s[0]))==isX for st,pat in ((str(s[1]),'.XX.'),(str(s[2]),'...'),(s[3],'..X..'),(s[4],'....X'),(s[5],'X...X'),(s[6],'.......')) for ch,isX in zip(st,[p=='X' for p in pat]))]
print('14 strict',strict)
# 16
h=((2*math.pi-4)/5+1/3)*0.6;print('16',h*1000)
# 19
print('19',math.degrees(2))
# 12 pirates: constructive majority path to far targets
import random
random.seed(1)
A=(0.0,0.0);B=(4.0,0.0);C=(1.5,3.0)  # acute
def d(p,q):return math.hypot(p[0]-q[0],p[1]-q[1])
def ok(P,Q):return sum(d(Q,h)<d(P,h)-1e-9 for h in (A,B,C))>=2
for T in [(100,-80),(-60,120),(2,1.2),(300,300)]:
  P=(1.2,2.0);steps=0
  while d(P,T)>1e-3 and steps<20000:
    steps+=1
    if ok(P,T): P=T;break
    best=None
    for _ in range(400):
      r=d(P,T)*random.random()*2+1;th=random.random()*2*math.pi
      Q=(P[0]+r*math.cos(th),P[1]+r*math.sin(th))
      if ok(P,Q) and (best is None or d(Q,T)<d(best,T)): best=Q
    # also allow moves that go farther (to circle back)
    if best is None or d(best,T)>=d(P,T):
      cands=[]
      for _ in range(400):
        r=random.random()*3*d(P,(2,1));th=random.random()*2*math.pi
        Q=(P[0]+r*math.cos(th),P[1]+r*math.sin(th))
        if ok(P,Q):cands.append(Q)
      best=max(cands,key=lambda q:d(q,(2,1)))
    P=best
  print('12',T,'reached' if P==T else 'no',steps)
