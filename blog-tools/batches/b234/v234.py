import itertools, math
from fractions import Fraction as F
# #0
import numpy as np
dt=1e-5; x=0;t=0
while x<100: x+=(x+1)*dt; t+=dt
print('#0',t,math.log(101))
# #1 cryptarithm
L='MISOLADREF'; sols=[]
for p in itertools.permutations(range(10)):
    d=dict(zip(L,p))
    if 0 in (d['M'],d['S'],d['L'],d['D'],d['R'],d['F']): continue
    n=lambda w:int(''.join(str(d[c]) for c in w))
    if n('MI')*n('SI')==n('SOL') and n('LA')*n('DO')==n('RE')*n('FA'): sols.append({w:n(w) for w in ['MI','SI','SOL','LA','DO','RE','FA']})
print('#1',len(sols)); [print(s) for s in sols[:10]]
# #2
r=[(a,b,a*b) for a in range(3,200) for b in range(a,200) if (a-2)*(b-2)==2*a+2*b-4]
print('#2',r)
# #3
import sympy as sp
g,b,c,w=sp.symbols('g b c w')
print('#3',sp.solve([b+g-c, 2*w-b**2-g, g**2-c*b+3, g*(b-g)-w],[g,b,c,w],dict=True))
# #4 simulate: brooklyn at 0,10,20..; bronx at 1,11,...
import random
cnt=sum(1 for _ in range(100000) if (lambda u:(1-u)%10 < (0-u)%10)(random.uniform(0,10))==False)
print('#4 brooklyn freq',cnt/100000)
# #5 hamiltonian cycles
E='AI AL BJ BM CG CL CN CK DH DM DO EI EN FJ FO GM HN IO IP JL KM KP LP'.split()
adj={}
for e in E: adj.setdefault(e[0],set()).add(e[1]); adj.setdefault(e[1],set()).add(e[0])
print('#5 nodes',len(adj),{k:len(v) for k,v in sorted(adj.items())})
cyc=[]
def dfs(path):
    if len(path)==16:
        if 'A' in adj[path[-1]]: cyc.append(path[:])
        return
    for n in adj[path[-1]]:
        if n not in path: path.append(n); dfs(path); path.pop()
dfs(['A'])
print('#5 directed',len(cyc),'undirected',len(cyc)//2); [print(''.join(c)) for c in cyc]
# #6 rooms
res=[]
for p in range(100,1000,9):
    v=4*p
    if v>999: break
    if v%7: continue
    for s in range(104,1000,8):
        dg=str(p)+str(s)+str(v)
        if sorted(dg)==list('123456789') and (min(p,v)//100< s//100 < max(p,v)//100): res.append((p,s,v))
print('#6',res)
# #7
print('#7',7*11*13, all(int(str(n)*2)//1001==n for n in range(100,1000)))
# #9
print('#9',[(h1,h2,4*h4,h4) for h4 in range(2,10) for h2 in range(0,40) for h1 in range(0,70) if h1+2*h2+12*h4+4*h4==69 and h1*2>69])
# #11 spiral
def walk():
    x=y=0; dirs=[(1,0),(0,1),(-1,0),(0,-1)]; k=0; L=1
    while True:
        dx,dy=dirs[k%4]
        for _ in range(L):
            x+=dx;y+=dy; yield (x,y)
        k+=1; L+=2
it=walk(); pos=(0,0)
for i in range(2024): pos=next(it)
print('#11a',pos)
T=366*86400; it=walk()
# fast compute year position: segment lengths 1,3,5..: sum of first k = k^2
k=math.isqrt(T)
# after k segments, time k^2; compute endpoint analytically by simulating segments
x=y=0; dirs=[(1,0),(0,1),(-1,0),(0,-1)]; t=0; s=0
while t+ (2*s+1) <= T:
    L=2*s+1; dx,dy=dirs[s%4]; x+=dx*L;y+=dy*L; t+=L; s+=1
rem=T-t; dx,dy=dirs[s%4]; print('#11b',(x+dx*rem,y+dy*rem),'segments',s,'rem',rem)
# c count visited lattice points within box
vis=set([(0,0)]); it=walk()
x=y=0; s=0
while True:
    L=2*s+1; dx,dy=dirs[s%4]
    # stop when segment entirely outside box and spiral grows beyond
    for _ in range(L):
        x+=dx;y+=dy
        if abs(x)<=2024 and abs(y)<=2024: vis.add((x,y))
    s+=1
    if s>4*2100: break
print('#11c',len(vis))
# #12
r=F(1); n=0
import decimal
val=1e-18
n=0
while val<=4.4e26: n+=1; val*=math.sqrt(3)
print('#12',n,val, 2*math.log(4.4e44)/math.log(3))
# #14
s2,s5=math.sqrt(2),math.sqrt(5)
ico=5*(3+s5)/12; dod=(15+7*s5)/4
print('#14',168*ico-40*dod)
# feasibility sequencing: fill icos when room, else remove dod
vol=0;ci=0;cd=0;ok=True
while ci<168 or cd<40:
    if ci<168 and vol+ico<=60+1e-9: vol+=ico;ci+=1
    elif cd<40 and vol>=dod-1e-9: vol-=dod;cd+=1
    else: ok=False;break
print('#14 seq',ok,ci,cd,vol)
# #15
eqs=[([3,2,0],1100),([2,2,0],800),([1,3,3],1400),([0,4,2],1300),([0,1,4],1000)]
for drop in range(5):
    A=np.array([e[0] for i,e in enumerate(eqs) if i!=drop],float); bb=np.array([e[1] for i,e in enumerate(eqs) if i!=drop],float)
    sol,res,rk,_=np.linalg.lstsq(A,bb,rcond=None)
    print('#15 drop',drop+1,np.round(sol,3),np.abs(A@sol-bb).max().round(6))
# #17 hats knowledge
cols=['B','W']
worlds=[w for w in itertools.product(cols,repeat=3) if w.count('W')<=2 and w.count('B')<=3]
A_no=[w for w in worlds if not (w[1]=='W' and w[2]=='W')]
B_no=[w for w in A_no if len({v[1] for v in A_no if v[2]==w[2]})>1]
print('#17 C hats possible',{w[2] for w in B_no})
# #18 tilted cylinder: plane through rim point and opposite bottom edge -> half volume
R=1;H=1.3;N=400;cnt=0;tot=0
for i in range(N):
    for j in range(N):
        xx=-1+2*(i+.5)/N; yy=-1+2*(j+.5)/N
        if xx*xx+yy*yy<=1:
            z=H*(xx+1)/2  # water height under plane from (x=-1,z=0) to (x=1,z=H)
            cnt+=z; tot+=H
print('#18 ratio',cnt/tot)
# #19
a=(50**2-40**2)/(2*40); x=a*math.asinh(50/a); print('#19',2*x,45*math.log(3), a*math.cosh(x/a)-a)
# cross-check #11 segment method vs step walk for several T
def seg(T):
    x=y=0; dirs=[(1,0),(0,1),(-1,0),(0,-1)]; t=0; s=0
    while t+(2*s+1)<=T:
        L=2*s+1; dx,dy=dirs[s%4]; x+=dx*L;y+=dy*L; t+=L; s+=1
    dx,dy=dirs[s%4]; r=T-t; return (x+dx*r,y+dy*r)
it=walk(); p=(0,0)
for T in range(1,300000):
    p=next(it)
    assert seg(T)==p
print('#11 cross-check ok', seg(2024))
# #6 fixed
print('#6',[(p,s,4*p) for p in range(108,250,9) for s in range(104,1000,8) if (4*p)%7==0 and sorted(str(p)+str(s)+str(4*p))==list('123456789') and min(p,4*p)//100<s//100<max(p,4*p)//100])
