import itertools, math, random
from functools import lru_cache
# 10 king a5 -> d1 on 4x5 board (files a-d, ranks 1-5)
@lru_cache(None)
def paths(x,y,k):
    if k==0: return int((x,y)==(3,0))
    return sum(paths(x+dx,y+dy,k-1) for dx in(-1,0,1) for dy in(-1,0,1) if (dx,dy)!=(0,0) and 0<=x+dx<4 and 0<=y+dy<5)
print('10',[paths(0,4,k) for k in range(1,6)])
# 14 chess: min players so that schedule can continue forever; brute DFS over states
def feasible(N,steps=60):
    # state: tuple of rest counters per player
    seen=set()
    def dfs(rest,d):
        if d==steps: return True
        key=(rest,d>20)
        free=[i for i in range(N) if rest[i]==0]
        for a,b in itertools.permutations(free,2):  # a wins, b loses
            r=[max(0,x-1) for x in rest]; r[a]=2; r[b]=4
            t=tuple(sorted(r)) 
            if (t,d) in seen: continue
            seen.add((t,d))
            if dfs(tuple(r),d+1): return True
        return False
    return dfs(tuple([0]*N),0)
for N in range(5,10): print('14',N,feasible(N))
# 9
import datetime
s=set()
for y in range(2000,2030):
    days=[datetime.date(y,1,d).weekday() for d in range(1,32)]
    if days.count(0)==5: s.add(tuple(w for w in range(7) if days.count(w)==5))
print('9',s)
# 8
n=15952
while str(n)!=str(n)[::-1]: n+=1
print('8',n,n-15951)
# 0 bowling formula check
for _ in range(5):
    R=random.uniform(1,3); d=random.uniform(.1,1.9*R)
    # P on sphere, circle of points at chord distance d from P: plane radius r
    cosang=1-d*d/(2*R*R); r=R*math.sqrt(1-cosang**2)
    h=math.sqrt(d*d-r*r); print('0',round(R,6),round(d*d/(2*h),6))
# 19
print('19',[[sum(w*i/6 for w in (1,2,3)) for i in (1,2,3)]])
