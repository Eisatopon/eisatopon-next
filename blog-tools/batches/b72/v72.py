from fractions import Fraction as F
from itertools import combinations
import math,random
# 0 banker: car saves 20 -> meets 10 min before usual home time; walked 60-10
print('0',60-20//2)
# 1 triangles
P=dict(T=(200,8),UR=(373,105),LR=(373,305),B=(200,405),LL=(25,305),UL=(25,105))
segs=[('T','UR'),('UR','LR'),('LR','B'),('B','LL'),('LL','UL'),('UL','T'),('T','B'),('UL','LR'),('UR','LL'),('T','LL'),('T','LR'),('LL','LR')]
# exact coords: regular hexagon
s3=math.sqrt(3)
E={'T':(0,2),'UR':(s3,1),'LR':(s3,-1),'B':(0,-2),'LL':(-s3,-1),'UL':(-s3,1)}
L=[(E[a],E[b]) for a,b in segs]
def inter(l1,l2):
    (x1,y1),(x2,y2)=l1;(x3,y3),(x4,y4)=l2
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    if abs(d)<1e-12: return None
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d; u=((x1-x3)*(y1-y2)-(y1-y3)*(x1-x2))/d
    if -1e-9<=t<=1+1e-9 and -1e-9<=u<=1+1e-9: return (round(x1+t*(x2-x1),6),round(y1+t*(y2-y1),6))
def col(l1,l2):
    (a,b),(c,d)=l1,l2
    cr=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return abs(cr(a,b,c))<1e-9 and abs(cr(a,b,d))<1e-9
# merge collinear segments into lines (T-B etc are distinct lines; LL-LR collinear with nothing else)
n=0
for i,j,k in combinations(range(len(L)),3):
    if col(L[i],L[j]) or col(L[i],L[k]) or col(L[j],L[k]): continue
    p=inter(L[i],L[j]);q=inter(L[j],L[k]);r=inter(L[i],L[k])
    if p and q and r and len({p,q,r})==3: n+=1
print('1 triangles',n)
# 2 gears
n=1
while not (60*n%35==0 and 60*n%80==0): n+=1
print('2',n)
# 3 Johnson numeric
for _ in range(3):
    H=complex(0,0);r=1.7;O=[r*complex(math.cos(a),math.sin(a)) for a in [random.random()*6.28 for _ in range(3)]]
    pts=[O[0]+O[1]-H,O[1]+O[2]-H,O[0]+O[2]-H]
    for i,j,X in [(0,1,pts[0]),(1,2,pts[1]),(0,2,pts[2])]: assert abs(abs(X-O[i])-r)<1e-9 and abs(abs(X-O[j])-r)<1e-9
    a,b,c=pts; R=abs(a-b)*abs(b-c)*abs(c-a)/(2*abs(((b-a).conjugate()*(c-a)).imag)); assert abs(R-r)<1e-9
print('3 ok')
# 4 dance split
from itertools import product
vals=[3]*6+[5]+[6]*4+[9]
ok=[m for m in product([0,1],repeat=12) if sum(v for v,b in zip(vals,m) if b)*2==sum(vals)]
print('4 total',sum(vals),'splits',len(ok))
# 6
for g in range(1,100):
  for b in range(1,100):
    if 6*b==8*g and 6*b==3*g+4*b-5: print('6',g,b,g+b)
# 7
t=(12*60-2022)%(720); h,m=divmod(t,60); a=abs((h*30+m*0.5)-m*6); print('7',h,m,min(a,360-a))
# 8
print('8',[F(p,100) for p in range(1,1000) if 25*F(p,100)==1/F(p,100)])
# 9
print('9',[(a,b) for a in range(1,3000) for b in [None] if False] or [(a,b) for a in range(1,2897) for b in range(a+1,2897) if (a+b)*(b-a+1)==5792])
# 10
for Lf in range(1,200):
    R=F(Lf)-F(Lf,3)-F(Lf,6)-12
    if R>0 and R/2==F(Lf,6): print('10',Lf,'egypt',F(Lf,2),F(Lf,2)+12)
# 11
x=2; print('11',600/(x-1)+600/(x+1),'train', 'passenger',x*800, x*600/(x-1)+x*600/(x+1))
# 14
d=(165-50-35)/2; print('14 trip',d,'first return',35+d,'third return',115+d,'<165')
# 15 billiard: unfold
print('15',2*math.sqrt(13))
# 17
for k in range(0,10):
  for b in range(1,80):
    a=b+2+7*k
    if 3*a==5*b: print('17 a,b,N',a,b,3*a,'today = Friday -',b-1,'days ->',['Δευ','Τρι','Τετ','Πεμ','Παρ','Σαβ','Κυρ'][(4-(b-1))%7])
# 18
c=[(h,m) for h in range(24) for m in range(60) if f'{h:02d}{m:02d}'==f'{h:02d}{m:02d}'[::-1]]; print('18',len(c),c[:5])
# 19
A,B,C,D,Pp,Q=(-5,0),(5,0),(6,2),(-2,6),(0,0),(0,5)
def area(p):
    return abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p))))/2
print('19 total',area([A,B,C,D]),'ABC',area([A,B,C]),'ABD',area([A,B,D]),'cut',area([A,Pp,Q,D]),area([Pp,B,C,Q]))
rot=lambda p:(p[1],-p[0])
print('19 rot', [rot(p) for p in [A,Pp,Q,D]], 'piece2',[Q,Pp,B,C])
M1=((A[0]+B[0])/2,(A[1]+B[1])/2);M2=((C[0]+D[0])/2,(C[1]+D[1])/2);M3=((B[0]+C[0])/2,(B[1]+C[1])/2);M4=((D[0]+A[0])/2,(D[1]+A[1])/2)
print('19 midline1',area([A,M1,M2,D]),'midline2',area([A,B,M3,M4]))
d=lambda p,q:math.dist(p,q)
print('19 midline2 sides',[round(d(*e),3) for e in [(A,B),(B,M3),(M3,M4),(M4,A)]],[round(d(*e),3) for e in [(M3,C),(C,D),(D,M4),(M4,M3)]])
# 5 numeric
def clip(poly,p,q,side):
    cr=lambda r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    out=[]
    for i in range(len(poly)):
        a,b=poly[i],poly[(i+1)%len(poly)];fa,fb=side*cr(a),side*cr(b)
        if fa>=0: out.append(a)
        if fa*fb<0:
            t=fa/(fa-fb); out.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
    return out
def hull(pts):
    pts=sorted(pts)
    cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in pts:
        while len(lo)>=2 and cr(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up)>=2 and cr(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
cnt=0;bad=0
for _ in range(2000):
    a=random.uniform(.5,3);th=random.uniform(0,6.28)
    C1=(0,0);u=(a*math.cos(th),a*math.sin(th));Ru=(-u[1],u[0])
    A1,B1=u,Ru;t=random.uniform(.05,.95);C2=(A1[0]+t*(B1[0]-A1[0]),A1[1]+t*(B1[1]-A1[1]))
    s=random.uniform(.05,.95);sg=random.choice([1,-1])
    # C1-C2 = ((1-s)I + s R) w, R rot by sg*90
    vx,vy=C1[0]-C2[0],C1[1]-C2[1]
    m11,m12,m21,m22=(1-s),-s*sg,s*sg,(1-s)
    det=m11*m22-m12*m21;w=((m22*vx-m12*vy)/det,(-m21*vx+m11*vy)/det)
    A2=(C2[0]+w[0],C2[1]+w[1]);Rw=(-sg*w[1],sg*w[0]);B2=(C2[0]+Rw[0],C2[1]+Rw[1])
    Q=[A1,B1,A2,B2];H=hull(Q)
    if len(H)<4: continue
    # require the hypotenuses be the diagonals: A1,B1 not adjacent in hull
    i,j=H.index(A1),H.index(B1)
    if abs(i-j)%2==1: continue
    cnt+=1
    tot=area(H);p1=area(clip(H,C1,C2,1))
    if abs(p1-tot/2)>1e-7: bad+=1
    if cnt<4: print(round(tot,3),round(p1,3),round(math.hypot(*w),3),round(a,3))
print('5 configs',cnt,'bad',bad)
