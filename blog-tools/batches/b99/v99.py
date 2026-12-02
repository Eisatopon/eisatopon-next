import itertools, random
from fractions import Fraction as F
import networkx as nx
E={'A':'BCFG','B':'ACEFH','C':'ABE','E':'BCF','F':'ABEH','G':'AH','H':'BFG'}
G=nx.Graph([(a,b) for a in E for b in E[a]])
print('sym',all(a in E[b] for a in E for b in E[a]))
def is_interval(H):
    if not nx.is_chordal(H): return False
    cl=[frozenset(c) for c in nx.find_cliques(H)]
    for perm in itertools.permutations(cl):
        # consecutive property for each vertex
        good=True
        for v in H:
            idx=[i for i,c in enumerate(perm) if v in c]
            if idx[-1]-idx[0]+1!=len(idx): good=False;break
        if good: return True
    return False
print('whole',is_interval(G))
for v in G: 
    H=G.copy();H.remove_node(v);print('remove',v,is_interval(H))
# pyrgoni brute force
def paths(m,n):
    cnt=0
    def dfs(r,c,seen):
        nonlocal cnt
        if (r,c)==(m-1,n-1): cnt+=1;return
        for dr,dc in((1,0),(0,1),(0,-1)):
            rr,cc=r+dr,c+dc
            if 0<=rr<m and 0<=cc<n and (rr,cc) not in seen:
                seen.add((rr,cc));dfs(rr,cc,seen);seen.remove((rr,cc))
    dfs(0,0,{(0,0)});return cnt
print('pyrg',[(m,n,paths(m,n),n**(m-1)) for m in range(1,5) for n in range(1,5)])
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for x,ex in exprs(L):
            for y,ey in exprs(R):
                yield x+y,f'({ex}+{ey})';yield x-y,f'({ex}-{ey})';yield x*y,f'({ex}×{ey})'
                if y!=0: yield x/y,f'({ex}÷{ey})'
for t,ns in [(122,[8,6,6,10,13]),(600,[8,6,4,13,12])]:
    best=None
    for v,e in exprs([F(x) for x in ns]):
        if v==t and (best is None or len(e)<len(best)): best=e
    print(t,best)
# spaghetti sim N=4
N=4;tot=0;R=100000
for _ in range(R):
    ends=list(range(2*N));random.shuffle(ends)
    # random perfect matching of ends; strands: ends 2i,2i+1 same noodle; count cycles
    match={}
    for i in range(0,2*N,2): match[ends[i]]=ends[i+1];match[ends[i+1]]=ends[i]
    seen=set();cyc=0
    for s in range(2*N):
        if s in seen: continue
        cyc+=1;x=s
        while x not in seen:
            seen.add(x);y=x^1;seen.add(y);x=match[y]
    tot+=cyc
print('spag',tot/R,float(sum(F(1,2*k-1) for k in range(1,N+1))))
# sequences
a=[1,1,1];[a.append(a[-1]+a[-2]+a[-3]) for _ in range(7)];print('trib',a)
x=16;s=[x]
for _ in range(9): x+=sum(map(int,str(x)));s.append(x)
print('digsum',s)
