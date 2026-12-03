import math, heapq, itertools
# box x in [0,30] (length), y in [0,12] (width), z in [0,12] height. A on wall x=0 at y=6,z=11; B on wall x=30 at y=6,z=1
L,W,H=30.0,12.0,12.0;st=0.5
pts=set()
def frange(a,b):
    n=int(round((b-a)/st));return [a+i*st for i in range(n+1)]
for x in frange(0,L):
    for y in frange(0,W):
        pts.add((x,y,0.0));pts.add((x,y,H))
    for z in frange(0,H):
        pts.add((x,0.0,z));pts.add((x,W,z))
for y in frange(0,W):
    for z in frange(0,H):
        pts.add((0.0,y,z));pts.add((L,y,z))
pts=list(pts);idx={p:i for i,p in enumerate(pts)}
def faces(p):
    x,y,z=p;f=[]
    if x==0:f.append('x0')
    if x==L:f.append('xL')
    if y==0:f.append('y0')
    if y==W:f.append('yW')
    if z==0:f.append('z0')
    if z==H:f.append('zH')
    return f
from collections import defaultdict
byface=defaultdict(list)
for p in pts:
    for f in faces(p): byface[f].append(p)
R=4  # neighbor radius in steps
adj=defaultdict(list)
for f,ps in byface.items():
    grid={}
    for p in ps: grid[p]=1
    for p in ps:
        for dx in range(-R,R+1):
            for dy in range(-R,R+1):
                if f[0]=='x': q=(p[0],p[1]+dx*st,p[2]+dy*st)
                elif f[0]=='y': q=(p[0]+dx*st,p[1],p[2]+dy*st)
                else: q=(p[0]+dx*st,p[1]+dy*st,p[2])
                if q in grid and q!=p and math.gcd(abs(dx),abs(dy))==1:
                    adj[p].append((q,math.dist(p,q)))
A=(0.0,6.0,11.0);B=(L,6.0,1.0)
dist={A:0};pq=[(0,A)]
while pq:
    d,p=heapq.heappop(pq)
    if p==B: break
    if d>dist[p]: continue
    for q,w in adj[p]:
        nd=d+w
        if nd<dist.get(q,1e9): dist[q]=nd;heapq.heappush(pq,(nd,q))
print('approx shortest surface path',dist[B])
print('naive over ceiling',1+30+11,'claimed',math.hypot(32,24))
