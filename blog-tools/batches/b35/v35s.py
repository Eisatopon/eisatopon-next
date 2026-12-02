import numpy as np, itertools
from scipy.optimize import milp, LinearConstraint, Bounds
R=6
P=[(a,b) for a in range(-R,R+1) for b in range(-R,R+1) if abs(a)<=R and abs(b)<=R and abs(a+b)<=R]
idx={p:i for i,p in enumerate(P)};n=len(P)
D=[(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
A=[];lb=[];ub=[]
for p,i in idx.items():
    nb=[idx[(p[0]+d[0],p[1]+d[1])] for d in D if (p[0]+d[0],p[1]+d[1]) in idx]
    a=np.zeros(n);a[nb]=1;a[i]+=6   # sum nb +6x <= 9 ; sum nb -3x >=0
    A.append(a.copy());lb.append(-np.inf);ub.append(9)
    a2=np.zeros(n);a2[nb]=1;a2[i]-=3;A.append(a2);lb.append(0);ub.append(np.inf)
A.append(np.ones(n));lb.append(1);ub.append(np.inf)
r=milp(np.ones(n),constraints=LinearConstraint(np.array(A),lb,ub),integrality=np.ones(n),bounds=Bounds(0,1))
print(r.status,r.fun)
if r.x is not None:
    S=[P[i] for i in range(n) if r.x[i]>.5];print(S)
    # verify geometry
    pts=[np.array([a+b/2,b*np.sqrt(3)/2])*2 for a,b in S]
    for i,p in enumerate(pts):
        d=[np.linalg.norm(p-q) for j,q in enumerate(pts) if j!=i]
        assert min(d)>=2-1e-9 and sum(abs(x-2)<1e-9 for x in d)==3
    print('verified coins',len(pts))
