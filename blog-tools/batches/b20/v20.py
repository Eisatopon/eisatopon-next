from itertools import combinations, product
from collections import deque
from decimal import Decimal, getcontext
# 3 barrels
B=[16,20,19,24,17,25,16]
for i,b in enumerate(B):
  rest=B[:i]+B[i+1:];S=sum(rest)
  if S%3: continue
  for r in range(1,len(rest)):
    for c in combinations(range(len(rest)),r):
      if sum(rest[j] for j in c)==S//3: print('beer',b,'buyer1',[rest[j] for j in c]); break
# 4 room tiles: 10x7 plus 6x2 alcove centred on a long wall
cells={(x,y) for x in range(10) for y in range(7)}|{(x,y) for x in range(2,8) for y in range(7,9)}
touch=sum(1 for (x,y) in cells if any((x+dx,y+dy) not in cells for dx,dy in((1,0),(-1,0),(0,1),(0,-1))))
print('tiles touching wall',touch,'of',len(cells))
# 6
getcontext().prec=60
v=(Decimal(10).sqrt()+Decimal(5).sqrt())**6;print('pow6',v)
# 8 volumes BFS: move block of 3 adjacent elsewhere
s=(1,5,6,2,4,3,7);g=tuple(range(1,8))
D={s:None};Q=deque([s])
while Q:
  u=Q.popleft()
  if u==g: break
  for i in range(5):
    blk=u[i:i+3];rest=u[:i]+u[i+3:]
    for j in range(len(rest)+1):
      w=rest[:j]+blk+rest[j:]
      if w not in D: D[w]=u;Q.append(w)
path=[];u=g
while u: path.append(u);u=D[u]
print('volumes moves',len(path)-1,path[::-1])
# 13 statements exactly one true
for t in product([0,1],repeat=5):
  a,b,c,d,e=t
  ok=a==(b and c and d and e) and b==(not(c or d or e)) and c==(d or e) and d==(a and b and c) and e==(not(a or b or c or d))
  if ok and sum(t)==1: print('stmt',t)
  if ok: print('consistent',t)
# 15 delannoy
from functools import lru_cache
@lru_cache(None)
def Dl(m,n): return 1 if m==0 or n==0 else Dl(m-1,n)+Dl(m,n-1)+Dl(m-1,n-1)
print('king',Dl(3,3),Dl(7,7))
import math;print('14!',math.factorial(14))
