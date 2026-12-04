import itertools, math
from fractions import Fraction as F
# #0 example with all ten digits
print('#0',F(148,296)+F(35,70), sorted('148296'+'3570'))
# #1
print('#1',len([r for r in range(17,2001,17) if r%11 in (1,10)]))
# #2 circles: lines
names=['TL','TM','TR','C','BL','BM','BR']
lines=[('TL','TM','TR'),('BL','BM','BR'),('TM','C','BM'),('TL','C','BR'),('TR','C','BL')]
sols=[]
for p in itertools.permutations(range(1,8)):
    d=dict(zip(names,p))
    if all(sum(d[x] for x in l)==12 for l in lines): sols.append(d)
print('#2',len(sols),sols[:2],{s['C'] for s in sols})
# #4 skripka ILP
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
N=8; cells=[(r,c) for r in range(N) for c in range(N)]  # r=0 top row
idx=lambda r,c,t: (r*N+c)*2+t   # t=0 right-handed: attacks (r,c-1),(r-1,c+1); t=1 left: (r,c+1),(r-1,c-1)
def att(r,c,t): return [(r,c-1),(r-1,c+1)] if t==0 else [(r,c+1),(r-1,c-1)]
A=[];lb=[];ub=[]
for r,c in cells:
    row=np.zeros(128); row[idx(r,c,0)]=1; row[idx(r,c,1)]=1; A.append(row); lb.append(0); ub.append(1)
    for t in (0,1):
        for rr,cc in att(r,c,t):
            if 0<=rr<N and 0<=cc<N:
                row=np.zeros(128); row[idx(r,c,t)]=1; row[idx(rr,cc,0)]+=1; row[idx(rr,cc,1)]+=1; A.append(row); lb.append(0); ub.append(1)
res=milp(-np.ones(128),constraints=LinearConstraint(np.array(A),lb,ub),integrality=np.ones(128),bounds=Bounds(0,1))
x=np.round(res.x).astype(int); print('#4 max',-round(res.fun))
for r in range(N): print('   ',''.join('R' if x[idx(r,c,0)] else 'L' if x[idx(r,c,1)] else '.' for c in range(N)))
# #6
C=20*math.pi; d=3600%C; print('#6',d,min(d,C-d),3600//C)
# #7
import calendar
cnt=0
for y in range(2001,2101):
    yy=y%100
    for m in range(1,13):
        for dd in range(1,calendar.monthrange(y,m)[1]+1):
            if (y<2100 and m*dd==yy) or (y==2100 and m*dd==100): cnt+=1
print('#7',cnt)
# #8 exact
a=[F(4*60)+F(m) for m in []]
sol=[t for t in [F(k,11) for k in range(0,60*11)] if ((F(6)*t-(120+F(1,2)*t))%360) in (90,270)]
print('#8a',[(int(t),t-int(t)) for t in sol])
t=F(180,11)  # 3:t minutes: 6t=90+t/2
sec=(t-int(t))*60; ang=(sec*6 - (90+t/2))%360; print('#8b',t,float(sec),ang,float(ang))
# #9
for e in ['111-11','33*3+3/3','5*5*5-5*5','(5+5+5+5)*5','99+9/9']: print('#9',e,eval(e))
# #11
ok=all(any(sum(x for x,b in zip([1,2,4,8,16,32],bits) if b)==s for bits in itertools.product((0,1),repeat=6)) for s in range(1,64)); print('#11',ok)
# #13 exact via grid
n=600; good=sum(1 for i in range(1,n) for j in range(1,n) if max(min(i,j),abs(i-j),n-max(i,j))<n/2); print('#13',good/(n-1)**2)
# #17 Gamow: treasure independent of gallows
import random
for _ in range(3):
    H=complex(random.uniform(-5,5),random.uniform(-5,5)); B=-1; P=1
    S1=B+(B-H)*(-1j); S2=P+(P-H)*(1j); print('#17',(S1+S2)/2)
# #18
print('#18',F(1,100)*10/F(2,100))
print('#4 status',res.status,res.message)
g=[['.']*8 for _ in range(8)]
for r in range(8):
    for c in range(8):
        if x[idx(r,c,0)]: g[r][c]='R'
        if x[idx(r,c,1)]: g[r][c]='L'
bad=0
for r in range(8):
    for c in range(8):
        if g[r][c]=='.': continue
        for rr,cc in att(r,c,0 if g[r][c]=='R' else 1):
            if 0<=rr<8 and 0<=cc<8 and g[rr][cc]!='.': bad+=1
print('#4 independent check: pieces',sum(row.count('R')+row.count('L') for row in g),'attacks',bad)
