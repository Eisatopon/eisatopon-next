from collections import deque
from itertools import permutations as P, product
import math
def bfs(cap,start,goal):
    prev={start:None};q=deque([start])
    while q:
        s=q.popleft()
        if goal(s):
            n=0;t=s
            while prev[t]: t=prev[t];n+=1
            return n
        for i in range(len(cap)):
            for j in range(len(cap)):
                if i!=j and s[i]>0 and s[j]<cap[j]:
                    m=min(s[i],cap[j]-s[j]); t=list(s); t[i]-=m; t[j]+=m; t=tuple(t)
                    if t not in prev: prev[t]=s; q.append(t)
print(3,bfs((20,20,5,4),(20,20,0,0),lambda s:s[2]==2 and s[3]==2))
print(13,bfs((10,10,5,4),(10,10,0,0),lambda s:s[2]==3 and s[3]==3))
print('7a',bfs((80,5,4),(80,0,0),lambda s:s[1]==2))
print('7b',bfs((80,80,4,5),(80,80,0,0),lambda s:s[2]==2 and s[3]==0))  # 5-jug gone? Alice took it with 2L
print('7b2',bfs((80,80,4),(80,80,0),lambda s:s[2]==2))
# 14
import sympy as sp
x,y,s=sp.symbols('x y s',positive=True)
for sol in sp.solve([x**2+y**2-900,(s-x)**2+y**2-1600,x**2+(s-y)**2-2500],[x,y,s],dict=True):
    print(14,{k:float(v) for k,v in sol.items()}, float(sol[s]**2), float(sp.sqrt((sol[s]-sol[x])**2+(sol[s]-sol[y])**2)))
# 15
print(15,[(b,w,100-b-w) for b in range(1,100) for w in range(1,100) if 100-b-w>=1 and 15*b+9*w+(100-b-w)==300])
# 16 ages brute: A,B,N current; "when A was B-1": years ago t1=A-(B-1)
res=[]
for A in range(51,100):
  for B in range(1,120):
    for N in range(1,120):
      t1=A-(B-1)
      if t1<0: continue
      if 2*(N-t1)!=B+3: continue
      # second: at that same moment N-t1 = 2*(B's age when N was (A-3)/3)
      if (A-3)%3: continue
      t2=N-(A-3)//3
      if t2<0: continue
      if N-t1!=2*(B-t2): continue
      # third: when B was 2A (years ago/ahead t3 = B-2A, may be future), N was (B-1)/4
      if (B-1)%4: continue
      t3=B-2*A
      if N-t3!=(B-1)//4: continue
      res.append((A,B,N))
print(16,res)
# 17
names='ABCD'
for p in P(names):
    sur=dict(zip(names,p))
    if any(sur[n]==n for n in names) or sur['C']=='A': continue
    who_sur=lambda x:[n for n in names if sur[n]==x][0]
    if sur['B']==sur[who_sur(who_sur('D'))] if False else sur['B']==who_sur(who_sur('D')): print(17,sur)
# 18 derangements 5
print(18,sum(1 for p in P(range(5)) if all(p[i]!=i for i in range(5))))
# 19
print(19,[(b,o,d) for b in range(21,500) for o in range(1,500) for d in range(1,500) if 7*b+3*o+5*d==349 and 5*b+7*o+3*d==389])
