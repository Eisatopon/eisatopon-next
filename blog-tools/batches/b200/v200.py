import itertools,random,math
from fractions import Fraction as F
outs=list(itertools.product(range(1,7),repeat=4))
sums=[{a+b for a,b in itertools.combinations(o,2)} for o in outs]
best=max(((sum(1 for s in sums if s&set(c)),c) for c in itertools.combinations(range(2,13),4)))
ties=[c for c in itertools.combinations(range(2,13),4) if sum(1 for s in sums if s&set(c))==best[0]]
print('0',best,F(best[0],1296),float(F(best[0],1296)),ties)
# 1 sisters simulation
random.seed(2); bs=bn=gs=gn=0
for _ in range(200000):
    n=random.randint(1,6); kids=[random.randint(0,1) for _ in range(n)]; g=sum(kids)
    for k in kids:
        if k: gs+=g-1; gn+=1
        else: bs+=g; bn+=1
print('1 boys',bs/bn,'girls',gs/gn)
# 3 glove: relative to water symmetric; glove drifts 1 mile in 30 min
print('3',F(1)/F(1,2))
# 5 cubes
c1={0,1,2,3,4,5}; c2={0,1,2,6,7,8}
def has(c,d): return d in c or (d in (6,9) and (6 in c or 9 in c))
ok=all(any(has(a,int(f'{n:02d}'[0])) and has(b,int(f'{n:02d}'[1])) for a,b in ((c1,c2),(c2,c1))) for n in range(1,32))
print('5',ok)
# 6 shark: man circles at r<R/4 to get opposite, then runs straight R-r; shark goes pi R at 4v
R=1; r=0.249; print('6 man',R-r,'shark',math.pi*R/4)
# 7 coconuts: man takes 1/5 of pile, monkey 1; morning remainder ≡1 mod 5
def ok7(N):
    x=F(N)
    for _ in range(5):
        if x%5: return False
        x=x*4/5-1
        if x<0: return False
    return x%5==1
print('7',[N for N in range(1,20000) if ok7(N)][:4])
# 8 ant: numerical minimization over three points
A=complex(0,0); B=complex(1,0); u=complex(math.cos(math.radians(15)),math.sin(math.radians(15)))
def L(t1,s,t2): P1=u*t1; Q=complex(s,0); P2=u*t2; return abs(B-P1)+abs(P1-Q)+abs(Q-P2)
best8=min(L(a/200,b/200,c/200) for a in range(201) for b in range(201) for c in range(201))
print('8',best8,math.sqrt(2)/2)
print('9',F(6)*F(5)/F(3,2))
# 10 agents
s=lambda i:(i+1)%9
roots=[p for p in itertools.permutations(range(9)) if all(p[p[i]]==s(i) for i in range(9))]
print('10 roots',len(roots), [i+1 for i in range(9) if roots[0][i]==6])
print('11',F(5)*F(5,4)/6)
# 12 painted cube: faces pairs 0-1,2-3,4-5 opposite; edges between adjacent faces (non-opposite)
faces=range(6); opp=lambda f:f^1
edges=[(a,b) for a in faces for b in faces if a<b and b!=opp(a)]
res={}
for col in set(itertools.permutations('RRGGBB')):
    k=sum(col[a]!=col[b] for a,b in edges)
    samepairs=sum(col[2*i]==col[2*i+1] for i in range(3))
    res.setdefault(k,set()).add(samepairs)
print('12',res)
print('14',3*math.sqrt(3))
for n in range(1,9):
    for m in range(1,9):
        cnt=sum(1 for i in range(n) for j in range(m) if any(i< (m and t*n)<i+1 and j< t*m <j+1 for t in [k/10000 for k in range(1,10000)]) ) if False else None
def diag(n,m):
    cells=set()
    for k in range(1,200000):
        t=k/200000; x=t*m; y=t*n
        cells.add((int(x),int(y)))
    return len({c for c in cells if c[0]<m and c[1]<n})
print('15',diag(3,5),[(n,m,diag(n,m)==n+m-math.gcd(n,m)) for n,m in [(2,4),(3,6),(4,6),(5,7)]])
print('16',(11/12)**40)
print('17',[(f,a) for f in range(1,500) for a in range(1,500) if f-a==-2 and (f*1.06)-a==7 and f*6%100==0])
print('18',[(s_,k,s_*k) for s_ in range(1,200) for k in range(1,200) if s_*k==12*s_+10*k+1 and 12*s_+10*k<1000])
v=20/3.6; w=4/3.6; t=100/w; print('19',t,(v-w)*t)
