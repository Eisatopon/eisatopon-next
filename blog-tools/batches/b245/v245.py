import itertools, math, random
from fractions import Fraction as F
import numpy as np
# #1
print('#1 h for 12 m:',12/(2*math.pi))
# #4 train
names=['Smith','Robinson','Jones']
for roles in itertools.permutations(names):  # fireman, brakeman, engineer
    fire,brake,eng=roles
    # passengers: Robinson lives Detroit; Jones earns 20000; brakeman neighbour (lives halfway -> nearest passenger) earns 3x brakeman: 20000 not divisible by 3 -> neighbour not Jones; Robinson in Detroit not halfway... neighbour is Smith-passenger
    # passenger with brakeman's name lives in Chicago -> not Robinson (Detroit); Jones? Smith passenger is the neighbour (halfway) -> not Chicago -> brakeman name = Jones
    if brake!='Jones': continue
    if fire=='Smith': continue   # Smith beats the fireman
    print('#4 fireman',fire,'brakeman',brake,'engineer',eng)
# #5 Winkler airplane
def sim():
    free=set(range(100)); s=random.choice(list(free)); free.remove(s)
    for p in range(1,99):
        if p in free: free.remove(p)
        else: free.remove(random.choice(list(free)))
    return 99 in free
print('#5',sum(sim() for _ in range(40000))/40000)
# exact small n
def exact(n):
    from functools import lru_cache
    # probability last gets own seat, by recursion on random choices
    @lru_cache(None)
    def go(p,free):
        if p==n-1: return F(1) if (n-1) in free else F(0)
        if p in free: return go(p+1,free-{p})
        return sum(go(p+1,free-{s}) for s in free)/len(free)
    full=frozenset(range(n))
    return sum(go(1,full-{s}) for s in full)/n
print('#5 exact',[exact(n) for n in range(2,8)])
# #6 integer quadrilaterals (4 points, all 6 distances integer, no three collinear), minimal weight
best=None
for d in range(1,9):
    for a1 in range(1,10):
        for b1 in range(1,10):
            # C: |AC|=a1,|BC|=b1 ; A=(0,0),B=(d,0)
            x=(a1*a1-b1*b1+d*d)/(2*d); y2=a1*a1-x*x
            if y2<=1e-9: continue
            C=(x,math.sqrt(y2))
            for a2 in range(1,10):
                for b2 in range(1,10):
                    x2=(a2*a2-b2*b2+d*d)/(2*d); y22=a2*a2-x2*x2
                    if y22<=1e-9: continue
                    for sgn in (1,-1):
                        D=(x2,sgn*math.sqrt(y22))
                        cd=math.dist(C,D)
                        if abs(cd-round(cd))<1e-9 and round(cd)>0:
                            pts=[(0,0),(d,0),C,D]
                            col=any(abs((q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]))<1e-9 for p,q,r in itertools.combinations(pts,3))
                            if col: continue
                            w=d+a1+b1+a2+b2+round(cd)
                            if best is None or w<best[0]: best=(w,d,a1,b1,a2,b2,round(cd),C,D)
print('#6 min weight',best)
# #7 panes: per pane transmission t, reflection r (both sides), combine
def combine(T1,R1,T2,R2):  # R1 for light coming back from the right equals R1 by symmetry for identical stack? use general symmetric assumption carefully
    T=T1*T2/(1-R1b*R2)
t=F(7,10); r=F(2,10)
# exact with scattering: for symmetric elements combine (T1,R1),(T2,R2): T=T1T2/(1-R1R2), R=R1+T1^2 R2/(1-R1R2) (symmetric elements so left/right reflectance equal only for symmetric stacks)
T2=t*t/(1-r*r); R2=r+t*t*r/(1-r*r)
T3=T2*t/(1-R2*r); print('#7 T2',T2,'T3',T3,float(T3))
# check by simulation of bounces with numeric iteration
import numpy as np
N=3; A=np.zeros((2*N+2,)); 
# iterate fluxes in gaps: right-moving R_i and left-moving L_i in gap i (0..N), gap0 left of pane1, source=1
Rm=np.zeros(N+1); Lm=np.zeros(N+1); Rm[0]=1
for _ in range(2000):
    nR=np.zeros(N+1); nL=np.zeros(N+1); nR[0]=1
    for i in range(N):  # pane i between gap i and i+1
        nR[i+1]+=0.7*Rm[i]+0.2*Lm[i+1]
        nL[i]+=0.7*Lm[i+1]+0.2*Rm[i]
    Rm,Lm=nR,nL
print('#7 iter',Rm[N])
# #8
H=lambda n: sum(F(1,k) for k in range(1,n+1))
print('#8',[ (n,float(H(n)/2)) for n in range(1,6)], min(n for n in range(1,100) if H(n)/2>1))
# #10
print('#10',5-F(8,3),3-F(8,3))
# #14 bishops 5x12 ILP: every square attacked by a bishop on another square
from scipy.optimize import milp,LinearConstraint,Bounds
R,C=5,12; cells=[(i,j) for i in range(R) for j in range(C)]; idx={c:k for k,c in enumerate(cells)}
A=[]
for (i,j) in cells:
    row=np.zeros(len(cells))
    for (a,b) in cells:
        if (a,b)!=(i,j) and abs(a-i)==abs(b-j): row[idx[(a,b)]]=1
    A.append(row)
res=milp(np.ones(len(cells)),constraints=LinearConstraint(np.array(A),1,np.inf),integrality=np.ones(len(cells)),bounds=Bounds(0,1))
print('#14',round(res.fun),res.status)
x=np.round(res.x).astype(int)
for i in range(R): print('   ',''.join('B' if x[idx[(i,j)]] else '.' for j in range(C)))
# #15
print('#15', 15+10, 60//5*2, 'first10 fives use', 10*3, 'cheap? ')
# #16 L-tromino tileability DP
from functools import lru_cache
def tileable(m,n):
    if (m*n)%3: return False
    shapes=[[(0,0),(1,0),(0,1)],[(0,0),(0,1),(1,1)],[(0,0),(1,0),(1,1)],[(0,0),(1,0),(1,-1)]]
    @lru_cache(None)
    def go(filled):
        # filled: bitmask of m*n cells
        if filled==(1<<(m*n))-1: return True
        k=0
        while filled>>k&1: k+=1
        i,j=divmod(k,n)
        for sh in shapes:
            ok=True;mask=0
            for di,dj in sh:
                a,b=i+di,j+dj
                if not(0<=a<m and 0<=b<n) or filled>>(a*n+b)&1: ok=False;break
                mask|=1<<(a*n+b)
            if ok and go(filled|mask): return True
        return False
    return go(0)
def rule(m,n):
    if m<2 or n<2 or (m*n)%3: return False
    if (m==3 and n%2) or (n==3 and m%2): return False
    return True
bad=[(m,n) for m in range(1,8) for n in range(1,10) if m*n<=54 and tileable(m,n)!=rule(m,n)]
print('#16 mismatches',bad)
# #19
print('#19',F(6)/(1-F(3,4)))
