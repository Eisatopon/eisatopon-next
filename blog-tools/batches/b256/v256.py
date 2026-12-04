import datetime, math, itertools
from fractions import Fraction as F
print(0,datetime.date(1974,10,8).strftime('%A'),datetime.date(1961,10,8).strftime('%A'))
print(1,F(45)*F(1,100)/F(2,100))
print(2,F(3)/(F(4,5)))
# 4 20-gon: vertices A(0)..T(19) ccw, AB bottom edge
n=20;V=[]
for k in range(n):
    ang=-math.pi/2-math.pi/n+2*math.pi*k/n  # A at bottom-left? check
    V.append((math.cos(ang),math.sin(ang)))
# ensure A left of B
if V[0][0]>V[1][0]: V=[(-x,y) for x,y in V]
L='ABCDEFGHIJKLMNOPQRST';P={L[i]:V[i] for i in range(n)}
print(4,'A',P['A'],'B',P['B'],'K',P['K'],'L',P['L'])
def area(poly): return abs(sum(poly[i][0]*poly[(i+1)%len(poly)][1]-poly[(i+1)%len(poly)][0]*poly[i][1] for i in range(len(poly))))/2
def clip(Pl,a,b):
    out=[];side=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    for i in range(len(Pl)):
        p,q=Pl[i],Pl[(i+1)%len(Pl)];sp,sq=side(p),side(q)
        if sp>=-1e-12: out.append(p)
        if sp*sq<-1e-24: t=sp/(sp-sq);out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
    return out
tot=area(V)
def band(c1,c2):  # region of polygon between chords c1 and c2 (each pair of labels)
    a1,b1=P[c1[0]],P[c1[1]];a2,b2=P[c2[0]],P[c2[1]]
    R=V[:]
    # keep side of chord1 containing midpoint of chord2, and vice versa
    def keep(R,a,b,ref):
        s=(b[0]-a[0])*(ref[1]-a[1])-(b[1]-a[1])*(ref[0]-a[0])
        return clip(R,a,b) if s>0 else clip(R,b,a)
    m1=((a1[0]+b1[0])/2,(a1[1]+b1[1])/2);m2=((a2[0]+b2[0])/2,(a2[1]+b2[1])/2)
    R=keep(R,a1,b1,m2);R=keep(R,a2,b2,m1);return area(R)
red=band('RE','SD');white=band('AL','BK');green=band('LQ','MR')+band('KF','JE')
for nm,v in (('red',red),('white',white),('green',green),('red alt RE-TC',band('RE','TC'))): print(4,nm,v/tot)
# 5 clock
th=math.degrees(math.atan2(10+F(1,3),71));print(5,'diag angle',th)
sols=[]
for k in range(11):
    t=(180+360*k)/5.5  # minutes after 12 when opposite
    hour=(t*0.5)%360    # degrees clockwise from 12
    for target in (90-th,90+th,270-th,270+th):
        pass
    sols.append((t,hour))
# hour hand direction angle from horizontal: clockwise from 12 -> math angle = 90-hour
for t,h in sols:
    m=(90-h)%180
    print(5,f'{int(t//60)}:{t%60:.2f}',round(m,3))
# solve exactly: need (90-h) ≡ ±th mod 180
for sgn in (1,-1):
    for k in range(11):
        pass
# continuous: opposite times t_k = (180+360k)/5.5 min; hour angle h=t/2.
# 6
print(6,'eggs',F(3,2)*(3/F(3,2))*(3/F(3,2)),'horses days',F(16)/(10*F(6,45)),'trees days',F(4400)/(36*F(1000,270)),'modia',F(4*7,5))
# 8 balanced
def bal(x):
    d=list(map(int,str(x)));S=sum(d)
    if S%2: return False
    return any(sum(c)==S//2 for r in range(1,len(d)) for c in itertools.combinations(d,r))
print(8,next(x for x in range(1,10**6) if bal(x) and bal(x+1)))
# 12 GF2
def solvable(N):
    cells=[(r,c) for r in range(N) for c in range(N)]
    moves=[[(r+i,c+j) for i in (0,1) for j in (0,1)] for r in range(N-1) for c in range(N-1)]
    target=[1 if (r+c)%2==0 else 0 for r,c in cells]  # squares that need flipping (white ones) - parity irrelevant by symmetry
    rows=[]
    for k,(r,c) in enumerate(cells):
        row=sum(1<<m for m,mv in enumerate(moves) if (r,c) in mv)
        rows.append([row,target[k]])
    # gaussian elimination
    piv=0;M=len(moves)
    for bit in range(M):
        idx=next((i for i in range(piv,len(rows)) if rows[i][0]>>bit&1),None)
        if idx is None: continue
        rows[piv],rows[idx]=rows[idx],rows[piv]
        for i in range(len(rows)):
            if i!=piv and rows[i][0]>>bit&1: rows[i][0]^=rows[piv][0];rows[i][1]^=rows[piv][1]
        piv+=1
    return all(not(r[0]==0 and r[1]) for r in rows)
print(12,solvable(4),solvable(5))
# minimal moves 4x4 brute force
cells=[(r,c) for r in range(4) for c in range(4)];moves=[[(r+i,c+j) for i in (0,1) for j in (0,1)] for r in range(3) for c in range(3)]
best=None
for mask in range(512):
    s={(r,c):(r+c)%2 for r,c in cells}
    for m in range(9):
        if mask>>m&1:
            for x in moves[m]: s[x]^=1
    if all(v==1 for v in s.values()) or all(v==0 for v in s.values()):
        k=bin(mask).count('1');best=k if best is None else min(best,k)
print(12,'min moves 4x4',best)
# 13 milk BFS
from collections import deque
cap=(12,8,5);st=(12,0,0);seen={st:None};q=deque([st])
while q:
    s=q.popleft()
    for i in range(3):
        for j in range(3):
            if i!=j:
                amt=min(s[i],cap[j]-s[j]);t=list(s);t[i]-=amt;t[j]+=amt;t=tuple(t)
                if t not in seen: seen[t]=s;q.append(t)
print(13,(6,6,0) in seen,sorted({x for s in seen for x in s}))
p=[];s=(6,6,0)
while s: p.append(s);s=seen[s]
print(13,p[::-1])
print(14,(7+11999999994)%12)
# 15 four 8s
from itertools import product
def vals(k):
    if k==1: return {F(8),F(88)/1} if False else {F(8)}
    out=set()
    for i in range(1,k):
        for a in vals(i):
            for b in vals(k-i):
                out|={a+b,a-b,a*b}
                if b: out.add(a/b)
    return out
import functools
vals=functools.lru_cache(None)(vals)
V4=vals(4)
print(15,{t:(F(t) in V4) for t in (10,15,56,65,80,120,192,520)})
# 16 numeric
c=0.3;dt=1e-5;w1=1;w2=0;t=0
while t<5: w2+=dt*(c*w1-c*w2);w1+=dt*(-c*w1);t+=dt
print(16,w2,c*5*math.exp(-c*5))
# 17
tro=365+(5+48/60+46/3600)/24;print(17,tro,365.2425-tro,1/(365.2425-tro),1/0.0003)
# 18
N=3/(1-2**(-1/3));print(18,N,(1-3/N)**3)
# 19
print(19,[(10*a+b) for a in range(2,10) for b in range(10) if b+1<=9 and a+1<=9 and 10*(b+1)+(a+1)==10*a+b+56 and 10*(b+1)+a+1<90])
