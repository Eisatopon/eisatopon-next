import math
from fractions import Fraction as F
# 0
g=16*2+4; print('#0',F(g)/F(2,3))
# 1
print('#1',2023+math.lcm(3,6,8,15))
# 2
n=5
for _ in range(5): n=2*n-1
print('#2',n)
# 4
print('#4',.3*15+.4*10+.25*5, (.3*15+.4*10+.25*5)/15)
# 5
ks=[k for k in range(1,200) if 100<=12*k<=1000]
vols=[(60*k**3,k) for k in ks]
print('#5 min',min(vols),(4*min(ks),3*min(ks),5*min(ks)),'max<4m3',max(v for v in vols if v[0]<4_000_000))
# 6
print('#6',F(720,11))
# 8
print('#8',125-32-31-30-29)
# 9 Dudeney clock
th=math.degrees(math.atan2(124,861)); print('#9 theta',th)
for k in range(11):
    m=F(180+360*k)/F(11,2)
    a=float(6*m)%360
    for target in (90-th,90+th,270-th,270+th):
        if abs(a-target)<1.0: print('  k',k,'m',float(m),divmod(float(m),60),'a',a,'target',target)
# 10
n=[n for n in range(1,100) if 55*n+70==56*(n+1)][0]; print('#10 n',n,'max',55*n-(n-1))
# 11
sols=set()
for k in range(6):
    for d in range(10):
        for A in range(10**(5-k-1) if k<5 else 1,10**(5-k)):
            rest=201403-A*(10**(k+1)+10**k)-d*10**k
            if rest<0 or rest%2: continue
            B=rest//2
            if B>=10**k: continue
            nn=A*10**(k+1)+d*10**k+B
            if 10**5<=nn<10**6: sols.add(nn)
print('#11',sols)
# 12
print('#12',[(a,b) for b in range(1,30) for a in range(1,60) if 4*a+9*b==200])
# 13
print('#13',[x for x in range(100,1000,2) if sum(map(int,str(x)))==24])
# 15
a=F(2017-16,3); print('#15',a,a+24)
# 17
seqs=set()
for k in range(0,5000):
    t=[3,k]; s=3+k
    while len(t)<40 and t[-1]<=10**6:
        t.append(s); s+=t[-1]
    if 3072 in t[1:]: seqs.add(k)
print('#17',len(seqs),sorted(seqs))
# 18
x=F(729-81,54); print('#18',x,math.hypot(9,float(x)),27-x)
