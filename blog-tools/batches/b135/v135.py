import math,itertools
from fractions import Fraction as F
from collections import deque
# 1
for k in range(6):
    truth=[ (5-k==0) and False for _ in range(5)]
sols=[]
for T in itertools.product([0,1],repeat=5):
    nf=5-sum(T)
    if all(T[i]==(nf==i+1) for i in range(5)): sols.append(T)
print('1',sols)
r=math.sqrt(300/math.pi);s=math.sqrt(400/math.sqrt(3));print('2',r,s*math.sqrt(3)/2)
# 3 jealous husbands classic: no woman with another man unless her husband present (banks and boat)
def safe(group):
    men={p[1] for p in group if p[0]=='M'};women={p[1] for p in group if p[0]=='W'}
    return not men or all(w in men for w in women)
P=[('M',i) for i in range(3)]+[('W',i) for i in range(3)]
start=(frozenset(P),0);goal=(frozenset(),1)
dist={start:0};q=deque([start])
while q:
    L,b=q.popleft()
    side=L if b==0 else frozenset(P)-L
    for n in (1,2):
        for grp in itertools.combinations(side,n):
            g=set(grp)
            if not safe(g): continue
            NL=L-g if b==0 else L|g
            if safe(NL) and safe(frozenset(P)-NL):
                st=(frozenset(NL),1-b)
                if st not in dist: dist[st]=dist[(L,b)]+1;q.append(st)
print('3 classic',dist.get(goal))
# boat-only rule
dist={start:0};q=deque([start])
while q:
    L,b=q.popleft()
    side=L if b==0 else frozenset(P)-L
    for n in (1,2):
        for grp in itertools.combinations(side,n):
            g=set(grp)
            if not safe(g): continue
            NL=L-g if b==0 else L|g
            st=(frozenset(NL),1-b)
            if st not in dist: dist[st]=dist[(L,b)]+1;q.append(st)
print('3 boat-only',dist.get(goal))
print('5',F(2,3))
x=1
while math.isqrt(13*x*x+1)**2!=13*x*x+1: x+=1
print('9',x,13*x*x,13*x*x+1)
print('10',[(a,b) for a in range(1,200) for b in range(a,200) if a*b*(a+b)==29400])
for d in (3,4,5): print('12',d,[n for n in range(10**(d-1),10**d) if (n*n)%10**d==n])
# 13 pursuit sim
import numpy as np
p=np.array([[0,30],[30,30],[30,0],[0,0]],float);t=0;dt=0.001
while np.linalg.norm(p[0]-p[1])>0.01:
    v=np.roll(p,-1,0)-p;v/= np.linalg.norm(v,axis=1)[:,None];p+=v*dt;t+=dt
print('13',t)
# 16 magic square a b c/d e f/g h i
import sympy as sp
a,b,c,d,e,f,i,Sm=sp.symbols('a b c d e f i S');g,h=13,18
M=[[a,b,c],[d,e,f],[g,h,i]]
eqs=[sum(r)-Sm for r in M]+[sum(M[r][k] for r in range(3))-Sm for k in range(3)]+[a+e+i-Sm,c+e+g-Sm,f-4*i,e-3*d]
print('16',sp.solve(eqs,[a,b,c,d,e,f,i,Sm],dict=True))
# 17
sol=[]
for p in itertools.permutations([2,3,4,5,6,7,8,9]):
    A,B,C,D,E,Fv,G,H=p
    def lr(x,ops):
        v=x[0]
        for o,y in zip(ops,x[1:]):
            v={'+':v+y,'-':v-y,'*':v*y,':':F(v,y)}[o]
        return v
    if lr([A,B,C],'+-')==1 and lr([D,1,E],'+:')==2 and lr([Fv,G,H],'--')==2 and lr([A,D,Fv],'*-')==4 and lr([B,1,G],'**')==6 and lr([C,E,H],'+-')==4: sol.append(p)
print('17',sol)
print('18',14,math.comb(14,7))
print('19',F(45*15,25))
