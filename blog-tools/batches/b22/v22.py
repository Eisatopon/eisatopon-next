import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
N=8;cells=[(i,j) for i in range(N) for j in range(N)];idx={c:k for k,c in enumerate(cells)}
A=np.zeros((64,64))
for c in cells:
  for a,b in((1,0),(-1,0),(0,1),(0,-1)):
    d=(c[0]+a,c[1]+b)
    if d in idx: A[idx[c],idx[d]]=1
r=milp(c=np.ones(64),constraints=LinearConstraint(A,lb=1),integrality=np.ones(64),bounds=Bounds(0,1))
m=round(r.fun);print('min occupied',m,'max empty',64-m)
nodes=[(i,j) for i in range(3) for j in range(3)]
edges=set()
for (i,j) in nodes:
  for a,b in((1,0),(0,1)):
    if (i+a,j+b) in nodes: edges.add(frozenset({(i,j),(i+a,j+b)}))
def trails(u,used):
  c=1 if u==(2,2) else 0
  for e in edges:
    if u in e and e not in used:
      v=next(iter(e-{u}));c+=trails(v,used|{e})
  return c
print('trails',trails((0,0),frozenset()))
cnt=[(x,y,z) for x in range(60) for y in range(60) for z in range(1,60) if x*x*y==59*z]
print('lock',len(cnt),cnt)
