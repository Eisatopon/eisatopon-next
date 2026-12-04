import itertools, math
from collections import deque
from fractions import Fraction as F
# 0
C=['W','B','R','G','Gr']
def adj(p,a,b): return abs(p.index(a)-p.index(b))==1
print('#0',[p for p in itertools.permutations(C) if not adj(p,'W','B') and not adj(p,'W','R') and not adj(p,'W','Gr') and not adj(p,'G','B') and not adj(p,'G','Gr') and not adj(p,'B','R') and p.index('Gr')<p.index('R')])
# 2
res=set()
for k in range(2,9):
    for x in range(1,23):
        for y in range(1,x):
            for z in range(1,y):
                if k*(x+y+z)!=40: continue
                # assign places for each event: A,M,T get perms
                for ev in itertools.product(itertools.permutations('AMT'),repeat=k):
                    pts={'A':0,'M':0,'T':0}
                    for e in ev:
                        for p,who in zip((x,y,z),e): pts[who]+=p
                    if pts=={'A':22,'M':9,'T':9}:
                        # M won some event (javelin) and 100m is another event
                        for j in range(k):
                            if ev[j][0]=='M':
                                for h in range(k):
                                    if h!=j: res.add((k,x,y,z,ev[h][1]))
print('#2',res)
# 3
print('#3',[(a,b,c) for a in range(1,7) for b in range(1,a+1) for c in range(1,b+1) if a**3+b**3+c**3==216])
# 4 hats: perm took[i]=j means i took j's hat
names='ABCDEF'
sol=set()
for p in itertools.permutations(range(6)):
    if any(p[i]==i for i in range(6)): continue
    took=lambda i:p[i]
    whotook=lambda j:p.index(j)
    A,B,Cc,D,E,Fo=range(6)
    if took(A)!=whotook(B): continue
    if took(took(Cc))!=D: continue  # professor whose hat C took = took(C); he took hat of professor who took D's hat?? 
    sol.add(names[whotook(A)])
print('#4 v1',sol)
sol=set()
for p in itertools.permutations(range(6)):
    if any(p[i]==i for i in range(6)): continue
    took=lambda i:p[i]; whotook=lambda j:p.index(j)
    A,B,Cc,D,E,Fo=range(6)
    c1= took(A)==whotook(B)
    c2= took(took(Cc))==whotook(D)
    c3= whotook(E)!=took(Fo)
    if c1 and c2 and c3: sol.add(names[whotook(A)])
print('#4 v2',sol)
# 6
print('#6',sum(1 for t in itertools.product(range(10),repeat=6) if sum(t)==16))
# 11
for t in (F(60,11),F(300,11)): print('#11',t,22*(1-t/60))
# 12 milk BFS
cap=(10,10,5,4); start=(10,10,0,0)
prev={start:None}; q=deque([start])
while q:
    s=q.popleft()
    if s[2]==2 and s[3]==2: break
    for i in range(4):
        for j in range(4):
            if i==j or s[i]==0 or s[j]==cap[j]: continue
            m=min(s[i],cap[j]-s[j]); t=list(s); t[i]-=m; t[j]+=m; t=tuple(t)
            if t not in prev: prev[t]=s; q.append(t)
path=[]
while s: path.append(s); s=prev[s]
print('#12',len(path)-1,path[::-1])
