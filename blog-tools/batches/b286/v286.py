from itertools import permutations as P, product, combinations
from fractions import Fraction as F
# 4
s=set()
for p in P(range(1,10)):
    a=p[0]*100+p[1]*10+p[2]; b=p[3]*100+p[4]*10+p[5]; c=p[6]*100+p[7]*10+p[8]
    if a+b==c and a<b: s.add((a,b,c))
print(4,len(s),all(c%9==0 for a,b,c in s))
# 7
for n in range(3,100):
    for K in range(1,100000):
        if F(K,n-2)-F(K,n)==72 and F(K,n-2)-F(K,n-1)==40: print(7,n,K)
# 9 BFS: items W1,W2,D,G,C ; boat: you + up to 2
items=['W1','W2','D','G','C']
def safe(side):
    s=set(side); w=('W1' in s or 'W2' in s)
    if w and ('D' in s or 'G' in s): return False
    if 'D' in s and 'G' in s: return False
    if 'G' in s and 'C' in s: return False
    return True
from collections import deque
start=(frozenset(items),0); goal=(frozenset(),1)
prev={start:None};q=deque([start])
while q:
    st=q.popleft()
    if st==goal: break
    left,me=st; here=left if me==0 else frozenset(items)-left
    for k in range(3):
        for mv in combinations(sorted(here),k):
            nl=left-set(mv) if me==0 else left|set(mv)
            stay=nl if me==0 else frozenset(items)-nl
            if not safe(stay): continue
            ns=(frozenset(nl),1-me)
            if ns not in prev: prev[ns]=(st,mv); q.append(ns)
path=[];st=goal
while prev.get(st): st,mv=prev[st]; path.append(mv)
print(9,len(path),path[::-1])
# 10 Smullyan: states: number of black stamps per person (0..2), total black<=4, white<=4
W=[w for w in product(range(3),repeat=3) if sum(w)<=4 and 6-sum(w)<=4]
def knows(i,w,S):
    return len({v[i] for v in S if all(v[j]==w[j] for j in range(3) if j!=i)})==1
S=set(W)
for who,ans in [(0,False),(1,False),(2,False),(0,False)]:
    S={w for w in S if knows(who,w,S)==ans}
print(10,{w for w in S if knows(1,w,S)}, {w[1] for w in S if knows(1,w,S)})
# 16 grid vertices x in 0,12,21 y in 0,6,21
xs=[0,12,21];ys=[0,6,21]
V=[(x,y) for x in range(3) for y in range(3)]
import itertools
def d(a,b): return abs(xs[a[0]]-xs[b[0]])+abs(ys[a[1]]-ys[b[1]])
C=[(0,0),(0,2),(2,0),(2,2)]
print(16,min(sum(d(o[i],o[i+1]) for i in range(3)) for o in P(C)))
# 19
r=[]
for n in range(10000,100000):
    s=str(n)
    if sum(a==b for a,b in zip(s,'20489'))==2 and sum(a==b for a,b in zip(s,'15673'))==3: r.append(n)
print(19,max(r))
