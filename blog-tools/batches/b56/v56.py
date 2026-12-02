import itertools,math
from fractions import Fraction as F
# 0 3:30
print('0',abs(30*3.5-180))
# 1 tunnel
for v in (55,35):
  print('1 v',v,'fast rate',F(v+55,25),'slow rate',F(v+35,20))
# 3
best=None
for b in range(0,200,8):
  arrB=b+10
  tr=next(t for t in range(0,400,6) if t>=arrB)
  if tr+12+5<=120: best=b
print('3 bus at 8:00 +',best)
# 4
th=math.degrees(math.asin(math.sin(math.radians(45))/(4/3)));print('4',th,3-3*math.tan(math.radians(th)))
# 6 clock
a=sp=None
import sympy as sp
al=sp.symbols('a');sol=sp.solve(sp.Eq(4*al,45-al/6),al)[0];print('6',sol,45-sol/6, float((45-sol/6-43)*60))
# 8
k=1
while 1-(F(8,9))**k<=F(1,2): k+=1
print('8',k,sum(8**i for i in range(k)),float(1-F(8,9)**k))
# 9 cola integer LP brute
best=(0,)
for c in range(0,201):
  for q in range(0,182):
    if 0.5*c+0.55*q<=100+1e-9 and 600*c+200*q<=100000 and c+2*q<=320:
      p=40*c+19*q
      if p>best[0]: best=(p,c,q)
print('9',best)
# 10
rot={'0':'0','1':'1','6':'9','8':'8','9':'6'}
amb=0
for t in itertools.product('01689',repeat=5):
  s=''.join(t);r=''.join(rot[c] for c in reversed(s))
  if r!=s: amb+=1
print('10',amb)
# 11 Sperner check on random triangular grids
import random
def sperner_ok(n):
  col={}
  for i in range(n+1):
    for j in range(n+1-i):
      k=n-i-j;allowed=[c for c,x in zip('ABC',(i,j,k)) if x>0]
      col[(i,j)]=random.choice(allowed)
  for i in range(n):
    for j in range(n-i):
      if {col[(i,j)],col[(i+1,j)],col[(i,j+1)]}=={'A','B','C'}: return True
      if i+j<n-1 and {col[(i+1,j)],col[(i,j+1)],col[(i+1,j+1)]}=={'A','B','C'}: return True
  return False
print('11',all(sperner_ok(random.randint(2,8)) for _ in range(2000)))
# 12 woods
E_={('A','C'):12,('A','B'):8,('B','C'):8,('A','D'):6,('A','F'):9,('D','C'):18,('B','F'):5,('B','G'):7,('C','G'):6,('D','F'):5,('F','G'):8,('D','E'):4,('E','G'):10}
w=lambda a,b:E_.get((a,b),E_.get((b,a)))
res=[]
for p in itertools.permutations('ABCDEF'):
  cyc=('G',)+p+('G',)
  if all(w(a,b) for a,b in zip(cyc,cyc[1:])): res.append((sum(w(a,b) for a,b in zip(cyc,cyc[1:])),''.join(cyc)))
res.sort();print('12',res[:6])
# 13
u=sp.symbols('u',positive=True);print('13',sp.solve(u**2-2*u-1,u))
# 14
f=lambda x,y:x*y+2*x+y+1;print('14',f(f(2,f(3,4)),5))
# 17
print('17',[n for n in range(10,100) if abs(math.sqrt(n)-(n//10)-math.sqrt(n%10))<1e-12])
# 18
A=max((2*x+y,x,y) for x in range(301) for y in range(151) if x+2*y<=300 and 3*x+y<=300)
B=max((x+3*y,x,y) for x in range(301) for y in range(151) if x+2*y<=300 and 3*x+y<=300)
print('18',A,B,B[0]-A[0])
# 19
print('19',sorted(''.join(p) for p in itertools.permutations('MATH')).index('MATH')+1)
