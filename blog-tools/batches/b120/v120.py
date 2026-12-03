import itertools, math, datetime
from collections import deque
from fractions import Fraction as F
# 0 river: F,M,B1,B2,G1,G2,P(police),T(thief)
P=['F','M','B1','B2','G1','G2','P','T'];drivers={'F','M','P'}
def ok(side):
    s=set(side)
    if 'F' in s and 'M' not in s and ({'G1','G2'}&s): return False
    if 'M' in s and 'F' not in s and ({'B1','B2'}&s): return False
    if 'T' in s and 'P' not in s and (s-{'T'}): return False
    return True
start=(frozenset(P),0);goal=frozenset()
prev={start:None};q=deque([start])
while q:
    left,b=q.popleft()
    if not left: end=(left,b);break
    here=left if b==0 else frozenset(P)-left
    for k in (1,2):
        for grp in itertools.combinations(sorted(here),k):
            if not (set(grp)&drivers): continue
            nl=left-set(grp) if b==0 else left|set(grp)
            if ok(nl) and ok(frozenset(P)-nl):
                st=(frozenset(nl),1-b)
                if st not in prev: prev[st]=((left,b),grp);q.append(st)
path=[];s=end
while prev[s]: path.append(prev[s][1]);s=prev[s][0]
path=path[::-1];print('0 crossings',len(path),path)
# 3
print('3',[n for n in range(10,100) if len(set(str(n)))==2 and 10000<=n**3<=99999 and len(set(str(n**3)))==5 and not set(str(n))&set(str(n**3))])
# 4
c=0;lst=[]
d=datetime.date(1990,1,1)
while d<datetime.date(2012,1,1):
    if d.day*d.month==d.year%100: c+=1;lst.append(d)
    d+=datetime.timedelta(1)
print('4',c,[x.isoformat() for x in lst])
# 5
print('5',[n for n in range(1000,10000) if len(set(str(n)))==4 and int(''.join(sorted(str(n),reverse=True)))-int(''.join(sorted(str(n))))==n])
# 7
import sympy as sp
R=sp.symbols('R',positive=True)
sol=sp.solve(4+(2+R-sp.sqrt(5))**2-(R+1)**2,R);print('7',sol,[float(2*s) for s in sol])
# 8
res=[]
for p in itertools.permutations('123456789'):
    s=''.join(p)
    if all(int(s[:k])%k==0 for k in range(1,10)): res.append(s)
print('8',res)
# 15 chain x=12
x=12;base=[k*x for k in range(1,8)];apex=[180-2*b for b in base];print('15',base,apex,'outer',x,7*x,180-x-7*x)
# 16 jugs 8,5,3
cap=(8,5,3);st=(8,0,0);prev={st:None};q=deque([st])
while q:
    s=q.popleft()
    if s[0]==4 and s[1]==4: break
    for i in range(3):
        for j in range(3):
            if i!=j and s[i]>0 and s[j]<cap[j]:
                t=list(s);m=min(s[i],cap[j]-s[j]);t[i]-=m;t[j]+=m;t=tuple(t)
                if t not in prev: prev[t]=s;q.append(t)
p=[];x_=s
while x_: p.append(x_);x_=prev[x_]
print('16',p[::-1],len(p)-1)
print('18',F(2,3)*6*7)
# 15 construct zigzag: A=(0,0); ray1 angle 0, ray2 angle 12deg; equal segments
a=math.radians(12);u1=(1,0);u2=(math.cos(a),math.sin(a))
pts=[(0.0,0.0)];cur=(0.0,0.0);ray=0;prevp=None
# first point on ray1 at distance 1 from A
P1=(1.0,0.0);seq=[(0,0),P1];r=1
for k in range(8):
    last=seq[-1];u=u2 if r==1 else u1
    # find t>0 such that |t*u - last|=1 and point differs from seq[-2]
    bq=-2*(u[0]*last[0]+u[1]*last[1]);cq=last[0]**2+last[1]**2-1
    disc=bq*bq-4*cq
    if disc<0: break
    ts=[(-bq+math.sqrt(disc))/2,(-bq-math.sqrt(disc))/2]
    cand=[(t*u[0],t*u[1]) for t in ts if t>1e-9]
    cand=[p for p in cand if math.dist(p,seq[-2])>1e-6]
    if not cand: break
    seq.append(max(cand,key=lambda p:p[0]));r=1-r
def ang(o,p,q):
    v=(p[0]-o[0],p[1]-o[1]);w=(q[0]-o[0],q[1]-o[1])
    return math.degrees(math.acos((v[0]*w[0]+v[1]*w[1])/math.hypot(*v)/math.hypot(*w)))
print('15 pts',len(seq),[ (round(p[0],3),round(p[1],3)) for p in seq])
for i in range(1,len(seq)-1):
    print('tri',i,round(ang(seq[i],seq[i-1],seq[i+1]),3))
