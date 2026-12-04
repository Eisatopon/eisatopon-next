import math, itertools
W,Dp,H=1.0,1.0,2.0
V={}
for x in (0,1):
  for y in (0,1):
    for z in (0,1): V[(x,y,z)]=(x*W,y*Dp,z*H)
faces={'bot':[(0,0,0),(1,0,0),(1,1,0),(0,1,0)],'top':[(0,0,1),(1,0,1),(1,1,1),(0,1,1)],
       'y0':[(0,0,0),(1,0,0),(1,0,1),(0,0,1)],'y1':[(0,1,0),(1,1,0),(1,1,1),(0,1,1)],
       'x0':[(0,0,0),(0,1,0),(0,1,1),(0,0,1)],'x1':[(1,0,0),(1,1,0),(1,1,1),(1,0,1)]}
def shared(f,g): return [v for v in faces[f] if v in faces[g]]
def d3(a,b): return math.dist(V[a],V[b])
def place_first(f):
    # 2D coords for face f: pick first vertex origin, isometric embedding
    vs=faces[f];o=V[vs[0]];u=[V[vs[1]][i]-o[i] for i in range(3)];nu=math.hypot(*u);u=[c/nu for c in u]
    w=[V[vs[3]][i]-o[i] for i in range(3)];nw=math.hypot(*w);w=[c/nw for c in w]
    return {v:(sum((V[v][i]-o[i])*u[i] for i in range(3)),sum((V[v][i]-o[i])*w[i] for i in range(3))) for v in vs},(o,u,w)
def to2d(f,pt3,frame):
    o,u,w=frame;return (sum((pt3[i]-o[i])*u[i] for i in range(3)),sum((pt3[i]-o[i])*w[i] for i in range(3)))
def unfold_next(prev2d,f,g):
    a,b=shared(f,g);A,B=prev2d[a],prev2d[b]
    # opposite side of prev face centroid
    cx=sum(p[0] for p in prev2d.values())/4;cy=sum(p[1] for p in prev2d.values())/4
    ex,ey=B[0]-A[0],B[1]-A[1];L=math.hypot(ex,ey);ex,ey=ex/L,ey/L;nx,ny=-ey,ex
    if (cx-A[0])*nx+(cy-A[1])*ny>0: nx,ny=-nx,-ny
    out={}
    for v in faces[g]:
        # 3D coords relative to edge a: along-edge component and perpendicular distance
        P=V[v];Pa=V[a];Pb=V[b];e=[Pb[i]-Pa[i] for i in range(3)];el=math.hypot(*e);e=[c/el for c in e]
        r=[P[i]-Pa[i] for i in range(3)];t=sum(r[i]*e[i] for i in range(3));perp=math.sqrt(max(0,sum(c*c for c in r)-t*t))
        out[v]=(A[0]+t*ex+perp*nx,A[1]+t*ey+perp*ny)
    return out,(a,b)
def cross(p,q,r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
def seg_inter(p1,p2,q1,q2):
    d1=cross(q1,q2,p1);d2=cross(q1,q2,p2);d3_=cross(p1,p2,q1);d4=cross(p1,p2,q2)
    return (d1*d2<=1e-12) and (d3_*d4<=1e-12)
adjf={f:[g for g in faces if g!=f and len(shared(f,g))==2] for f in faces}
start=(0,0,0)
seqs=[]
def gen(seq,k):
    if seq[-1]=='top': seqs.append(seq[:]);return
    if k==0: return
    for g in adjf[seq[-1]]:
        if g in seq: continue
        seq.append(g);gen(seq,k-1);seq.pop()
for f0 in ('bot','y0','x0'): gen([f0],4)
def geo(target3):
    best=1e9
    for seq in seqs:
        c2d,_=place_first(seq[0]);edges=[]
        for f,g in zip(seq,seq[1:]):
            c2d_new,e=unfold_next(c2d,f,g);edges.append((c2d[e[0]],c2d[e[1]]));c2d=c2d_new
        # target 2D on top face: interpolate using top face vertex coords
        tv=faces['top'];P00=c2d[(0,0,1)];P10=c2d[(1,0,1)];P01=c2d[(0,1,1)]
        tx,ty=target3[0]/W,target3[1]/Dp
        T=(P00[0]+tx*(P10[0]-P00[0])+ty*(P01[0]-P00[0]),P00[1]+tx*(P10[1]-P00[1])+ty*(P01[1]-P00[1]))
        S0,_=place_first(seq[0]);S=S0[start] if start in S0 else None
        if S is None: continue
        if all(seg_inter(S,T,a,b) for a,b in edges):
            best=min(best,math.dist(S,T))
    return best
print('B corner',geo((1,1,2)),math.sqrt(8))
N=200;best=(0,None)
for i in range(N+1):
  for j in range(N+1):
    x,y=i/N,j/N;d=geo((x,y,2))
    if d>best[0]: best=(d,(x,y))
print('max on top',best, 'sqrt(65/8)',math.sqrt(65/8))
