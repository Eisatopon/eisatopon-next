import math, random, itertools
from fractions import Fraction as F
# 0
print('0 participations',9345016+2*1700897+3*271213+4*3862, (9345016+2*1700897+3*271213+4*3862)%2)
# 1 digit iteration
def step(n):
    s=str(n);e=sum(int(c)%2==0 for c in s);o=len(s)-e
    return int(f'{e}{o}{len(s)}')
bad=[]
for n in list(range(1,200000))+[random.randrange(10**30) for _ in range(20000)]:
    x=n
    for _ in range(20): x=step(x)
    if x!=123: bad.append(n)
print('1 bad',bad[:5],len(bad))
print('1 phi vs km',1.6180339887/1.609344)
# Galton: P(all three same)
print('1 galton',F(2,8))
# 3 clocks: angle function
def ang(h_deg,m_deg):
    d=abs(h_deg-m_deg)%360
    return min(d,360-d)
def clock(t,rate):  # t hours after noon, displayed time = rate*t
    T=rate*t
    m=(T*360)%360; h=(T*30)%360
    return ang(h,m)
# count roots of f(t)=clock(t,1)-clock(t,.5) on (0,24] by fine sampling + exact approach: piecewise linear
N=24*3600*20
cnt=0;prev=None;zeros=[]
ts=[i/ (N/24) for i in range(N+1)]
fs=[clock(t,1)-clock(t,.5) for t in ts]
for i in range(1,len(fs)):
    if fs[i]==0 or (fs[i-1]!=0 and (fs[i-1]>0)!=(fs[i]>0)):
        if fs[i]==0 or abs(fs[i-1])<5 and abs(fs[i])<5: zeros.append(ts[i])
# dedupe
z=[]
for t in zeros:
    if not z or t-z[-1]>1e-3: z.append(t)
print('3 equal-angle times in (0,24]:',len(z),[round(x,4) for x in z[:6]])
