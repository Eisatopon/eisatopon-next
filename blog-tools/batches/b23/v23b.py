import numpy as np, itertools, math
from scipy.optimize import milp, LinearConstraint, Bounds
# torus kings
def kings(n):
  cells=[(i,j) for i in range(n) for j in range(n)];idx={c:k for k,c in enumerate(cells)}
  rows=[]
  for i in range(n):
    for j in range(n):
      # every 2x2 block (cyclic) at most 1 -> equivalent to no attacks
      r=np.zeros(n*n)
      for a in (0,1):
        for b in (0,1): r[idx[((i+a)%n,(j+b)%n)]]=1
      rows.append(r)
  A=np.array(rows)
  r=milp(c=-np.ones(n*n),constraints=LinearConstraint(A,ub=1),integrality=np.ones(n*n),bounds=Bounds(0,1))
  return round(-r.fun)
for n in range(3,12):
  print('n',n,'ILP',kings(n),'formula',(n*(n//2))//2)
