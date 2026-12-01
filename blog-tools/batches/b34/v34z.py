import networkx as nx, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
V=[(r,c) for r in range(8) for c in range(8)];idx={v:i for i,v in enumerate(V)}
E=[]
for (r,c) in V:
    for dr,dc in [(3,2),(2,3)]:
        for sr in (1,-1):
            for sc in (1,-1):
                q=(r+sr*dr,c+sc*dc)
                if q in idx and idx[q]>idx[(r,c)]: E.append((idx[(r,c)],idx[q]))
n=64
# vars x(64) in S, y(64) in T. x_v+x_u<=1 ; x_v <= y_u for edges both directions; x_v+y_v<=1
A=[];lb=[];ub=[]
def row(d,l,u):
    a=np.zeros(2*n)
    for k,v in d.items(): a[k]+=v
    A.append(a);lb.append(l);ub.append(u)
for u,v in E:
    row({u:1,v:1},-np.inf,1); row({u:1,n+v:-1},-np.inf,0); row({v:1,n+u:-1},-np.inf,0)
for v in range(n): row({v:1,n+v:1},-np.inf,1)
c=np.concatenate([-np.ones(n),np.ones(n)])
r=milp(c,constraints=LinearConstraint(np.array(A),lb,ub),integrality=np.ones(2*n),bounds=Bounds(0,1))
x=np.round(r.x).astype(int);S=[V[i] for i in range(n) if x[i]];T=[V[i] for i in range(n) if x[n+i]]
print('|S|-|T| =',-r.fun,len(S),len(T))
print('S',S)
