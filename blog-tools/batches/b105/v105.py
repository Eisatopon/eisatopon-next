import itertools,math
from fractions import Fraction as F
# 0 reed
print('0',[d for d in range(1,100) if (d+1)**2==d*d+25])
# 1 horse
t=F(145,14)*23; print('1 extra',t,'total',145+t,float(145+t))
# 2 emerald
import sympy as sp;x,y=sp.symbols('x y');print('2',sp.solve([x+y/5-10000,y+x/7-10000],[x,y]))
# 3
s=[];L='XAUBVCYDEZ'
for p in itertools.permutations(range(10)):
    m=dict(zip(L,p))
    if 0 in (m['A'],m['B'],m['C'],m['D'],m['X']):continue
    n=lambda w:int(''.join(str(m[c]) for c in w))
    if n('AXXXU')+n('BXXV')+n('CXXY')+n('DEXXZ')==n('XXXXX'):s.append(m)
print('3',len(s),set(q['X'] for q in s),s[0])
# 4 balances: p=1 unit
for r,b,g in itertools.product(range(1,20),repeat=3):
    if 5+r==2*r+b and g+b+r==8+r and 2*g==2*r+2*b: print('4 r,b,g',r,b,g,'ans',2*r+g)
# 5
print('5',[n for n in range(1,400) if n%4==2 and n%5==1 and n%7==1])
# 6 Delannoy
D=[[1]*4 for _ in range(4)]
for i in range(1,4):
    for j in range(1,4):D[i][j]=D[i-1][j]+D[i][j-1]+D[i-1][j-1]
print('6',D)
# 7 billiard: unfold
P=(1.75,0);A2=(4,2);t=(1-0)/2;xt=P[0]+(A2[0]-P[0])*0.5;print('7 top x real',4-xt,'dist C',2-(4-xt),'side hit y',(2-1.75)/(2.25)*2)
# 8
a=[25];[a.append(a[-1]+sum(map(int,str(a[-1])))) for _ in range(8)];print('8',a)
# 12
s=[1049760,58320,3888,324,36,6];print('12',[s[i]/s[i+1] for i in range(5)])
# 13
sol=[]
for p in itertools.permutations(range(1,10)):
    sq=p[:5];ci=p[5:]
    if sq[3]==6 and all(ci[i]==sq[i]+sq[i+1] for i in range(4)): sol.append(p)
print('13',sol)
# 15
print('15',[1+14*k for k in range(5)],[101-97*k for k in range(4)])
# 16
v=[15];ops=[lambda z:z/3,lambda z:z+3,lambda z:z*3,lambda z:z-3]
for i in range(12): v.append(ops[i%4](v[-1]))
print('16',v)
# 17 squares
pts={(1,0),(2,0),(0,1),(1,1),(2,1),(3,1),(0,2),(1,2),(2,2),(3,2),(1,3),(2,3)}
sq=set()
for a in pts:
    for b in pts:
        if a==b:continue
        dx,dy=b[0]-a[0],b[1]-a[1];c=(b[0]-dy,b[1]+dx);d=(a[0]-dy,a[1]+dx)
        if c in pts and d in pts: sq.add(frozenset([a,b,c,d]))
from collections import Counter
print('17',len(sq),Counter(sorted(((min(abs(q[0]-r[0])**2+abs(q[1]-r[1])**2 for q in s for r in s if q!=r))) for s in sq)))
# 18
g=[[20,22,19,21],[17,19,16,None],[19,21,None,20],[16,18,15,None]]
print('18',[r[0]+1 for r in g],[r[0]-1 for r in g])
# 19
def w(n):
    s=0
    for d in str(n): s=(s+int(d))%7; s=s*3%7
    return s
print('19 algo ok',all(w(n)==(n*10)%7*0+ (n*3)%7*0 + w(n) for n in [1]), )
def wil(n):
    s=0;ds=str(n)
    for i,d in enumerate(ds):
        s=(s+int(d))%7
        if i<len(ds)-1: s=3*s%7
    return s
print('19',all(wil(n)==n%7 for n in range(100000)),wil(325),F(7-F(1,7),7),float(1-F(1,49)),all((3**(2*n+1)+2**(n+2))%7==0 for n in range(200)))
