import itertools, math, random
from fractions import Fraction as F
# #0
s=''.join(str(n)*n for n in range(1,200)); print('#0',s[4500],s[4051],int(s[4500])+int(s[4051]))
# #1
C=F(44000)/(F(11,10)*F(2,5)); rev=44000+F(6,5)*F(3,5)*C
print('#1 cost',C,'rev',rev,'profit%',(rev-C)/C*100,'α',C<90000,'β',rev<110000,'γ',(F(1,5)*C-(rev-C))==5000)
# #2 parity strategy, random order of speakers
ok=True
for _ in range(2000):
    h=[random.randint(0,1) for _ in range(100)]; order=random.sample(range(100),100)
    first=order[0]; ann=sum(h[i] for i in range(100) if i!=first)%2; correct=0; said={}
    said[first]=ann; correct+= (ann==h[first])
    for p in order[1:]:
        seen=sum(h[i] for i in range(100) if i!=p and i!=first and i not in said)
        known=sum(said[i] for i in said if i!=first)
        g=(ann-seen-known)%2; said[p]=g; correct+=(g==h[p]); 
        if g!=h[p]: ok=False
print('#2 others always right',ok)
# #3 every prime p !=2,5 divides some 77...7
def k7(p):
    r=0
    for k in range(1,10*p):
        r=(r*10+7)%p
        if r==0: return k
print('#3',[(p,k7(p)) for p in [3,7,11,13,17,19,23,29,31,37,41,43,97,101]], all(k7(p) for p in range(3,3000) if all(p%q for q in range(2,int(p**.5)+1)) and p!=5))
for n,p in [(777777,13),(7777777777777777,17),(777777777777777777,19),(7777777777777777777777,23),(7777777777777777777777777777,29)]: assert n%p==0
# #4
x=F(5)
for i in range(848): x = 1/x if i%2==0 else 1-x
print('#4',x)
# #7 strategy simulation (continuous)
d1=F(1000,5); d2=F(1000,3); print('#7',1000-(1000-d1-d2))
# #8 Hamming
def answers(n):
    d=[(n>>i)&1 for i in range(4)]
    return d+[(d[0]+d[1]+d[3])%2,(d[0]+d[2]+d[3])%2,(d[1]+d[2]+d[3])%2]
words={n:answers(n) for n in range(16)}
amb=False
for n in range(16):
    for lie in range(-1,7):
        w=words[n][:]; 
        if lie>=0: w[lie]^=1
        cands=[m for m in range(16) if sum(a!=b for a,b in zip(words[m],w))<=1]
        if cands!=[n]: amb=True
print('#8 unique decoding',not amb)
# #9
mp='0125689'
def nth(n):
    ds=[]
    while n: ds.append(mp[n%7]); n//=7
    return ''.join(reversed(ds))
lst=[m for m in range(1,100) if set(str(m))<=set(mp)]
print('#9',lst[4],lst[14],nth(5),nth(15),nth(1000000))
# #10 two envelopes simulation
tot_keep=tot_sw=0
for _ in range(200000):
    a=random.choice([1,2,4,8,16]); env=[a,2*a]; c=random.randint(0,1); tot_keep+=env[c]; tot_sw+=env[1-c]
print('#10',tot_keep/200000,tot_sw/200000)
# #11 rotating room BFS over belief sets
def canon(s):  # states as 4-tuples, rotations equivalent
    return min(tuple(s[(i+r)%4] for i in range(4)) for r in range(4))
allst=set(canon(t) for t in itertools.product((0,1),repeat=4))
win=lambda s: len(set(s))==1
# action: choose pair type (adjacent or diagonal) and for each of 2 seen buttons decide new values based on what is felt? Buttons can't be felt -> only operations: press (toggle) chosen subset of the two.
acts=[('adj',(1,0)),('adj',(1,1)),('diag',(1,0)),('diag',(1,1))]
def apply(s,a):
    typ,(t1,t2)=a; out=set()
    for r in range(4):
        i,j=r,(r+1)%4 if typ=='adj' else (r+2)%4
        l=list(s); l[i]^=t1; l[j]^=t2; out.add(canon(l))
    return out
start=frozenset(s for s in allst if not win(s))
from collections import deque
seen={start:[]}; q=deque([start]); sol=None
while q:
    B=q.popleft()
    for a in acts:
        nb=set()
        for s in B: nb|={t for t in apply(s,a) if not win(t)}
        nb=frozenset(nb)
        if nb not in seen: seen[nb]=seen[B]+[a]; q.append(nb)
        if not nb: sol=seen[nb]; break
    if sol is not None: break
print('#11 guaranteed in',len(sol),'moves:',sol)
# #13 3 hats
win3=0
for h in itertools.product((0,1),repeat=3):
    g=[]
    for i in range(3):
        o=[h[j] for j in range(3) if j!=i]
        g.append(1-o[0] if o[0]==o[1] else None)
    if any(x is not None and x==h[i] for i,x in enumerate(g)) and all(x is None or x==h[i] for i,x in enumerate(g)): win3+=1
print('#13',F(win3,8))
# #14 24 game
def solve(nums):
    if len(nums)==1: return [nums[0][1]] if nums[0][0]==24 else []
    res=[]
    for i,j in itertools.permutations(range(len(nums)),2):
        a,b=nums[i],nums[j]; rest=[nums[k] for k in range(len(nums)) if k not in (i,j)]
        ops=[(a[0]+b[0],f'({a[1]}+{b[1]})'),(a[0]-b[0],f'({a[1]}-{b[1]})'),(a[0]*b[0],f'({a[1]}×{b[1]})')]
        if b[0]!=0: ops.append((a[0]/b[0],f'({a[1]}÷{b[1]})'))
        for o in ops: res+=solve(rest+[o])
    return res
print('#14',sorted(set(solve([(F(n),str(n)) for n in [2,3,10,10]])))[:6])
# #15 birthday queue
def pwin(n,N=365):
    p=F(1)
    for i in range(1,n-1): p*=F(N-i,N)
    return p*F(n-1,N)
best=max(range(2,60),key=pwin); print('#15',best,float(pwin(best)))
# #18 bridge BFS
import heapq
T={'A':1,'B':2,'Γ':5,'Δ':10}
start=(frozenset(T),0); dist={start:0}; pq=[(0,start)]
while pq:
    d,(L,side)=heapq.heappop(pq)
    if not L: print('#18',d); break
    if d>dist[(L,side)]: continue
    here=L if side==0 else frozenset(T)-L
    for k in (1,2):
        for g in itertools.combinations(here,k):
            nL=L-set(g) if side==0 else L|set(g); st=(frozenset(nL),1-side); nd=d+max(T[x] for x in g)
            if nd<dist.get(st,1e9): dist[st]=nd; heapq.heappush(pq,(nd,st))
# #19 swapped hands valid in 12h
cnt=0;co=0
for k in range(143):
    t=F(720*k,143)  # minutes after 12
    h=(t/2)%360; m=(6*t)%360
    # swapped: hour hand at m, minute at h: need t' with t'/2 ≡ m and 6t' ≡ h
    ok=any(((6*tp)%360)==h for tp in [ (m*2)+720*j for j in range(1) ])
    cnt+=ok; co+=(h==m)
# exhaustive check of condition: h_angle(t)=0.5t, m=6t. swap valid iff exists t': 0.5t'≡6t, 6t'≡0.5t (mod360) -> 6*(12t)≡0.5t mod 360*... => 143t ≡ 0 mod 720
print('#19',cnt,co,[t for t in range(0,720) if (143*t)%720==0][:3])
