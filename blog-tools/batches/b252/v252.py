from fractions import Fraction as F
import math, itertools
# 0: 100-digit even digits, |diff|=2
cnt={d:(1 if d else 0) for d in (0,2,4,6,8)}
for _ in range(99):
    cnt={d:sum(cnt.get(e,0) for e in (d-2,d+2)) for d in (0,2,4,6,8)}
print(0,sum(cnt.values())==7*3**49)
# 1: cake fraction
r,a=15,1.5
A=(a/2)*math.sqrt(r*r-a*a)+(r*r/2)*math.asin(a/r)
print(1,(2*A-a*a)/(math.pi*r*r/4))
N=2000;h=r/N;c=0
for i in range(N):
    for j in range(N):
        x,y=(i+.5)*h,(j+.5)*h
        if x*x+y*y<=r*r and (x<=a or y<=a): c+=1
print(1,'mc',c*h*h/(math.pi*r*r/4))
# 2: ant
best=min(abs(sum(s*F(1,4**k) for k,s in enumerate((1,)+t))) for t in [tuple([-1]*49)])
odd=F(1)-sum(F(1,4**k) for k in range(1,50)); print(2,odd==F(2,3)+F(1,3*4**49))
# 3
print(3,F(55,70)/F(45,80))
# 4 coins
sols=lambda V:[(r,y,p) for r in range(14) for y in range(14) for p in range(14) if 19*r+18*y+17*p==13*V]
print(4,'book',sols(16),'shirt',sols(15))
res=set()
for b in sols(16):
  for s in sols(15):
    R=13-b[0]-s[0]-5; Y=13-b[1]-s[1]-2; P=13-b[2]-s[2]
    if R<0 or Y<0 or P<0: continue
    val=19*R+18*Y
    for k in range(0,40):
        t=val-17*k
        if t>0 and t%13==0: res.add((b,s,R,Y,k,t//13))
for x in sorted(res): print(4,x)
# 6 shapes
S=[('κίτρινο','τετράγωνο'),('μπλε','κύκλος'),('κόκκινο','κύκλος'),('μπλε','τρίγωνο'),('κόκκινο','τετράγωνο')]
cand=set(S)
def knows(c,i): return len([s for s in cand if s[i]==c[i]])==1
for rnd in range(1,4):
    ans={s:(knows(s,0),knows(s,1)) for s in cand}
    if rnd<3: cand={s for s in cand if ans[s]==(False,False)}
    else: print(6,[s for s in cand if ans[s]==(True,True)],cand)
# 7
x,y,z=8,10,6;print(7,F(x,2)+F(2*y,5),F(3*y,5)+F(z,3),F(x,2)+F(2*z,3))
# 8
tot=set()
for a in range(0,400):
  for b in range(0,400):
    c=36; A,B,C=a,b,c
    A,B,C=A-B-C,2*B,2*C
    if A<0: continue
    A,B,C=2*A,B-A//2*0-A//2-C,2*C
    A,B,C=a-b-c,2*b,2*c
    A,B,C=2*A,B-A-C,2*C
    if B<0: continue
    A,B,C=2*A,2*B,C-A-B
    if C==36 and C>=0: tot.add(a+b+c)
print(8,tot)
# 9 dog: geodesic area by grid
def vis(p,q):
    # segment p-q avoids open square (0,1.2)^2 ?
    for t in [i/200 for i in range(1,200)]:
        x=p[0]+(q[0]-p[0])*t;y=p[1]+(q[1]-p[1])*t
        if 0<x<1.2 and 0<y<1.2: return False
    return True
P=(0.3,0);A_,B_,C_,D_=(0,0),(1.2,0),(1.2,1.2),(0,1.2)
d=lambda u,v:math.hypot(u[0]-v[0],u[1]-v[1])
def geo(q):
    best=9e9
    if q[1]<=0: return d(P,q)
    if q[0]<=0: best=min(best,0.3+d(A_,q)) if q[1]<=1.2 or True else best
    if q[0]>=1.2: best=min(best,0.9+d(B_,q))
    if q[1]>=1.2: best=min(best,1.5+d(D_,q) if q[0]>=0 else best,2.1+d(C_,q) if q[0]<=1.2 else best)
    if q[0]<=0: best=min(best,0.3+d(A_,q))
    if q[0]>=1.2: best=min(best,0.9+d(B_,q))
    return best
n=1200;h=7/n;c=0
for i in range(n):
  for j in range(n):
    q=(-3.5+(i+.5)*h,-3.5+(j+.5)*h)
    if 0<q[0]<1.2 and 0<q[1]<1.2: continue
    if geo(q)<=3: c+=1
print(9,'grid',c*h*h)
# exact pieces
half=math.pi*9/2; qa=math.pi*2.7**2/4; qb=math.pi*2.1**2/4
# top: x in[0,1.2]... union of disk(D,1.5)∩{x>=0} and disk(C,0.9)∩{x<=1.2} in y>=1.2
m=4000;top=0;hh=1.5/m
for i in range(m):
  for j in range(m):
    x=(i+.5)*hh; y=1.2+(j+.5)*hh
    if (x*x+(y-1.2)**2<=2.25) or (x<=1.2 and (x-1.2)**2+(y-1.2)**2<=.81): top+=1
top*=hh*hh
print(9,'pieces',half+qa+qb+top)
# exact top via formula: lens overlap of quarter-disks
import scipy.integrate as si
f=lambda x: max(math.sqrt(max(2.25-x*x,0)), math.sqrt(max(.81-(x-1.2)**2,0)) if 0.3<=x<=1.2 else 0)
topI=si.quad(f,0,1.5,points=[0.3,1.2],limit=200)[0]
print(9,'exact',half+qa+qb+topI)
# 11
print(11,1-F(1,3)-F(1,4)-F(1,5)-F(1,6))
# 13
for L in range(2,30):
    for n in range(10**(L-1),10**L):
        break
def rot(n):s=str(n);return int(s[-1]+s[:-1])
sol=[]
# n=10m+2, 2*10^(L-1)+m = 2n
for L in range(2,30):
    m=F(2*10**(L-1)-4,19)
    if m.denominator==1 and len(str(10*int(m)+2))==L: sol.append(10*int(m)+2)
print(13,sol)
# 14
lo,hi=99,0
for a10 in range(0,601):
  for b10 in range(a10,601):
    c10=600-a10-b10
    if c10<b10: continue
    if c10<=a10+b10 and b10-a10>=30 and c10-b10>=30:
        lo=min(lo,a10);hi=max(hi,a10)
print(14,lo/10,hi/10)
# 15
def q(n,row=0,cols=()):
    if row==n: return 1
    return sum(q(n,row+1,cols+(c,)) for c in range(n) if all(c!=cc and abs(c-cc)!=row-r for r,cc in enumerate(cols)))
print(15,q(8))
ex=[0,4,7,5,2,6,1,3];print(15,all(ex[i]!=ex[j] and abs(ex[i]-ex[j])!=j-i for i in range(8) for j in range(i+1,8)))
# 17
Ns=[N for N in range(1000) if N%99==51 and N%77==29];print(17,Ns,max((Ns[0]%dd,dd) for dd in range(1,Ns[0]+1)))
# 18
print(18,len(str(math.factorial(100)))-len(str(math.factorial(100)).rstrip('0')))
