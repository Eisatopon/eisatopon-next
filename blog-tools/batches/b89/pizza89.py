import numpy as np, math
from scipy.optimize import fsolve
def areas(a,b,t):
    # square [0,1]^2, lines through (a,b) with directions t and t+pi/2; compute 4 quadrant areas via polygon clipping
    def clip(poly,n,c):  # keep n.x>=c
        out=[]
        for i in range(len(poly)):
            P=poly[i];Q=poly[(i+1)%len(poly)]
            fp=n@P-c; fq=n@Q-c
            if fp>=0: out.append(P)
            if fp*fq<0: out.append(P+(Q-P)*fp/(fp-fq))
        return out
    def A(p):
        return 0.5*abs(sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))) if len(p)>2 else 0
    sq=[np.array(v,float) for v in [(0,0),(1,0),(1,1),(0,1)]]
    P=np.array([a,b]);u=np.array([math.cos(t),math.sin(t)]);v=np.array([-u[1],u[0]])
    res=[]
    for s1,s2 in [(1,1),(-1,1),(-1,-1),(1,-1)]:
        p=clip(sq,s1*u,s1*(u@P)); p=clip(p,s2*v,s2*(v@P)); res.append(A(p))
    return res
import random
vals=[]
for _ in range(4000):
    t=random.uniform(0,math.pi/2); a=random.uniform(.05,.95)
    def F(x):
        b=x[0]; r=areas(a,b,t); return [r[0]-r[1]]
    # require r0=r1=r2: two eqs in (a,b) for fixed t
    def G(x):
        r=areas(x[0],x[1],t); return [r[0]-r[1],r[1]-r[2]]
    x0=[random.uniform(.05,.95),random.uniform(.05,.95)]
    sol,info,ier,msg=fsolve(G,x0,full_output=True)
    if ier==1 and 0<sol[0]<1 and 0<sol[1]<1:
        r=areas(sol[0],sol[1],t)
        if abs(r[0]-r[1])<1e-9 and abs(r[1]-r[2])<1e-9 and min(r)>1e-6: vals.append(r[3]/r[0])
print(len(vals),min(vals),max(vals))
