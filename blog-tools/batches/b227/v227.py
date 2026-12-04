import itertools, random
from collections import deque
# 0 tournament simulation
def two_heaviest(w):
    cnt=[0]; beaten={i:[] for i in range(len(w))}
    def cmp(a,b):
        cnt[0]+=1; return a if w[a]>w[b] else b
    cur=list(range(len(w)))
    while len(cur)>1:
        nxt=[]
        for i in range(0,len(cur),2):
            a,b=cur[i],cur[i+1]; win=cmp(a,b); lose=b if win==a else a
            beaten[win].append(lose); nxt.append(win)
        cur=nxt
    c=beaten[cur[0]]; s=c[0]
    for x in c[1:]: s=cmp(s,x)
    return cur[0],s,cnt[0]
ok=True
for _ in range(2000):
    w=random.sample(range(10**6),32); a,b,c=two_heaviest(w)
    srt=sorted(range(32),key=lambda i:-w[i])
    ok&= (a,b)==(srt[0],srt[1]) and c==35
print('#0',ok)
print('#1',[(a,10**6//a) for a in range(1,1001) if 10**6%a==0 and '0' not in str(a) and '0' not in str(10**6//a)])
# 3 smallest number starting with 7, n/7 = rotate
for L in range(2,40):
    for rest in [None]:
        pass
def find():
    for L in range(2,40):
        # n = 7*10^(L-1)+m, q = 10m+7, n=7q
        # 7*10^(L-1)+m = 70m+49 -> 69m = 7*10^(L-1)-49
        num=7*10**(L-1)-49
        if num%69==0:
            m=num//69
            if m<10**(L-1): return 7*10**(L-1)+m, 10*m+7
print('#3',find())
# 5 grid
fixed={(0,0):'R',(0,2):'R',(1,2):'R',(2,3):'G'}
sols=set()
for g in itertools.product('RG',repeat=16):
    M=[g[i*4:i*4+4] for i in range(4)]
    if any(M[r][c]!=v for (r,c),v in fixed.items()): continue
    if all(row.count('R')==2 for row in M) and all([M[r][c] for r in range(4)].count('R')==2 for c in range(4)):
        sols.add((M[2][1],M[3][1]))
print('#5',sols)
# 10 river
items=['K','L','W1','W2','D']  # goat cabbage wolves dog
def safe(bank):
    s=set(bank)
    if ('W1' in s or 'W2' in s) and ('K' in s or 'D' in s): return False
    if 'D' in s and 'K' in s: return False
    if 'K' in s and 'L' in s: return False
    return True
start=(frozenset(items),0); goal=(frozenset(),1)
prev={start:None}; q=deque([start])
while q:
    st=q.popleft()
    if st==goal: break
    left,side=st; here=left if side==0 else frozenset(items)-left
    for k in (0,1,2):
        for g in itertools.combinations(sorted(here),k):
            nl=left-set(g) if side==0 else left|set(g)
            unattended = nl if side==0 else frozenset(items)-nl
            if not safe(unattended): continue
            ns=(frozenset(nl),1-side)
            if ns not in prev: prev[ns]=(st,g); q.append(ns)
path=[]; s=goal
while prev[s]: s,g=prev[s]; path.append(g)
print('#10',len(path),path[::-1])
print('#11',[(C,S,T) for C,S,T in itertools.permutations(range(10),3) if C and S and 3*(100*C+10*S+T)==111*S])
# 12 princess
seq=list(range(2,17))+list(range(16,1,-1))
P=set(range(1,18))
for d in seq:
    P.discard(d); P={y for x in P for y in (x-1,x+1) if 1<=y<=17}
print('#12',len(seq),P)
print('#18',sorted({(x*x)%24 for x in range(1,200)}))
