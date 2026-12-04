import math, scipy.integrate as si, numpy as np
# dog: square [0,1.2]^2, P=(0.3,0), leash 3. Geodesic distance via corners, vectorized grid
def inside(x,y): return (x>0)&(x<1.2)&(y>0)&(y<1.2)
def seg_ok(px,py,X,Y):
    ok=np.ones(X.shape,bool)
    for t in np.linspace(0.002,0.998,300):
        ok&=~inside(px+(X-px)*t,py+(Y-py)*t)
    return ok
n=1400;xs=np.linspace(-3.5,4.7,n);ys=np.linspace(-3.5,4.7,n);h=xs[1]-xs[0]
X,Y=np.meshgrid(xs,ys)
INF=1e9
A=(0,0);B=(1.2,0);C=(1.2,1.2);D=(0,1.2);P=(0.3,0)
dist=lambda p:np.hypot(X-p[0],Y-p[1])
g=np.where(seg_ok(*P,X,Y),dist(P),INF)
for (cor,base) in [(A,0.3),(B,0.9),(D,1.5),(C,2.1)]:
    g=np.minimum(g,np.where(seg_ok(*cor,X,Y),base+dist(cor),INF))
g[inside(X,Y)]=INF
print('grid',(g<=3).sum()*h*h)
f=lambda x: max(math.sqrt(max(2.25-x*x,0)), math.sqrt(max(.81-(x-1.2)**2,0)) if 0.3<=x<=1.2 else 0)
top=si.quad(f,0,1.2,points=[0.3],limit=200)[0]
tot=math.pi*9/2+math.pi*2.7**2/4+math.pi*2.1**2/4+top
print('exact',tot,top)
# intersection x of the two arcs
xi=(2.25-0.81+1.44)/2.4;print('xi',xi, math.sqrt(2.25-xi*xi))
