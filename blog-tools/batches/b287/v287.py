from itertools import product
from fractions import Fraction as F
from collections import Counter,defaultdict
# 1
sols=[s for s in product([0,1],repeat=4) if (s[0] or s[1] or s[2]) and any(s[i]==0 and s[i+1]==0 for i in range(3)) and (not s[0] or s[2]) and s[1]==s[3]]
print(1,sols)
# 2
res=[]
for tu in range(10,60):
  for we in range(10,60):
    mo=tu+we+2; th=2*mo; fr=23
    v=[mo,tu,we,th,fr]
    if len(set(v))<5: continue
    res.append(v)
print(2,'A',all(v[0]>23 for v in res),'B',all(v[3]==max(v) for v in res),'C',all(sum(v)>110 for v in res),'D',all(sum(v)%2 for v in res))
# 12
a=[F(4,3)*k for k in range(0,451)]; b=[F(7,4)*k for k in range(0,343)]
t=sorted(set(a+b)); cnt=0; last=None
for x in t:
    if last is None or x-last>=F(1,2): cnt+=1; last=x
print(12,cnt,len(a)+len(b))
# 14 Sam Pam: distinct ints >1
P=defaultdict(list)
pairs=[(a,b) for a in range(2,200) for b in range(a+1,200)]
for a,b in pairs: P[a*b].append((a,b))
c1=[p for p in pairs if len(P[p[0]*p[1]])>1]
c2=[p for p in c1 if sum(p)<23]
def pam_knows(p): return len([q for q in P[p[0]*p[1]] if q in set(c2)])==1
c3=[p for p in c2 if pam_knows(p)]
S=Counter(sum(p) for p in c3)
print(14,[p for p in c3 if S[sum(p)]==1])
# 17
print(17,sum(n for n in range(1,301) if n%3==0 or n%5==0 or n%7==0))
# 18 try forms x△y = a x + b y + c x y + d
import itertools
for a_,b_,c_,d_ in itertools.product(range(-3,4),repeat=4):
    f=lambda x,y:a_*x+b_*y+c_*x*y+d_
    ok=all(f(0,x)==x for x in range(-3,4)) and all(f(f(x,y),z)==f(z,f(x,y))+f(x,z)+f(y,z)-2*z for x in range(-3,4) for y in range(-3,4) for z in range(-3,4))
    if ok: print(18,(a_,b_,c_,d_),f(8,9))
# 19-ish nothing; 10 symbolic
import sympy as sp
v,w,x=sp.symbols('v w x',positive=True)
# D carries A distance x; returns to meet B; carries B to x ahead...; by symmetry each rides x; gap: when D drops A at time x/v, B at w*x/v; meeting time r: (x - w x/v)/(v+w)
back=(x-w*x/v)/(v+w)*v  # distance D travels back
# per cycle D's forward net: advances; condition: 3 riders, D ends with C at 5 at same time as others
# Each rider walks 5-x. Position where B is picked: pB = w*x/v + w*(x-w*x/v)/(v+w)
pB=w*x/v + w*(x-w*x/v)/(v+w)
d=x-pB   # spacing between successive pickup points
# pickups at 0, d, 2d ; C rides from 2d to 5 = x  => x = 5-2d
sol=sp.solve(sp.Eq(x,5-2*d),x)[0]
T=sp.simplify(sol/v+(5-sol)/w)
print(10,sp.factor(T))
