import math
from fractions import Fraction as F
# 3 coconuts
def ok(n,morning_extra):
    for _ in range(5):
        if (n-1)%5: return False
        n=(n-1)//5*4
    return (n%5==0) if not morning_extra else (n%5==1)
print(3,next(n for n in range(1,10**6) if ok(n,False)), next(n for n in range(1,10**6) if ok(n,True)))
# 9
R=6371;h=500;th=2000/R
A=(R,0);P=((R+h)*math.cos(th),(R+h)*math.sin(th))
v=(P[0]-A[0],P[1]-A[1]); e=math.degrees(math.atan2(v[1],v[0]))
print(9, 90-e if False else round(math.degrees(math.asin((v[0])/math.hypot(*v))),2))
# 10 cube walk
import itertools
V=list(itertools.product([0,1],repeat=3))
p={(0,0,0):F(1)}
for _ in range(4):
    q={}
    for x,pr in p.items():
        for i in range(3):
            y=list(x);y[i]^=1;y=tuple(y);q[y]=q.get(y,0)+pr/3
    p=q
print(10,p[(0,0,0)])
# 11
for f in range(100,1000):
    a,b,c=map(int,str(f))
    if a*b*c==100:
        C=round((f-32)*5/9); print(11,f,C,sum(map(int,str(abs(C)))))
# 14 price x cents (<2000); change 2000-x = P pounds, p pence; given p pounds P pence; minus 83 = x/4
for x in range(1,2000):
    ch=2000-x; P,pp=divmod(ch,100)
    if pp>=100: continue
    wrong=pp*100+P
    if 4*(wrong-83)==x: print(14,x,ch,wrong)
# 16 pirates
def okp(n):
    for _ in range(4):
        if (n-1)%4: return False
        n=n-1-(n-1)//4
    return n%4==0
print(16,next(n for n in range(1,10**6) if okp(n)))
