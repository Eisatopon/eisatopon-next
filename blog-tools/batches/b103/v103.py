from fractions import Fraction as F
from collections import deque
import itertools
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for x,ex in exprs(L):
            for y,ey in exprs(R):
                yield x+y,f'({ex}+{ey})';yield x-y,f'({ex}-{ey})';yield x*y,f'({ex}×{ey})'
                if y!=0: yield x/y,f'({ex}÷{ey})'
T=[(306,[1,7,6,12,15]),(105,[5,5,4,10,15]),(3040,[2,5,5,18,19]),(301,[5,8,2,17,13]),(108,[3,6,8,13,16]),(365,[5,4,1,17,14]),(961,[3,3,4,17,14]),(239,[4,9,1,17,20]),(118,[4,8,6,18,16])]
for t,ns in T:
    best=None
    for v,e in exprs([F(x) for x in ns]):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(t,best)
# 2 dialogues
cands=[]
for n in range(2,200):
    g=n%10
    if g==0: continue
    for x in range(1,100):
        S=n*g*x
        if S<100 and S%10==g: cands.append((n,g,x,S))
ev=sorted(set(c[0] for c in cands if c[0]%2==0)); od=sorted(set(c[0] for c in cands if c[0]%2==1))
print('2 even n',ev,'odd n',od, [c for c in cands])
# 8 circle
start=(1,)*6+(0,)*7
def step(a): return tuple(1 if a[i]==a[(i+1)%13] else 0 for i in range(13))
seen=set();a=start;ok=False
for perm in set(itertools.permutations(start)):
    a=perm;s=set()
    while a not in s:
        s.add(a)
        if all(a): ok=True
        a=step(a)
print('8 all ones reachable',ok)
# 7 hydra mod 3
print('7',[d%3 for d in (24-15,2-17,14-20,17-5)],100%3,[h%3 for h in (15,17,20,5)])
# 13 pouring BFS
def pour(caps,init,goal):
    q=deque([init]);prev={init:None}
    while q:
        s=q.popleft()
        if goal(s):
            path=[];x=s
            while x: path.append(x);x=prev[x]
            return path[::-1]
        for i in range(len(caps)):
            for j in range(len(caps)):
                if i!=j and s[i]>0 and s[j]<caps[j]:
                    m=min(s[i],caps[j]-s[j]);t=list(s);t[i]-=m;t[j]+=m;t=tuple(t)
                    if t not in prev: prev[t]=s;q.append(t)
p1=pour((16,11,7),(16,0,0),lambda s:sorted(s)==[0,8,8]);print('13.1',len(p1)-1,p1)
p2=pour((24,13,11,5),(24,0,0,0),lambda s:sorted(s)==[0,8,8,8]);print('13.2',len(p2)-1 if p2 else None,p2)
p3=pour((100,100,40,70),(100,100,0,0),lambda s:s[2]==30 and s[3]==30);print('13.3',len(p3)-1 if p3 else None,p3)
