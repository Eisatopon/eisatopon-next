import itertools, math, heapq
from fractions import Fraction as F
# 0 Bessie: min lemons to reach each n (0-1 BFS), states bounded
LIM=85*2**14
dist={0:0}; dq=[(0,0)]
import collections
dq=collections.deque([0]); dist=[10**9]*(LIM+1); dist[0]=0
while dq:
    x=dq.popleft(); d=dist[x]
    y=x+85
    if y<=LIM and dist[y]>d: dist[y]=d; dq.appendleft(y)
    y=x//2
    if dist[y]>d+1: dist[y]=d+1; dq.append(y)
for R in (1000,5000,20000,100000):
    print('bessie max over n<',R, max(dist[:R]))
print('add',[x for x in range(-500,500) if 1709+4*x==2012+x])
print('flowers',[n for n in range(1,2000) if n%45==0 and all(30<=v<=60 for v in (n//5,2*n//9,4*n//15,n-n//5-2*n//9-4*n//15))])
print('scale',[(f,e) for f in range(1,60) for e in range(1,60) for d in range(-10,11) if f+d==30 and e+d==28 and f+e+d==56])
print('car',1-0.05**(1/3))
# fold area with shapely
from shapely.geometry import Polygon
from shapely import affinity
import numpy as np
s=1;A=(0,0);B=(1,0);C=(0.5,math.sqrt(3)/2)
def reflect(poly,p,q):
    # reflect across line pq
    (x1,y1),(x2,y2)=p,q; dx,dy=x2-x1,y2-y1; L=dx*dx+dy*dy
    pts=[]
    for x,y in poly.exterior.coords:
        t=((x-x1)*dx+(y-y1)*dy)/L; fx,fy=x1+t*dx,y1+t*dy; pts.append((2*fx-x,2*fy-y))
    return Polygon(pts)
T=Polygon([A,B,C]);tot=T.area
def fold(shape,P,Q):
    # fold point P onto Q: crease is perpendicular bisector of PQ; side containing P flips
    mx,my=(P[0]+Q[0])/2,(P[1]+Q[1])/2; dx,dy=Q[0]-P[0],Q[1]-P[1]
    p1=(mx-dy*10,my+dx*10); p2=(mx+dy*10,my-dx*10)
    big=Polygon([p1,p2,(p2[0]-dx*10,p2[1]-dy*10),(p1[0]-dx*10,p1[1]-dy*10)])
    side=shape.intersection(big); rest=shape.difference(big)
    return rest.union(reflect(side,p1,p2))
S1=fold(T,A,C); S2=fold(S1,B,C); print('fold ratio',S2.area/tot)
print('600',sorted({tuple(sorted((a,b,c))) for a in range(1,601) for b in range(1,601) if 600%(a*b)==0 for c in [600//(a*b)] if a>10 and b*c*(a-10)==200 and (a*b*(c+5)==1200 or b*c*(a+5)==1200 or a*c*(b+5)==1200)}))
rod=[n for n in range(1000,10000) for a,b,c,d in [tuple(map(int,str(n)))] if a==c+1 and d==a+1 and a+b+c+d==6 and 10*a+b==10*c+d+7]
print('rod',rod)
for n in rod:
    print([(g,x,y) for x in range(2,n) for y in range(x,n) if n%(x*y)==0 for g in [n//(x*y)] if g>=y])
print('esc',[(t,20+60*t) for t in [F(k,60) for k in range(1,120)] if 20+60*t==16+72*t])
# statements A..F (6), A: all below true; B: none below; C: exactly one above true; D: all above; E: none above; F: none above
for tv in itertools.product([0,1],repeat=6):
    a,b,c,d,e,f=tv
    ok = a==all(tv[1:]) and b==(not any(tv[2:])) and c==(sum(tv[:2])==1) and d==all(tv[:3]) and e==(not any(tv[:4])) and f==(not any(tv[:5]))
    if ok and sum(tv)==1: print('stmt',tv)
a,b=F(15),F(16); print('cont', 0.8*a==0.75*b, (a-F(3,4)*b)/F(6,10)/a)
