from fractions import Fraction as F
from itertools import product,combinations,permutations
import sympy as sp
# 1
for a in range(2,10):
    import math
    v={'aaa':math.log(int(str(a)*3)),'a^(aa)':int(str(a)*2)*math.log(a),'(aa)^a':a*math.log(int(str(a)*2)),'a^(a^a)':a**a*math.log(a)}
    print(1,a,max(v,key=v.get))
print(2,F(34-19,4))
v1,L=sp.symbols('v1 L',positive=True)
print(3,sp.solve([L/(v1-15)-L/v1-F(1,5),L/(v1-18)-L/(v1-15)-F(1,20)],[v1,L]))
# 4 Τολστόι: n θεριστές, ημέρα=1, έργο ανά θεριστή ανά μέρα=1
n=sp.symbols('n',positive=True); A=sp.symbols('A',positive=True)
print(4,sp.solve([n*F(1,2)+n/2*F(1,2)-A, n/2*F(1,2)+1-A/2],[n,A]))
print(6,[b for b in range(9,40) if 64==5*b+4], 8*12+4)
print(7,sp.solve(sp.Eq((30*sp.Symbol('x')+3)/(sp.Symbol('x')+1),12)))
al=lambda w:sum(ord(c)-64 for c in w); print(8,al('RED'),al('BLUE'),al('GREEN'))
print(9,[(h,m) for h in range(1,50) for m in range(1,50) if m+1==2*(h-1) and m-1==h+1])
# 11 βουλευτές
sols=[]
for H in range(3):
  for M in product([0,1],repeat=3):
    for P in product([0,1],repeat=3):
      if sum(P)>1: continue
      h=[i==H for i in range(3)]
      st=[(h[0] or not M[0]) and (not h[0] or P[0]), (h[1] or not P[1]) and (not h[1] or M[1]), (h[2] or not M[2]) and (not h[2] or M[2])]
      ach=[M[i] or P[i] for i in range(3)]
      if all(st) and ach[H] and not any(ach[i] for i in range(3) if i!=H) and M[H]+P[H]==1: sols.append((H,M,P))
print(11,sols)
r=F(1800-1680,36); G=1680-24*r; print(12,r,G,(G+96*r)/96)
print(14,25*25,[(k,(25*k)**2/k) for k in (1,2,3)])
f,r_=sp.symbols('f r',positive=True)
print(16,sp.solve([360/f-360/r_-4,360/(f-3)-360/(r_-3)-6],[f,r_]))
import math
print(17,36*65/360*math.pi/1.5,49*45/360*math.pi/1.7)
print(19,sp.solve([sp.Symbol('b')-sp.Symbol('m')-1,sp.Symbol('b')+sp.Symbol('m')-F(11,10)]))
