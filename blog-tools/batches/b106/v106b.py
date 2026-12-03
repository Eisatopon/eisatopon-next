import itertools
from fractions import Fraction as F
# 2 triangle: bottom row 6 numbers, all 21 positive distinct <100?
def tri(b):
    rows=[list(b)]
    while len(rows[-1])>1: r=rows[-1]; rows.append([r[i]+r[i+1] for i in range(len(r)-1)])
    return rows
cnt=0;cnt_d=0;ex=None
for b in itertools.product(range(1,20),repeat=6):
    if b[0]+5*b[1]+10*b[2]+10*b[3]+5*b[4]+b[5]>=100: continue
    rows=tri(b); C,B=rows[4][1],rows[4][0]
    if not C>B: continue
    cnt+=1
    flat=sum(rows,[])
    if len(set(flat))==21: cnt_d+=1; ex=rows
print('2 positive',cnt,'distinct',cnt_d,ex)
# 10
ms=[1,2,2,2,3,4,5,5,6,7,7,9,10,11,12]
sols=set()
def rec(rem,acc):
    if not rem: sols.add(tuple(sorted(acc)));return
    c=max(rem); r=list(rem); r.remove(c)
    # largest must be a sum
    for i in range(len(r)):
        for j in range(i+1,len(r)):
            if r[i]+r[j]==c:
                r2=r[:];a,b=r[i],r[j];r2.remove(a);r2.remove(b);rec(r2,acc+[(a,b,c)])
rec(ms,[]);print('10',len(sols),sorted(sols)[:3])
def first(n,k):
    res=[]
    def rec2(rem,acc):
        if res:return
        if not rem: res.append(acc);return
        c=max(rem);r=sorted(rem-{c})
        for a in r:
            b=c-a
            if b>a and b in rem and b!=c: rec2(rem-{a,b,c},acc+[(a,b,c)])
    rec2(set(range(1,n+1)),[]);return res
for n in (24,15):
    s=first(n,0)[0];print(n,s,all(a+b==c for a,b,c in s),sorted(x for t in s for x in t)==list(range(1,n+1)))
# 15 pentagon convex
P=[(4,0),(16,0),(16,9),(12,9),(4,3)]
cr=[(P[(i+1)%5][0]-P[i][0])*(P[(i+2)%5][1]-P[(i+1)%5][1])-(P[(i+1)%5][1]-P[i][1])*(P[(i+2)%5][0]-P[(i+1)%5][0]) for i in range(5)]
print('15',cr,'area',16*9,(16*9)**.5,'hyp',(4**2+3**2)**.5,((12-4)**2+(9-3)**2)**.5,(12**2+9**2)**.5)
# 5 series
print('5',sum(F(1,4**k) for k in range(30))*1.0, 'Archimedes identity',all(sum(F(1,4**k) for k in range(n+1))+F(1,3*4**n)==F(4,3) for n in range(20)))
# 6
for b in range(7): print('6 b',b,F(5*b+(6-b),36))
import random,math
def rp():
    v=[random.gauss(0,1) for _ in range(3)];n=math.sqrt(sum(x*x for x in v));return [x/n for x in v]
# 14
H,h=5,1.8;print('14a',5*H/(H-h))
import sympy as sp
t=sp.symbols('t');x=sp.Function('x')(t)
X=4.5;Y=sp.sqrt(36-X**2);dy=-0.8;dx=-Y*dy/X
print('14b',float(Y),float(dx),sp.nsimplify((dy*X-Y*dx)/X**2),float((dy*X-Y*dx)/X**2))
# 2 full range
res=[]
for P in range(1,69):
 for U in range(1,69):
  for Q in range(1,15):
   for T in range(1,15):
    for R in range(1,9):
     for S in range(1,9):
      if P+5*Q+10*R+10*S+5*T+U>=100: continue
      rows=tri((P,Q,R,S,T,U))
      if rows[4][1]>rows[4][0] and len(set(sum(rows,[])))==21: res.append(rows)
print('2 full',len(res),res)
