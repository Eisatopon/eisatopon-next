from itertools import combinations, product
from fractions import Fraction as F
# 0: connected subsets of 7 segments
E={'a':('TL','TR'),'b':('TR','MR'),'c':('MR','BR'),'d':('BL','BR'),'e':('ML','BL'),'f':('TL','ML'),'g':('ML','MR')}
def conn(S):
    S=list(S); seen={S[0]}; st=[S[0]]
    while st:
        x=st.pop()
        for y in S:
            if y not in seen and set(E[x])&set(E[y]): seen.add(y); st.append(y)
    return len(seen)==len(S)
print(0, sum(conn(S) for r in range(1,8) for S in combinations(E,r)))
print(1, 8*8-6*6)
# 2 BFS
cap=(8,5,3); start=(8,0,0); prev={start:None}; q=[start]
for s in q:
    for i in range(3):
        for j in range(3):
            if i!=j:
                t=list(s); m=min(t[i],cap[j]-t[j]); t[i]-=m; t[j]+=m; t=tuple(t)
                if t not in prev: prev[t]=s; q.append(t)
g=[s for s in q if 4 in s][0]; p=[]
while g: p.append(g); g=prev[g]
print(2, p[::-1])
# 3
for b in ['χ','μ','α']:
    if [b=='χ', b!='χ', b!='α'].count(True)==1: print(3,b)
print(4, sum(1 for k in range(1000,10000) if (1000*k+388)%388==0))
print(5, F(100, 20+15+10+5))
print(6, (31+28+31)*30//2/6)
# 8 rabbits
cells=[(0,0),(0,1),(0,2),(1,0),(1,2),(2,0),(2,1),(2,2)]
sides=[lambda r,c:r==0,lambda r,c:r==2,lambda r,c:c==0,lambda r,c:c==2]
res=set()
for U in product(range(1,4),repeat=8):
  su=sum(U)
  if su%2: continue
  for L in product(range(1,4),repeat=8):
    if 2*sum(L)!=su: continue
    if all(sum(U[i]+L[i] for i,(r,c) in enumerate(cells) if f(r,c))==11 for f in sides):
        res.add(su+sum(L))
print(8, sorted(res))
print(9, 1000/20)
print(10, F(2,1)/(F(1,10)+F(1,30)))
for x in range(1,46):
    if x%2==0 and (x-2)+(x+2)+F(x,2)+2*x==45: print(11,x-2,x+2,F(x,2),2*x)
# 14
for vv in [F(n,72) for n in range(1,1000)]:
    u=48*vv*F(3,2)
    if (u-50)*F(2,3)/vv==24: print(14, vv, 24*vv+u)
print(15, F(1800,9))
print(16, F(1,F(7,10))-1, F(108,90)-1)
for D in [F(1)]:
    x=D/5; y=F(4,5)
    print(17, D-3*x==(D-x)/2, D-y/2==3*(D-y))
