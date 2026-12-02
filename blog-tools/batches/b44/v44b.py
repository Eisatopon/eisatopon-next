import itertools, math, sympy as sp, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
rows=['-','-','+'];cols=['+','-','0']
sg=lambda v:'+' if v>0 else '-' if v<0 else '0'
for name,diagf in (('main',lambda G:G[0][0]+G[1][1]+G[2][2]),('anti',lambda G:G[0][2]+G[1][1]+G[2][0])):
    sols=[]
    for g in set(itertools.permutations([1,1,1,-1,-1,-1,0,0,0])):
        G=[g[0:3],g[3:6],g[6:9]]
        if all(sg(sum(G[i]))==rows[i] for i in range(3)) and all(sg(sum(G[i][j] for i in range(3)))==cols[j] for j in range(3)) and sg(diagf(G))=='0': sols.append(G)
    print(name,len(sols))
L=sp.symbols('L',positive=True);h=sp.sqrt(L**2-4)
eq=sp.Eq((4-6/L)**2+(3*h/L)**2,(L-3)**2)
print('ladder',[s for s in sp.solve(eq,L)], [sp.N(s) for s in sp.solve(eq,L)])
# skating ILP: maximize t s.t. each skater sum >= t
S,J,P=20,9,20
nv=S*J*P
def v(s,j,p): return (s*J+j)*P+p
# extra vars: lo[s],hi[s] (continuous), t
nlo=nv; nhi=nv+S; nt=nv+2*S; N=nt+1
A=[];lb=[];ub=[]
def row(d,l,u):
    a=np.zeros(N)
    for k,val in d.items(): a[k]+=val
    A.append(a);lb.append(l);ub.append(u)
for j in range(J):
    for s in range(S): row({v(s,j,p):1 for p in range(P)},1,1)
    for p in range(P): row({v(s,j,p):1 for s in range(S)},1,1)
for s in range(S):
    for j in range(J):
        place={v(s,j,p):p+1 for p in range(P)}
        d=dict(place);d[nhi+s]=-1;row(d,-np.inf,0)   # place<=hi
        d=dict(place);d[nlo+s]=-1;row(d,0,np.inf)    # place>=lo
    row({nhi+s:1,nlo+s:-1},-np.inf,3)
    d={v(s,j,p):p+1 for j in range(J) for p in range(P)};d[nt]=-1;row(d,0,np.inf)
c=np.zeros(N);c[nt]=-1
integ=np.zeros(N);integ[:nv]=1
bl=np.zeros(N);bu=np.ones(N);bl[nlo:nt]=1;bu[nlo:nt]=20;bu[nt]=200
r=milp(c,constraints=LinearConstraint(np.array(A),lb,ub),integrality=integ,bounds=Bounds(bl,bu),options={'time_limit':400})
print('skating max c1',-r.fun if r.x is not None else None,r.status,r.message)
