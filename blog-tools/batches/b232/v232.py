import itertools, math, heapq
from fractions import Fraction as F
# #0 cereal: volume bound and tiling 18x36 floor with 2x12, 2 layers of height 10
print('#0 bound',18*36*20//(10*2*12),'tiling',(18//2)*(36//12)*(20//10))
# #2
def star(a,b): return a*b+a+b
for n in range(2,9):
    q=n
    for k in range(n-1,0,-1): q=star(k,q)
    assert q==math.factorial(n+1)-1
print('#2 ok: Q(n)=(n+1)!-1 for n=2..8 -> 2026!-1')
# #3 Fano check
L=[(0,1,2),(0,3,4),(0,5,6),(1,3,5),(1,4,6),(2,3,6),(2,4,5)]
assert all(sum(p in l for l in L)==3 for p in range(7))
assert all(sum(p in l and q in l for l in L)==1 for p,q in itertools.combinations(range(7),2))
print('#3 Fano ok')
# #4
print('#4',10*1.03**4)
# #7 count passings between 1:00 and 13:00, step through seconds analytically
cnt=0
for k in range(-2,800):
    # second hand angle 360*t/60 deg (t sec), hour 360*t/43200; meet when t*(1/60-1/43200)=k (turns) relative
    t=F(k)/(F(1,60)-F(1,43200))
    # times measured from 12:00
    if 3600<t<=46800: cnt+=1
print('#7',cnt)
# #8
print('#8',8/3.7*0+3.7/8,2.5/4,5/8,3/6,5/10)
# #9
c=['2801','2107','1203','3002']
sol=[n for n in range(1000,10000) if all(sum(a==b for a,b in zip(str(n),x))==x.count('1') for x in c)]
print('#9',len(sol),sol[:10])
# #10 parity
mv=set()
for a,b in [(5,7),(4,2)]:
    for s1 in(1,-1):
        for s2 in (1,-1):
            mv|={(s1*a,s2*b),(s2*b,s1*a)}
assert all((x+y)%2==0 for x,y in mv); print('#10 parity invariant, 121 odd')
# #12 solve linear: O,N,E,T,H,R,I
import numpy as np
print('#12 deduced O=',1-F(9,2))
# check via param: pick free vars and verify consistency
def chk(O,N,E,T,H,R,I): return (O+N+E,T+H+R+E+E,N+I+N+E,T+E+N,T+H+I+R+T+E+E+N)
N_,E_=F(2),F(5,2); I_=E_; T_=10-E_-N_; H_=F(0); R_=3-T_-H_-2*E_
print('#12 example',chk(1-N_-E_,N_,E_,T_,H_,R_,I_))
# #15
print('#15',[(a,b) for a in range(3000) for b in range(3000) if 4*(2+2023*a)==3*(3+2024*b)][:1])
# #16
print('#16',[(k,h,100-k-h) for k in range(21) for h in range(34) if (100-k-h)%3==0 and 100-k-h>=0 and 5*k+3*h+(100-k-h)//3==100])
# #17 voxel surface excluding base
tot=0
n=100
top=n*n; side=4*sum(range(1,n+1))
# voxel verify smaller n
def surf(n):
    S=set()
    for z in range(n):
        s=n-z; o=z//1
        for x in range(s):
            for y in range(s): S.add((x+ (z+1)//2 if False else x*2+z, y*2+z, z))
    return S
# exact check with centered layers using doubled coords (layer z side n-z offset z)
def surface(n):
    V=set((2*x+z,2*y+z,z) for z in range(n) for x in range(n-z) for y in range(n-z))
    area=0
    for z in range(n):
        s=n-z
        # top exposed: cells of layer z not covered by layer z+1
        area+= s*s-(s-1)**2 if s>1 else 1
        area+= 4*s
    return area
print('#17',top+side,surface(100))
# #19 Langford
sols=[]
for p in itertools.permutations([1,1,2,2,3,3,4,4]):
    if p in sols: continue
    if all((lambda i:[j for j,v in enumerate(p) if v==k][1]-[j for j,v in enumerate(p) if v==k][0]==k+1)(0) for k in range(1,5)): sols.append(p)
print('#19',sorted(set(sols)))
# #12 null space O-component
M=np.array([[1,1,1,0,0,0,0],[0,0,2,1,1,1,0],[0,2,1,0,0,0,1],[0,1,1,1,0,0,0],[0,1,2,2,1,1,1]],float)
_,s,vt=np.linalg.svd(M); ns=vt[np.sum(s>1e-9):]
print('#12 O component of nullspace',np.abs(ns[:,0]).max(), 'O=',np.linalg.lstsq(M,[1,3,9,10,13],rcond=None)[0][0])
# #13 octahedron geodesic via Dijkstra over edge sample points, a=1
r=1/math.sqrt(2)
V={'A':(0,0,r),'F':(0,0,-r),'B':(r,0,0),'C':(0,r,0),'D':(-r,0,0),'E':(0,-r,0)}
eq='BCDE'
faces=[('A',eq[i],eq[(i+1)%4]) for i in range(4)]+[('F',eq[i],eq[(i+1)%4]) for i in range(4)]
P=lambda *a:tuple(sum(c)/len(a) for c in zip(*a))
K=200
pts={}
def edgepts(u,v):
    key=tuple(sorted((u,v)))
    if key not in pts:
        a,b=V[key[0]],V[key[1]]
        pts[key]=[tuple(a[i]+(b[i]-a[i])*t/K for i in range(3)) for t in range(K+1)]
    return pts[key]
src=P(*[V[x] for x in ('A','B','C')]); dst=P(*[V[x] for x in ('C','D','F')])
adj={}
def add(p,q):
    d=math.dist(p,q); adj.setdefault(p,[]).append((q,d)); adj.setdefault(q,[]).append((p,d))
for f in faces:
    ps=[]
    for i in range(3): ps+=edgepts(f[i],f[(i+1)%3])
    ps=list(set(ps))
    if set(f)=={'A','B','C'}: ps.append(src)
    if set(f)=={'C','D','F'}: ps.append(dst)
    for i in range(len(ps)):
        for j in range(i+1,len(ps)): add(ps[i],ps[j])
dist={src:0};h=[(0,src)]
while h:
    d,p=heapq.heappop(h)
    if p==dst: break
    if d>dist[p]: continue
    for q,w in adj[p]:
        if d+w<dist.get(q,1e9): dist[q]=d+w; heapq.heappush(h,(d+w,q))
print('#13 geodesic',dist[dst])
