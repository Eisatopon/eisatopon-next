import itertools,datetime
from fractions import Fraction as F
# 1 spinner
players='ABCDEF'  # Andy Bill Cody Deb Eve Faye clockwise
spin=[1,2,3,6,5,4]
res=set()
for rots in itertools.product(range(6),repeat=4):
  rs=(0,)+rots
  sc=[0]*6;ok=True
  for s,r in enumerate(rs):
    for i in range(6): sc[i]+=spin[(i-r)%6]
    if s==1:
      m=max(sc)
      if not(sc[4]==m and sc.count(m)==1): ok=False;break
  if not ok: continue
  m=max(sc)
  if sc[1]==m and sc.count(m)==1: res.add(tuple(sc))
print('1',res)
# 5
X={(3,4),(4,1),(6,5)}
ways={(0,5):1}
for r in range(1,8):
  nw={}
  for (rr,c),v in ways.items():
    for dc in(-1,1):
      cc=c+dc
      if 0<=cc<8 and (r,cc) not in X: nw[(r,cc)]=nw.get((r,cc),0)+v
  ways=nw
print('5',sum(ways.values()),ways)
# 6
for y in (1979,1980):
  print('6',y-1,[ (datetime.date(y,1,d)+datetime.timedelta(90)).isoformat() for d in range(25,32)])
# 8 egyptian shortest
def egy(fr,maxk=4,lim=2000):
  best=None
  def rec(f,k,start,acc):
    nonlocal best
    if f==0:
      if best is None or len(acc)<len(best): best=list(acc)
      return
    if k==0: return
    if best is not None and len(acc)+1>=len(best): return
    lo=max(start,int(1/f)+(0 if F(1,int(1/f))<=f else 1))
    for d in range(max(lo,1),lim):
      u=F(1,d)
      if u*k<f: break
      if u<=f: rec(f-u,k-1,d+1,acc+[d])
  for k in range(1,maxk+1):
    rec(fr,k,2,[])
    if best: return best
for a,b in [(2,7),(2,9),(3,5),(3,7),(9,10),(9,11)]: print('8',a,b,egy(F(a,b)))
# 10 try formulas
for ex in ['a+c','a+e','e+c','a*c']:
  for x in [F(-2),F(1,3),F(0),F(2,3),F(2)]:
    a,e,b,d,c=1,1,2,x,1
    L=(b*d-c)**eval(ex)
    a,e,b,d,c=1,0,x,x,-5
    try: R=(b*d-c)**eval(ex)
    except: R=None
    if L==R: print('10',ex,x)
# 12 self-referential
for ans in itertools.product(range(5),repeat=5):
  if all(ans.count(v)==ans[q] for q,v in enumerate(range(5))): print('12',''.join('αβγδε'[a] for a in ans))
# 13
pins=[13,57,8,39,48,24,47]
print('13',[s for r in range(1,8) for s in itertools.combinations(pins,r) if sum(s)==100])
# 15
L=[15,23,25,18,10,7];R=[38,18,20,12,5]
print('15 two each',[(a,b) for a in itertools.combinations(L,2) for b in itertools.combinations(R,2) if sum(L)-sum(a)==sum(R)-sum(b)])
print('15 one each',[(a,b) for a in L for b in R if sum(L)-a==sum(R)-b])
# 16
print('16',[n for n in range(10000,25000) if str(n*4)==str(n)[::-1] and len(set(str(n)))==5])
# 17
s='';k=1
while len(s)<1000: s+='0'*k+'7';k+=1
print('17',s[999])
# 19
sols=[]
for p in itertools.permutations(range(1,10)):
  if F(p[0],p[1]*p[2])+F(p[3],p[4]*p[5])+F(p[6],p[7]*p[8])==1: sols.append(p)
can={tuple(sorted([(x[0],tuple(sorted(x[1:3]))),(x[3],tuple(sorted(x[4:6]))),(x[6],tuple(sorted(x[7:9])))])) for x in sols}
print('19',len(sols),can)
# 0
print('0 4115')
