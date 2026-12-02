from fractions import Fraction as F
import itertools,math
# 0: positions fraction: h=t/43200, m=t/3600, s=t/60 ; t in [0,43200)
def md(x): return x%1
# (1) pairwise 120: need m-h ≡ ±1/3 and s-m ≡ same sign 1/3 (or arrangement); check all t where m-h ≡ ±1/3: 11t/43200 = k ± 1/3
sol1=[]
for k in range(-1,12):
    for e in (F(1,3),F(-1,3)):
        t=(k+e)*F(43200,11)
        if 0<=t<43200:
            h,m,s=t/43200,t/3600,t/60
            d=sorted([md(h),md(m),md(s)])
            gaps=[d[1]-d[0],d[2]-d[1],1-d[2]+d[0]]
            sol1.append((float(t)/3600,[float(g)*360 for g in gaps]))
ok1=[x for x in sol1 if all(abs(g-120)<1e-9 for g in x[1])]
print('0.1 exact solutions',ok1, 'closest', min(sol1,key=lambda x:max(abs(g-120) for g in x[1])))
# (2) m=h, s opposite: t=43200k/11; s-h = t(1/60-1/43200)=t*719/43200 = 719k/11 ≡ 1/2?
print('0.2',[k for k in range(11) if (F(719*k,11)-F(1,2))%1==0])
# (3) m-h ≡ 1/2 ; s-h ≡ ±1/4
res=[]
for k in range(11):
    t=(k+F(1,2))*F(43200,11)
    h,s=t/43200,t/60
    if (s-h-F(1,4))%1==0 or (s-h+F(1,4))%1==0: res.append(float(t)/3600)
print('0.3',res)
# 1 braids
p=['R','W','B'];i=0
while True:
    i+=1
    if i%2==1: p[0],p[1]=p[1],p[0]
    else: p[1],p[2]=p[2],p[1]
    if p==['R','W','B']: print('1',i);break
# 3
x=next(x for x in range(1,200) if (lambda r1:(lambda r2: r2/2-3==0)(r1/2-1))(x/2-1)); print('3',x)
# 8
print('8',5/(2*(F(1,42000)+F(1,58000))))
# 18
from math import comb
pfull=F(sum(comb(5,k) for k in range(3,6)),32);print('18',pfull+(1-pfull)*F(1,2))
# 19 hex dots: rows 3,4,5,4,3
pts=[]
for r,n in zip(range(-2,3),[3,4,5,4,3]):
    for j in range(n): pts.append((F(2*j-(n-1)),F(r)))  # x units: spacing 2 in half-units; y scaled by sqrt3 irrelevant for collinearity? use real coords
P=[(float(x),float(y)*math.sqrt(3)) for x,y in pts]
lines={}
def key(a,b):
    (x1,y1),(x2,y2)=a,b
    A=y2-y1;B=x1-x2;C=A*x1+B*y1
    g=math.hypot(A,B);A,B,C=A/g,B/g,C/g
    if A<-1e-9 or (abs(A)<1e-9 and B<0): A,B,C=-A,-B,-C
    return (round(A,6),round(B,6),round(C,6))
from collections import defaultdict
L=defaultdict(set)
for i,j in itertools.combinations(range(len(P)),2): L[key(P[i],P[j])]|={i,j}
print('19 total pts',len(P),'lines exactly2',sum(1 for v in L.values() if len(v)==2))
