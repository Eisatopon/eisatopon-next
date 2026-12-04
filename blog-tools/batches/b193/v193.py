import itertools,random
from fractions import Fraction as F
# 0 LOVE x IS = BLIND ; LOVE*S 5 digits, LOVE*I 4 digits
sols=[]
for L,O,V,E,I,S,B,N,D in itertools.permutations(range(10),9):
    if 0 in (L,I,B): continue
    love=1000*L+100*O+10*V+E; p1=love*S; p2=love*I
    if not(10000<=p1<100000 and 1000<=p2<10000): continue
    if love*(10*I+S)==10000*B+1000*L+100*I+10*N+D: sols.append((love,10*I+S,love*(10*I+S),p1,p2))
print('0',sols)
# 3 thieves
rem=F(1); sh=[]
for k in range(1,101): s=rem*F(k,100); sh.append(s); rem-=s
mx=max(range(100),key=lambda i:sh[i]); mn=min(range(100),key=lambda i:sh[i])
print('3 max',mx+1,'min',mn+1, float(sh[mn]))
# 4 PG(2,5)
q=5
pts=set()
for v in itertools.product(range(q),repeat=3):
    if any(v):
        # normalize
        i=next(j for j in range(3) if v[j]); inv=pow(v[i],q-2,q); pts.add(tuple(x*inv%q for x in v))
pts=sorted(pts); lines=pts  # dual
inc=lambda p,l: sum(a*b for a,b in zip(p,l))%q==0
routes=[[p for p in pts if inc(p,l)] for l in lines]
assert len(pts)==31 and all(len(r)==6 for r in routes)
assert all(sum(p in r for r in routes)==6 for p in pts)
assert all(sum(a in r and b in r for r in routes)==1 for a,b in itertools.combinations(pts,2))
print('4 ok 31 stops 31 buses; bound 1+6*5=31')
# 5 Langford
s=[''.join(p) for p in set(itertools.permutations('11223344')) if all(abs(p.index(d)-(7-p[::-1].index(d)))==int(d)+1 for d in '1234')]
print('5',sorted(s))
# 6 cookies: BFS bounded
from collections import deque
seen={(9,14)}; q_=deque([(9,14)]); eq=False
while q_:
    a,b=q_.popleft()
    if a==b: eq=True;break
    for na,nb in [(a-1,b+2),(a+2,b-1),(a-2,b+1),(a+1,b-2)]:
        if na>=0 and nb>=0 and na+nb<60 and (na,nb) not in seen: seen.add((na,nb)); q_.append((na,nb))
print('6 equal reachable?',eq, 'diff mod3', (9-14)%3)
# 7 extinction prob iteration
p=0
for _ in range(200000): p=0.5+0.5*p*p
print('7',p)
# 8 weights: 3 pairs, find heavy in each with 2 weighings; brute adaptive
worlds=list(itertools.product([0,1],repeat=3))  # which of pair (x0,x1) is heavy
items=[(c,i) for c in range(3) for i in range(2)]
def w(world,it): return 2 if world[it[0]]==it[1] else 1
def weighings():
    for r in range(1,4):
        for left in itertools.combinations(items,r):
            rest=[x for x in items if x not in left]
            for right in itertools.combinations(rest,r): yield left,right
WS=list(weighings())
def outcome(world,wt): l=sum(w(world,x) for x in wt[0]); r=sum(w(world,x) for x in wt[1]); return (l>r)-(l<r)
def solvable(ws,k):
    if len(ws)<=1: return True
    if k==0: return False
    for wt in WS:
        parts={}
        for x in ws: parts.setdefault(outcome(x,wt),[]).append(x)
        if all(solvable(v,k-1) for v in parts.values()): return True
    return False
print('8 one weighing?',solvable(worlds,1),'two?',solvable(worlds,2))
# 9 hats exact via recursion: probability last gets own, first takes random non-own among n
def prob(n):
    # standard: with first choosing uniformly among all n, P=1/2 (n>=2). Condition first != own: compute by simulation-free recursion
    # P(n) where first picks hat j uniformly from {2..n}: if j==n -> 0; else game continues: equivalent to problem with person j as "displaced", outcome 1/2 conditional? compute exactly via DP f(m)= prob last gets own when displaced person faces m remaining hats including first's own
    f={}
    # f(m): m hats left, including the original 1st's hat and the last's hat, displaced person picks uniformly among m
    f[2]=F(1,2)
    for m in range(3,n+1): f[m]=F(1,m)*1+F(1,m)*0+F(m-2,m)*f[m-1]
    # first picks among n-1 hats (not own): hat of last ->0 ; hat of person j -> displaced j later faces some m
    return sum(F(1,n-1)*(0 if j==n else f[n-j+1]) for j in range(2,n+1))
print('9',prob(100)); assert prob(100)==F(49,99)
# 11 seven seg rotation
rot={'0':'0','1':'1','2':'2','5':'5','6':'9','8':'8','9':'6'}
c=[n for n in range(0,2025) if all(d in rot for d in str(n)) and ''.join(rot[d] for d in reversed(str(n)))==str(n)]
print('11',len(c),c[:20])
# 13 ages
s=[(M,4*M+2,8*M-21) for M in range(1,50) if (8*M-21)+15==7*M]; print('13',s)
# 14 dodecagon area check
import math
print('14 area',3*(2+math.sqrt(3)), 12*math.sqrt(3)/4+6)
# 15
s=[(a,b,c,d,e) for a,b,c,d,e in itertools.permutations(range(10),5) if a and d and (100*a+10*b+c)*(10*d+e)==7632]
print('15',s)
# 16
T=lambda n:n*(n+1)//2
assert all(T(n)**2-T(n-1)**2==n**3 for n in range(1,1000)); print('16 ok')
# 18
print('18',[(R,G,D) for D in range(1,60) for G in range(1,60) for R in [2*G] if G-4==2*(D-4) and R+10==2*(D+10)])
# 2 bicycle: alternating 1-mile segments, d=10, w=4, b=12
d=10;w=F(4);b=F(12)
tA=sum((1/b if k%2==0 else 1/w) for k in range(d)); tB=sum((1/w if k%2==0 else 1/b) for k in range(d))
print('2',tA,tB,d/w); assert tA==tB<d/w
# 15 with all nine digits distinct
print('15 all distinct',[s for s in [(1,0,6,7,2),(1,5,9,4,8),(3,1,8,2,4)] if len(set(s)|{7,6,3,2})==9])
