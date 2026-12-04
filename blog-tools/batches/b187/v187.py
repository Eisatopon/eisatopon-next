import itertools, math
from fractions import Fraction as F
print('agl',[(a,b) for b in range(1,2100) for a in range(b+1,2100) if a*a-b*b-(a-b)**2==4038])
print('pot',F(1)/F(2,100))
d='34579'; nums=[int(''.join(p)) for p in itertools.permutations(d,3)]; print('3dig',len(nums),sum(nums))
best=None
N=['18','19','20','20']; Sy=['+','-','*','(',')']
for ns in set(itertools.permutations(N)):
    for ss in itertools.permutations(Sy):
        e=ss[0]+ns[0]+ss[1]+ns[1]+ss[2]+ns[2]+ss[3]+ns[3]+ss[4]
        try:
            v=eval(e)
            if best is None or v>best[0]: best=(v,e)
        except Exception: pass
print('cards',best)
print('banana',[275-(50*a+60*p) for a in range(5) for p in range(5) if a+p==4 and 0<275-(50*a+60*p)<60])
print('boat',[(N,r,(N+2*r)/2) for N in range(100) for r in range(20) if N+3*r==36 and N+10*r==50])
# storm
def inside(t): 
    cx=t*0.5; cy=110-t*0.5; x=2/3*t
    return (x-cx)**2+cy**2<=51**2
ts=[t/100 for t in range(0,100000) if inside(t/100)]
print('storm',(ts[0]+ts[-1])/2)
print('euler',[(k,3*k,F(5,2)*k) for k in range(6,100) if (k-6)*4==(3*k-6) and (F(5,2)*k).denominator==1], 54+45-18)
print('square',21+34-13)
sols=[]
for n in range(1,30):
    for a in range(1,200):
        r1=[a-i for i in range(n)]
        r2=[r1[-1]-1-i for i in range(n)]
        if r2[-1]==1 and r1[0]+r2[0]==21: sols.append((n,a,sum(r1)+sum(r2)))
print('ducats',sols)
print('chem',F(4,5)/F(2,3), F(6,11))
print('diam',[(F(a,1)) for a in [F(k,10) for k in range(1,200)] if a*a+1==F(68,100)*(a+1)**2])
c=set(); p=0
for _ in range(5000):
    c.add(p+1); p=(p+4)%2014
print('circle',2014-len(c))
print('apples sample',sorted([5,8]),sorted([1,2,10]),sorted([3,4,6]), sum([5,8]),sum([1,2,10]),sum([3,4,6]))
print('ants out',2.5*math.pi,'in/out',math.hypot(2.5*math.pi,10))
