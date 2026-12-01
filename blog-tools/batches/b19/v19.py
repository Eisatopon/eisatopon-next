from itertools import product, permutations
from math import prod
from collections import deque
# 3 logic
sols=[]
for t in product([0,1],repeat=6):
  a,b,c,d,e,f=t
  ok = (a==(b and c and d and e and f)) and (b==(not(c or d or e or f))) and (c==(a and b)) and (d==(a+b+c==1)) and (e==(not(a or b or c or d))) and (f==(not(a or b or c or d or e)))
  if ok: sols.append(t)
print('logic',sols)
# 6 bolyai
r=[(b,dd) for b in range(1801,1901) if b%17==0 for dd in range(b+51,1901) if dd%31==0 and sum(min(str(b).count(ch),str(dd).count(ch)) for ch in set(str(b)))==3]
print('years',r)
# 9 seven-eleven in cents, one item 150
s=set()
for a in range(1,562):
  for b in range(a,562-a):
    c=561-a-b
    if c<b: continue
    if a*b*c*150==711*10**6: s.add((a,b,c))
print('711',s)
# 12 scores
sc={10*c+u for c in range(16) for u in range(16-c)}
print('missing',len([x for x in range(1,150) if x not in sc]))
# 14 check
print('check',[(d,c) for d in range(100) for c in range(100) if 100*c+d-5==2*(100*d+c)])
# 13 paths
cells={(r,c) for r in range(4) for c in range(4)}|{(r,c) for r in range(2,6) for c in range(3,7)}
from functools import lru_cache
@lru_cache(None)
def P(r,c):
  if (r,c)==(0,0): return 1
  if (r,c) not in cells: return 0
  return (P(r-1,c) if r>0 else 0)+(P(r,c-1) if c>0 else 0)
print('paths',P(5,6))
# 18,19
print(99/(1+1/2+1/3), 10000/108.9)
