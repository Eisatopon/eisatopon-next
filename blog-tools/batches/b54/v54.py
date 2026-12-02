import itertools,math
from fractions import Fraction as F
# 1 clock
print('1',F(90)/F(11,2),'min ->',90/5.5)
# 2 coins: exact for small n check symmetry
from math import comb
def p(n):
  return sum(F(comb(n+1,a),2**(n+1))*sum(F(comb(n,c),2**n) for c in range(a)) for a in range(n+2))
print('2',[p(n) for n in (1,2,5,10)])
# 3 Sisyphus
import sympy as sp
s=sp.symbols('s');f=sp.Rational(1,10)+sp.Rational(1,2)*s+sp.Rational(2,5)*s**2
print('3',sp.expand(f.subs(s,f)).coeff(s,2))
# 4 triangles on triangular grid side 5 (21 points)
pts=[(2*i-r,r) for r in range(6) for i in range(r+1)]
col=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])==0
print('4',len(pts),sum(1 for a,b,c in itertools.combinations(pts,3) if not col(a,b,c)))
# 6 tanks
def tot(rf,rb,r): return min(200*r,rf)+min(80*r,rb)
opts={'A':(52,25),'B':(77,0),'C':(75,2),'D':(55,22),'E':(65,12)}
for r in [0.05,0.1,0.2,0.25,0.275,0.3,0.5,1]:
  print('6',r,{k:round(tot(*v,r),2) for k,v in opts.items()})
# 7
print('7',[m for m in range(1,3000) if m*m//m+m==2020])
# 8 digit sums
ds=lambda n:sum(map(int,str(n)))
print('8',ds(72)+ds(99),ds(27)+ds(45),ds(18)+ds(39),ds(21)+ds(36),ds(12)+ds(28),ds(13)+ds(21))
# 9
op=lambda a,b:int(str(2*(a+b))+str(3*(b-a)))
print('9',[op(4,8),op(5,9),op(1,7),op(2,3)],op(6,7))
# 12
s=[98];d=19
while len(s)<10: s.append(s[-1]-d);d-=2
print('12',s,100*s[2]+s[6]-s[9])
# 13 bridge
print('13',3+1+10+3+3)
# 15 pirates brute force small: positions 0=J,1..5 crew circle
best=-1
for J in range(100,-1,-1):
  # need 3 crew yes; only independent set {1,3,5} among crew in 6-cycle with J at 0
  # check by brute force over yes-sets
  ok=False
  for ys in itertools.combinations(range(1,6),3):
    if any((a-b)%6 in (1,5) for a,b in itertools.combinations(ys,2)): continue
    # minimal coins: each yes > neighbours; set non-yes crew to 0
    need={}
    c={0:J}
    for y in ys:
      nb=[(y-1)%6,(y+1)%6];m=max(J if 0 in nb else 0,0)+1;need[y]=m
    if J+sum(need.values())<=99: ok=True
  if ok: best=J;break
print('15',best)
# 16 crowns: 1 crown = x stamps = y pins = z magnets; values per item 1/x,1/y,1/z
sol=[]
for base in range(1,200):
  for x,y,z in itertools.permutations([base,base+1,base+2]):
    if F(9,z)==F(8,y)+1 and F(8,x)==F(6,z)+2 and F(6,x)==F(4,y)+2: sol.append((x,y,z,x+y+z))
print('16',sol)
# 18
print('18',comb(10,2)*comb(7,2))
# 19
H,K,T=sp.symbols('H K T');print('19',sp.solve([H+K-85,H+T-75,K+T-60],[H,K,T]))
