import itertools,math,sys,io,contextlib,random
import numpy as np
sys.path.insert(0,'/tmp/claude-0')
with contextlib.redirect_stdout(io.StringIO()): from v127 import solve
# 0 hourglasses BFS over events: state (t, sand in A(7) top, B(11) top) ; find whether 15 is measurable from start
# simple check of described procedure
t=0; a=7; b=11  # top sand remaining
# start both at 0; at 7 A empties -> flip A (A top=7). at 11 B empties; A has run 4, top=3 -> flip A: top=4 ; A empties at 15
print('hour',11+ (7-(11-7)) )
# 1
c1=sum('35' in str(n) for n in range(1000,10000)); c2=sum(str(n).count('35')==1 for n in range(1000,10000)); print('35',c1,c2)
# 6
f=math.factorial(50); s='30414093201713378043612608166064768844377641568960512078291027000'
tz=len(str(f))-len(str(f).rstrip('0')); print('50!',tz,len(str(f)),len(s), str(f)[:20], s==str(f), int(s)%7, int(s)%11, int(s)%9)
# 12
r=[(a,a*27) for a in range(100,1000) if len(str(a*27))==5 and sorted(str(a)+'27'+str(a*27))==list('0123456789')]; print('x27',r)
# 17
s=solve([(['SHOW','ME','THE'],'MONEY')],20); print('MONEY',len(s),s[:2])
# 18
r=[]
for P in itertools.permutations(range(10),5):
    m=dict(zip('CLOGI',P))
    if m['L']==0: continue
    if m['C']**m['L']==int(''.join(str(m[x]) for x in 'LOGIC')): r.append(m)
print('CL',r)
# 19
print('liars',[k for k in range(6) if sum(1 for a in range(5) if a==k)==k])
# 5 strategy test: P1 sets a2 with 1+a2<0 ; P2 sets some coefficient; P1 sets last to make a1+a3=0
def roots_real3(a1,a2,a3):
    r=np.roots([1,a1,a2,a3]); return sum(abs(z.imag)<1e-9 for z in r)==3 and len(set(np.round(r.real,9)))==3
ok=True
for _ in range(20000):
    a2=-1-random.uniform(0.01,100)
    v=random.uniform(-1000,1000)
    if random.random()<.5: a1=v; a3=-a1
    else: a3=v; a1=-a3
    if not roots_real3(a1,a2,a3): ok=False; print('fail',a1,a2,a3); break
print('bolzano',ok)
# 10 reflection numeric
A=(2,3);B=(9,5)
f=lambda x:math.dist(A,(x,0))+math.dist((x,0),B); xs=np.linspace(0,10,100001); xm=xs[np.argmin([f(x) for x in xs])]
print('refl',xm, A[0]+(B[0]-A[0])*A[1]/(A[1]+B[1]))
print('million days',1e6/86400)
