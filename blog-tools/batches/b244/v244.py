import itertools, math, random
from fractions import Fraction as F
# #0 max area quadrilateral sides 1,2,3,4 (any order), numeric optimisation over shapes
def area(order,th):
    a,b,c,d=order
    # diagonal from angle th between a and b
    p2=a*a+b*b-2*a*b*math.cos(th); p=math.sqrt(p2)
    if not (abs(c-d)<p<c+d): return None
    A1=0.5*a*b*math.sin(th); s=(p+c+d)/2; A2=math.sqrt(max(s*(s-p)*(s-c)*(s-d),0)); return A1+A2
best=max(area(o,t/2000*math.pi) or 0 for o in itertools.permutations([1,2,3,4]) for t in range(1,2000))
print('#0',best,math.sqrt(24))
# #1 locks: construction check (one lock per 6-set, keys to the other 7)
n=13; locks=list(itertools.combinations(range(n),6))
ok=True
for k in range(n+1):
    for S in random.sample(list(itertools.combinations(range(n),k)),min(300,math.comb(n,k))):
        Sset=set(S); opens=all(not Sset<=set(L) for L in locks)  # lock L opened if someone outside L present
        if opens!=(k>=7): ok=False
print('#1',len(locks),ok)
# #2 hex paths
red={(1,2),(2,1),(2,3),(2,5),(2,7)}; blue={(0,1),(0,3),(0,5),(0,7),(1,4),(1,6),(1,8)}
S,T=(1,0),(2,9)
def nb(c): r,x=c; return [(r,x-2),(r,x+2),(r-1,x-1),(r-1,x+1),(r+1,x-1),(r+1,x+1)]
def count(allowed,s,t):
    cells=allowed|{s,t}; from collections import deque
    dist={s:0};ways={s:1};q=deque([s])
    while q:
        u=q.popleft()
        for v in nb(u):
            if v in cells:
                if v not in dist: dist[v]=dist[u]+1;ways[v]=ways[u];q.append(v)
                elif dist[v]==dist[u]+1: ways[v]+=ways[u]
    return dist[t],ways[t]
r=count(red,S,T); b=count(blue,T,S); print('#2 red',r,'blue',b,'total',r[1]*b[1])
# #3
print('#3',sum(1 for p in itertools.permutations('ABCD') if p.index('D')<p.index('A')))
# #4
print('#4',15*20/(10+10))
# #5 bishops domination 9x9
N=9
def diag(c): return (c[0]-c[1],c[0]+c[1])
def count_col(col,k):
    sq=[(i,j) for i in range(N) for j in range(N) if (i+j)%2==col]
    D=set(d for s in sq for d in [('a',s[0]-s[1])]); A=set(('b',s[0]+s[1]) for s in sq)
    cnt=0
    for B in itertools.combinations(sq,k):
        d1={b[0]-b[1] for b in B}; d2={b[0]+b[1] for b in B}
        if all((s[0]-s[1]) in d1 or (s[0]+s[1]) in d2 for s in sq): cnt+=1
    return cnt
c0=[count_col(0,k) for k in range(3,6)]; c1=[count_col(1,k) for k in range(3,6)]
print('#5 col0(3..5)',c0,'col1(3..5)',c1)
# #6
N6=6*(10**58-1)//59; s=str(N6); print('#6',len(s),int(s[-1]+s[:-1])==6*N6, s[:10])
k=next(k for k in range(1,100) if any((d*(10**k-1))%59==0 and len(str(d*(10**k-1)//59))==k for d in range(1,10)))
print('#6 min digits',k)
# #7
E=sum(F(n)*F(2,6)**(n-1)*F(1,6) for n in range(1,200))/sum(F(2,6)**(n-1)*F(1,6) for n in range(1,200)); print('#7',float(E))
# #9 strategy: label first-row cells with 1,2,4,...,64 and 127; Alice flips <=4 to make XOR of heads labels = target
labels=[1,2,4,8,16,32,64,127]
others=list(range(128))  # other 120 cells get arbitrary labels 0..127 for XOR; any fixed numbering works
ok=True
for _ in range(3000):
    board=[random.randint(0,1) for _ in range(128)]; target=random.randrange(128)
    lab=labels+[ (i*37)%128 for i in range(120)]
    x=0
    for i,h in enumerate(board):
        if h: x^=lab[i]
    need=x^target
    found=None
    for r in range(5):
        for c in itertools.combinations(range(8),r):
            y=0
            for i in c: y^=labels[i]
            if y==need: found=c;break
        if found is not None: break
    if found is None: ok=False
print('#9 always ≤4 flips',ok)
# #11
g=F(8,5); b=F(3,2)*g; print('#11',g,b,9*g==2*b+6*g, 4*b-g, 6*g, (4*b-g)*6*g)
# #12 BFS 12,7,6
from collections import deque
cap=(12,7,6); st=(12,0,0); prev={st:None}; q=deque([st])
while q:
    u=q.popleft()
    if u[0]==9: break
    for i in range(3):
        for j in range(3):
            if i!=j and u[i]>0 and u[j]<cap[j]:
                m=min(u[i],cap[j]-u[j]); v=list(u); v[i]-=m; v[j]+=m; v=tuple(v)
                if v not in prev: prev[v]=u; q.append(v)
path=[];x=u
while x: path.append(x); x=prev[x]
print('#12',list(reversed(path)))
# #17 four 7s
print('#17',(7/0.7)*(7/0.7))
# #19 jealous husbands BFS
people=['A','a','B','b','C','c']  # uppercase husband, lowercase wife
def safe(group):
    for w in 'abc':
        if w in group and w.upper() not in group and any(h in group for h in 'ABC'): return False
    return True
start=(frozenset(people),0); goal=(frozenset(),1); prev={start:None}; q=deque([start])
while q:
    u=q.popleft()
    if u==goal: break
    L,side=u; here=L if side==0 else frozenset(people)-L
    for k in (1,2):
        for g in itertools.combinations(here,k):
            if not safe(set(g)): continue
            nL=L-set(g) if side==0 else L|set(g); R=frozenset(people)-nL
            if safe(nL) and safe(R):
                v=(frozenset(nL),1-side)
                if v not in prev: prev[v]=(u,g); q.append(v)
moves=[];x=goal
while prev[x]: x,g=prev[x]; moves.append(''.join(sorted(g)))
print('#19',len(moves),list(reversed(moves)))
