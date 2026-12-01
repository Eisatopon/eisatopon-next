import itertools, numpy as np, sympy
# facelets of 2x2x2 cube surface
facelets=[]
for ax in range(3):
  for v in (0,2):
    for a in (0,1):
      for b in (0,1):
        o=[ax2 for ax2 in range(3) if ax2!=ax]
        corners=[]
        for da,db in ((0,0),(1,0),(1,1),(0,1)):
          p=[0,0,0];p[ax]=v;p[o[0]]=a+da;p[o[1]]=b+db;corners.append(tuple(p))
        edges={frozenset({corners[k],corners[(k+1)%4]}) for k in range(4)}
        facelets.append(edges)
n=len(facelets)
A=sympy.zeros(n,n)
for i in range(n):
  for j in range(n):
    if i!=j and facelets[i]&facelets[j]: A[i,j]=1
print('neighbour counts',set(sum(A.row(i)) for i in range(n)))
M=A+sympy.eye(n)
print('rank',M.rank())
sol=M.gauss_jordan_solve(sympy.Matrix([13]*n))
print('solution',sol[0].T, 'free params',sol[1].shape)
