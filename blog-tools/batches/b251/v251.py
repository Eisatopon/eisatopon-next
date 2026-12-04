import datetime, itertools
from fractions import Fraction as F
# #1 fly with wind: tourists closing 8 km/h, meet after 3h at 15 km from A. Fly starts at B, flies toward A against wind (10-2=8), back with wind (12)
t=F(3); pos_meet=F(15)
# net displacement B(24)->15 : -9 ; time against a, with b: a+b=3, -8a+12b=-9 -> 
a=F(45,20); b=t-a; print('#1',a,b,8*a+12*b, -8*a+12*b)
# simulate
fA=0;fB=24;fly=24;dirn=-1;dist=0;tt=0;dt=F(1,100000)
import math
fA=0.0;fB=24.0;fly=24.0;dirn=-1;dist=0.0;dt=1e-5
while fB-fA>1e-6:
    v=8 if dirn==-1 else 12
    fly+=dirn*v*dt; dist+=v*dt; fA+=5*dt; fB-=3*dt
    if dirn==-1 and fly<=fA: dirn=1
    elif dirn==1 and fly>=fB: dirn=-1
print('#1 sim',dist)
# #4 even weeks across years
best=0;worst=99
for y in range(1900,2300):
    d=datetime.date(y,1,1)
    while d.weekday()!=0: d+=datetime.timedelta(1)
    ev=0
    for w in range(52):
        s=sum((d+datetime.timedelta(w*7+i)).day for i in range(7)); ev+=s%2==0
    best=max(best,ev);worst=min(worst,ev)
print('#4 max even',best,'min',worst)
# #5
print('#5',[(n,x) for n in range(2,200) for x in range(1,n+1) if F(n*(n+1)//2-x,n-1)==F(45,4)])
# #10
print('#10',next(n for n in range(28,10**6,28) if n%100==28 and sum(map(int,str(n)))==28))
# #11
print('#11',1000-F(1000)*F(46,50)*F(185,200))
# #13
print('#13',[D for D in range(1,1000) if F(D,6)+100<F(D,2)+10<F(D,4)+78 and F(D,4)+78<D and F(D,6)+100<D and F(D,2)+10<D])
# #14 each year some month has 7th on Sunday
ok=all(any(datetime.date(y,m,7).weekday()==6 for m in range(1,13)) for y in range(1900,2400)); print('#14',ok)
# #16 squirrel
def sq(N):
    n=0;x=F(N)
    while True:
        n+=1
        if x==n: return n
        x-=n
        if x<=0: return None
        e=x/100
        if e.denominator!=1: return None
        x-=e
        if x<=0: return None
print('#16',[(N,sq(N)) for N in range(1,20000) if sq(N)])
# #17 two eggs 31 floors: minimal worst-case drops
k=next(k for k in range(1,40) if k*(k+1)//2>=31); print('#17',k)
# #18
print('#18',[(a,a*a,b,b*b) for a in range(32,100) for b in range(32,100) if a*a-b*b==909 and 1000<=a*a<=9999 and 1000<=b*b<=9999 and all(int(x)-int(y) in (1,-1) for x,y in zip(str(a*a),str(b*b)))])
# #19
print('#19',next(n for n in range(1,100) if n*(n+1)//2+1>=1000), 44*45//2+1)
