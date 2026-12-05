from itertools import permutations as P, product
import datetime, sympy as sp
# 0
def score(g,s): 
    k=len(set(g)&set(s)); n=sum(a==b for a,b in zip(g,s)); return k,n
print(0,[''.join(s) for s in P('1234567',3) if all(score(g,s)==(1,0) for g in ['631','237','253','425'])])
# 1
print(1,{y:datetime.date(y,1,1).strftime('%A') for y in range(1700,2500,100)})
# 4
c,h=sp.symbols('c h',positive=True)  # times alone
sol=sp.solve([sp.Eq((h/5)/c+(c/5)/h,sp.Rational(5,12)), sp.Eq(sp.Rational(7,12),5*(1/c+1/h))],[c,h],dict=True)
print(4,sol)
# 8 rates: Peter jam p, cake q; Nikos 2p, 3q. Units: 1 cake, 1 jam.
p,q,T=sp.symbols('p q T',positive=True)
t1=1/(3*q)  # Nikos finishes cake
e1=sp.Eq(t1+(1-p*t1)/(3*p),2)
# second: Nikos jam takes 1/(2p); Peter cake meanwhile q*1/(2p); remaining (1-q/(2p)) at rate 4q
for s in sp.solve(e1,q):
    pass
import itertools
print(8,'solve below')
# 9
F=['μ','π','α']
for a in product(F,repeat=3):
    M,G,S=a
    if len({G,M,S})==3 and False: pass
    if len({G,M,S})==3 and len({M,S,G})==3: pass
    c1=len({G,M,S})==3  # after swap M<->G: (G,M,S)
    c2=len({M,S,G})==3
    if c1 and c2 and len(set(a))<3 or (c1 and c2): print(9,a)
