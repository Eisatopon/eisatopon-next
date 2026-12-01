from itertools import permutations
from functools import lru_cache
# 5 brothers: ranks 1..4 in age (1=oldest), height (1=tallest), weight (1=heaviest)
B=['Σ','Μ','Κ','Ι'];sols=[]
for age in permutations(range(1,5)):
  for h in permutations(range(1,5)):
    for w in permutations(range(1,5)):
      a=dict(zip(B,age));H=dict(zip(B,h));W=dict(zip(B,w))
      if H['Σ']!=1 or a['Σ']>=a['Μ'] or W['Μ']!=4 or a['Κ']!=1 or H['Κ']<=H['Ι'] or W['Ι']!=1: continue
      if any(len({a[x],H[x],W[x]})<3 for x in B): continue
      sols.append((a,H,W))
print('brothers',len(sols));[print(s) for s in sols]
# 10 piles: sizes sum 40, max pile 20; merge two if sum<=20; player who can't move loses
@lru_cache(None)
def win(st):
  st=list(st)
  for i in range(len(st)):
    for j in range(i+1,len(st)):
      if st[i]+st[j]<=20:
        n=sorted(st[:i]+st[i+1:j]+st[j+1:]+[st[i]+st[j]])
        if not win(tuple(n)): return True
  return False
import sys;sys.setrecursionlimit(10000)
print('Anna wins' if win(tuple([1]*40)) else 'Michalis wins')
# 17 horses
for o in permutations('ABC'):
  s=[o[0]=='A', o[0]!='B', o[2]!='C']
  if sum(s)==1: print('horses',o)
# 19
a=[1,1]
while len(a)<2020:
  x=a[-1]+a[-2];a.append(x if x<9 else x-8)
print('term2020',a[2019],a[:14])
