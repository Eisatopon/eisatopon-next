# Shortest path on box surface via unfolding enumeration (rigorous geodesics through face sequences)
import itertools, math
Lx,Ly,Lz=30.0,12.0,12.0
A=(0.0,6.0,1.0);B=(30.0,6.0,11.0)
# Use generic approach: sample paths through sequences by discretizing edge crossing points and optimizing (polyline on surface).
import random
faces={}
def on(face,p):
    x,y,z=p
    return {'x0':abs(x)<1e-9,'x1':abs(x-Lx)<1e-9,'y0':abs(y)<1e-9,'y1':abs(y-Ly)<1e-9,'z0':abs(z)<1e-9,'z1':abs(z-Lz)<1e-9}[face]
# grid graph on surface with spacing h, edges to points on same face within radius
h=0.5
pts=set()
def add(p): pts.add(tuple(round(c,6) for c in p))
import numpy as np
xs=np.arange(0,Lx+1e-9,h);ys=np.arange(0,Ly+1e-9,h);zs=np.arange(0,Lz+1e-9,h)
for x in xs:
    for y in ys: add((x,y,0));add((x,y,Lz))
    for z in zs: add((x,0,z));add((x,Ly,z))
for y in ys:
    for z in zs: add((0,y,z));add((Lx,y,z))
add(A);add(B)
P=list(pts);idx={p:i for i,p in enumerate(P)}
def facesof(p):
    x,y,z=p;f=[]
    if x==0:f.append('x0')
    if x==Lx:f.append('x1')
    if y==0:f.append('y0')
    if y==Ly:f.append('y1')
    if z==0:f.append('z0')
    if z==Lz:f.append('z1')
    return f
from collections import defaultdict
byface=defaultdict(list)
for p in P:
    for f in facesof(p): byface[f].append(p)
import heapq
# Dijkstra with edges between points on same face within distance 3*h*sqrt(5) (straight segments on a face are true surface paths)
R=6*h
grid=defaultdict(list)
for f,L in byface.items():
    for p in L: grid[(f,round(p[0]/R),round(p[1]/R),round(p[2]/R))].append(p)
dist={A:0};pq=[(0,A)];done=set()
while pq:
    d,p=heapq.heappop(pq)
    if p in done: continue
    done.add(p)
    if p==B: print('cable approx',d);break
    for f in facesof(p):
        cx,cy,cz=round(p[0]/R),round(p[1]/R),round(p[2]/R)
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                for dz in(-1,0,1):
                    for q in grid.get((f,cx+dx,cy+dy,cz+dz),[]):
                        nd=d+math.dist(p,q)
                        if nd<dist.get(q,1e18): dist[q]=nd;heapq.heappush(pq,(nd,q))
