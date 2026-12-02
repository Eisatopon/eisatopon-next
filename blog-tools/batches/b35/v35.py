import itertools, math, random
from fractions import Fraction as F
import numpy as np
# 0 helicopters: 7 disks radius 50 cover disk radius 100
C=[(0,0)]+[(50*math.sqrt(3)*math.cos(math.radians(30+60*k)),50*math.sqrt(3)*math.sin(math.radians(30+60*k))) for k in range(6)]
bad=0
for r in np.linspace(0,100,401):
    for t in np.linspace(0,2*math.pi,2001):
        x,y=r*math.cos(t),r*math.sin(t)
        if min(math.hypot(x-a,y-b) for a,b in C)>50+1e-6: bad+=1
print('heli uncovered',bad,'6-lower bound chord arc deg',2*math.degrees(math.asin(0.5)),'dist chord mid',100*math.cos(math.radians(30)))
# 1 phone
fa=[math.factorial(n)+1 for n in range(1,10)]
print('phone',[x for x in fa if 100<=x<=9999 and math.isqrt(x)**2==x])
# 2 flights small check: longest decreasing walk >= n-1
def check(n):
    E=list(itertools.combinations(range(n),2));w=random.sample(range(1000),len(E))
    best={v:0 for v in range(n)}
    for (a,b),_ in sorted(zip(E,w),key=lambda t:t[1]):
        ba,bb=best[a],best[b];best[a]=max(ba,bb+1);best[b]=max(bb,ba+1)
    return max(best.values())>=n-1
print('flights',all(check(n) for n in range(3,9) for _ in range(500)))
# 3 quiz
sols=set()
for a3 in range(16):
  for a5 in range(12):
    s=3*a3+5*a5
    for e3 in range(0,11):
        e5=10-e3
        if a3+e3<=15 and a5+e5<=11 and 2*(s+3*e3+5*e5)==3*s: sols.add((s,s+3*e3+5*e5))
print('quiz',[(t,f) for t in range(27) for f in [26-t] if 3*t+5*f==100],sols)
print('pedometer miles',3*5280*20/12/5280)
# 6 degrees 1..6,x on 7 vertices
res=set()
pairs=list(itertools.combinations(range(7),2))
for m in range(1<<21):
    pass
