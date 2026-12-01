from collections import deque
from itertools import product
import math
# 0
D={1:0};Q=deque([1])
while Q:
  u=Q.popleft()
  if u==2023: break
  for v in (u*3,u-1):
    if 0<v<20000 and v not in D: D[v]=D[u]+1;Q.append(v)
print('steps',D[2023])
# 7 beds: TL,TR,B1,B2,B3
E_=[('TL','TR'),('TL','B1'),('TL','B2'),('TR','B2'),('TR','B3'),('B1','B2'),('B2','B3')]
V=['TL','TR','B1','B2','B3'];c=0
for col in product(range(3),repeat=5):
  m=dict(zip(V,col))
  if all(m[a]!=m[b] for a,b in E_): c+=1
print('beds',c)
# 10 ages a<=b<=c<=d? oldest d<20, youngest a: a+d=b+c, 2ad=bc
sols=[(a,b,c,d) for a in range(1,20) for b in range(a,20) for c in range(b,20) for d in range(c,20) if a+d==b+c and 2*a*d==b*c]
print('ages',sols)
# 1 room
w=(11+math.sqrt(233))/2;print('room',w,w+4,w+7, 'check',2*w**3, w*(w+4)*(w+7))
# 2
n=57165;print([d for d in range(1,100) if n%d==0])
