import itertools, math
from fractions import Fraction as F
# 0 shapes: rect=2sq+oval, 4oval=2rect
for sq in range(1,10):
  for ov in range(1,30):
    r=2*sq+ov
    if 4*ov==2*r: print('shapes sq',sq,'oval',ov,'rect',r,'4sq',4*sq); break
  else: continue
  break
# 1 snail
x=y=0; dirs=[(0,1),(1,0),(0,-1),(-1,0)]
for i,L in enumerate(range(2019,0,-1)):
    dx,dy=dirs[i%4]; x+=dx*L; y+=dy*L
print('snail',x,y,math.hypot(x,y), 'last dir', dirs[(2019-1)%4])
# 3 satellite
a=F(9);c=F(3); print('sat height', (a*a-c*c)/a-1)
# 6 spiral
A=[(F(0),F(1)),(F(1),F(1)),(F(1),F(0)),(F(0),F(0))]
for k in range(4,200):
    p,q=A[k-4],A[k-3]; A.append(((p[0]+q[0])/2,(p[1]+q[1])/2))
print('spiral',float(A[-1][0]),float(A[-1][1]))
for d in range(1,100):
    for n in range(0,d+1):
        if abs(n/d-float(A[-1][0]))<1e-12: print(' x=',n,d)
        if abs(n/d-float(A[-1][1]))<1e-12: print(' y=',n,d)
print('56406',[(n,n+1) for n in range(1,1000) if n*(n+1)==56406])
# 8 reflection: vertical flip
seg={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg'}
fl={'a':'d','d':'a','b':'c','c':'b','e':'f','f':'e','g':'g'}
inv={frozenset(v):k for k,v in seg.items()}
f=lambda d: inv.get(frozenset(fl[s] for s in seg[d]))
cnt=[f'{h:02d}:{m:02d}' for h in range(24) for m in range(60) if all(f(ch)==ch for ch in f'{h:02d}{m:02d}')]
print('refl',len(cnt),'13:08' in cnt, {d:f(d) for d in '0123456789'})
# 9 kangaroo
S={(0,0)}
for _ in range(10): S={(x+dx,y+dy) for x,y in S for dx,dy in dirs}
print('kang',len(S))
# 10 grid
sol=[]
for p in itertools.permutations(range(1,10)):
    g=[p[0:3],p[3:6],p[6:9]]
    if g[0][0]+g[0][1]==16 and g[0][1]+g[0][2]==10 and g[0][0]+g[1][0]==12 and g[0][2]+g[1][2]==9 and g[1][0]+g[2][0]==8 and g[1][2]+g[2][2]==10 and g[2][0]+g[2][1]==7 and g[2][1]+g[2][2]==6: sol.append(g)
print('grid',sol)
print('groups',{x-(30-(37-x)) for x in range(7,38)})
print('choir',[a+30+a for a in range(1,200) if F(12,10)*a+F(105,100)*(a+30)==F(11,10)*(2*a+30)],F(11,10)*90)
# 14 triangle: top t, left l, right r: tl=-6+2s, tr=7+7s, lr=2-4s
import sympy as sp
t,l,r=sp.symbols('t l r'); s=sp.sqrt(2)
print('tri',sp.solve([t*l-(-6+2*s),t*r-(7+7*s),l*r-(2-4*s)],[t,l,r]))
print('apollo',[t for t in range(13,500) if F(11,10)*(t-12)==F(95,100)*t])
def seq(c,n):
    a=128
    for _ in range(n-1): a=(a%10)**2+c
    return a
print('elp',seq(5,2011),[c for c in range(1,200) if seq(c,2011)==16])
# 19 orchard: Mon: Pe_p=Pa_p+2, Pe_a=Pa_a-2; Tue: Pe_p2=Pe_p-4; Pa_p2=Pe_p2+3; Pa_a2=Pe_a2-3; Pa_a+Pa_a2=12; Pa_a2==Pa_p2; total apples == total pears
res=[]
for Pa_p in range(0,50):
  for Pa_a in range(0,13):
    Pe_p=Pa_p+2; Pe_a=Pa_a-2; Pe_p2=Pe_p-4; Pa_p2=Pe_p2+3; Pa_a2=12-Pa_a; Pe_a2=Pa_a2+3
    if min(Pe_a,Pe_p2,Pa_p2)<0: continue
    if Pa_a2==Pa_p2 and Pa_a+Pa_a2+Pe_a+Pe_a2==Pa_p+Pa_p2+Pe_p+Pe_p2: res.append(('PetrosApplesMon',Pe_a,'PavlosPearsTue',Pa_p2))
print('orchard',res)
