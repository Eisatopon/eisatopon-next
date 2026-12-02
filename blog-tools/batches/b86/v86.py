G=["8........","..36.....",".7..9.2..",".5...7...","....457..","...1...3.","..1....68","..85...1.",".9....4.."]
g=[[int(c) if c!='.' else 0 for c in r] for r in G]
sols=[]
def ok(r,c,v):
    if v in g[r]: return False
    if any(g[i][c]==v for i in range(9)): return False
    br,bc=r//3*3,c//3*3
    return all(g[i][j]!=v for i in range(br,br+3) for j in range(bc,bc+3))
def solve():
    for r in range(9):
        for c in range(9):
            if g[r][c]==0:
                for v in range(1,10):
                    if ok(r,c,v):
                        g[r][c]=v;solve();g[r][c]=0
                        if len(sols)>1: return
                return
    sols.append([row[:] for row in g])
solve();print('8 solutions',len(sols));print('\n'.join(''.join(map(str,r)) for r in sols[0]))
# 9 BFS
from collections import deque
for rule in ('a-1 div 3','a div 3'):
    seen={1};q=deque([1]);found=False
    while q:
        a=q.popleft()
        nxt=[2*a+1]
        if rule=='a-1 div 3' and (a-1)%3==0: nxt.append((a-1)//3)
        if rule=='a div 3' and a%3==0: nxt.append(F:=None) if False else None
        for b in nxt:
            if b is not None and 0<b<10**6 and b not in seen: seen.add(b);q.append(b)
    print('9',rule,8 in seen,sorted(seen)[:15])
# 10
print('10',[(x,y,z) for x in range(1,15) for y in range(1,15) for z in range(1,15) if x+y*z==11 and y+x*z==14])
# 17
from math import comb
res=[]
for n in range(3,20):
    m=n-2
    for k in range(0,n):
        for d in (0,1):
            if k<d or k-d>m: continue
            if comb(m,2)+2*k-d==23: res.append((n,k,d))
print('17',res)
# 4
t=62;print('4',((40-0.8*t)**2+(50-0.6*t)**2)**.5)
# 19
a=[1,7,23,55,109,191]
import numpy as np
c=np.polyfit(range(1,7),a,3);print('19',c,np.polyval(c,7))
print('15',[n**3+n for n in range(1,6)])
