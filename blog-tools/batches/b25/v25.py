from itertools import permutations, combinations
from fractions import Fraction as F
from functools import lru_cache
# 1 dictionary
L='ACENRT';sols=set()
for order in permutations(L):
  rank={c:i for i,c in enumerate(order)}
  key=lambda w:[rank[c] for c in w]
  words=sorted((''.join(p) for p in permutations(L)),key=key)
  i=words.index('NECTAR')
  if i+1<len(words) and words[i+1]=='TRANCE': sols.add((''.join(order),words[-1]))
print('dict',sols)
# 8 carrots
import sympy as sp
E_,M,C=sp.symbols('E M C')
s=sp.solve([sp.Eq(E_,M/2+C/3+1),sp.Eq(M,C/2+E_/3+2),sp.Eq(C,E_/2+M/3+3)],[E_,M,C]);print('carrots',s,sum(s.values()))
# 18 dwarfs: min positive and max difference of subset sums (big dwarf joins smaller side)
A=[105,120,140,168,210,280,420];T=sum(A)
diffs=sorted({abs(T-2*sum(c)) for r in range(0,8) for c in combinations(A,r)} - {0})
print('dwarfs min',diffs[0],'max',diffs[-1])
# 19 sausages: state = sorted tuple of chain lengths; move: choose chain n>=2, break link k (1..n-1) -> parts k, n-k; singles eaten by mover
@lru_cache(None)
def best(state):
  # returns max (mover eaten - opponent eaten) from here
  chains=[c for c in state if c>=2]
  if not chains: return 0
  res=-99
  st=list(state)
  for idx,n in enumerate(st):
    if n<2: continue
    for k in range(1,n):
      parts=[k,n-k];gain=sum(1 for p in parts if p==1)
      rest=st[:idx]+st[idx+1:]+[p for p in parts if p>1]
      res=max(res,gain-best(tuple(sorted(rest))))
  return res
print('sausages Tom-Jerry diff',best((7,)))
