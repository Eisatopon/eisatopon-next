import itertools,random,math
from fractions import Fraction as F
# 0.1  B=2A using digits 2..9 twice
# smarter: mod 9 argument + brute via permutations of A's multiset
from collections import Counter
full=Counter('2233445566778899'); found=[]
def rec(pref,c):
    if len(pref)==8:
        A=int(pref);B=2*A
        if Counter(str(A)+str(B))==full: found.append(A)
        return
    for d in c:
        if c[d]>0:
            c[d]-=1; rec(pref+d,c); c[d]+=1
rec('',Counter(full)); print('0.1 found',found[:3],len(found))
# 0.2
n=5*7**34; s=str(n); print('0.2 len',len(s),max(Counter(s).values()))
# 1 chessboard xor
def enc(board): 
    x=0
    for i,b in enumerate(board):
        if b: x^=i
    return x
ok=all(True for _ in [0])
for t in range(20000):
    b=[random.random()<0.5 for _ in range(64)]; tgt=random.randrange(64)
    f=enc(b)^tgt; b[f]=not b[f]
    ok&= enc(b)==tgt
print('1 xor',ok)
# 2 bootstrap n=4,5 with k<n
def closure(S,n):
    S=set(S);ch=True
    while ch:
        ch=False
        for x in range(n):
            for y in range(n):
                if (x,y) not in S and sum((x+dx,y+dy) in S for dx,dy in((1,0),(-1,0),(0,1),(0,-1)))>=2: S.add((x,y));ch=True
    return len(S)
for n in (3,4,5):
    cells=[(x,y) for x in range(n) for y in range(n)]
    print('2 n',n,'k=n-1 full?',any(closure(c,n)==n*n for c in itertools.combinations(cells,n-1)),'k=n full?',any(closure(c,n)==n*n for c in itertools.combinations(cells,n)))
# 3 dictator: minimal votes needed, product sizes = 2e7
from functools import lru_cache
@lru_cache(None)
def best(N):
    r=N//2+1
    for d in range(2,int(N**0.5)+1):
        if N%d==0:
            r=min(r,best(d)*best(N//d))
    return r
b=best(20000000);print('3 min votes',b,b/2e7)
# 5 alien BFS: (D,C,M)
moves=[(-1,1,1),(2,-1,1),(3,1,-1)]
start=(0,1,0);seen={start};fr=[start];L=40
while fr:
    nf=[]
    for s in fr:
        for m in moves:
            for sg in(1,-1):
                t=tuple(a+sg*b for a,b in zip(s,m))
                if min(t)>=0 and max(t)<=L and t not in seen: seen.add(t);nf.append(t)
    fr=nf
print('5 mice only',[t for t in seen if t[0]==0 and t[1]==0][:5],'dogs only',[t for t in seen if t[1]==0 and t[2]==0][:5],'cats only',[t for t in seen if t[0]==0 and t[2]==0][:5])
# 6
c=F(90,100)/(1+F(1,8));print('6 contents',c)
# 7,12 targets: search with + - * / all numbers
def exprs(nums):
    if len(nums)==1: yield nums[0],str(nums[0]);return
    for i in range(1,2**len(nums)-1):
        L=[nums[j] for j in range(len(nums)) if i>>j&1];R=[nums[j] for j in range(len(nums)) if not i>>j&1]
        for a,ea in exprs(L):
            for b,eb in exprs(R):
                yield a+b,f'({ea}+{eb})';yield a-b,f'({ea}-{eb})';yield a*b,f'({ea}×{eb})'
                if b!=0: yield a/b,f'({ea}÷{eb})'
def find(nums,t,allused=True):
    for v,e in exprs([F(x) for x in nums]):
        if v==t: return e
print('7',find([7,2,3,18,17],168)); print('12',find([9,3,3,18,12],297))
for t in range(1,7): print('10',t,find([x for x in range(1,7) if x!=t],t))
# 16 ladders
lo,hi=0.1,1.99
for _ in range(100):
    w=(lo+hi)/2; h=1/math.sqrt(4-w*w)+1/math.sqrt(9-w*w)
    # 1/h1+1/h2=1/1 where h1=sqrt(4-w2)... crossing height = h1h2/(h1+h2)
    h1=math.sqrt(4-w*w);h2=math.sqrt(9-w*w); x=h1*h2/(h1+h2)
    if x>1: lo=w
    else: hi=w
print('16 width',w)
# 17
print('17',math.comb(8,3))
# 18 degrees
E=[('TL','TR'),('TL','BL'),('TL','BM'),('TR','BM'),('TR','BR'),('BL','BM'),('BM','BR')]+[('TL','O')]*2+[('TR','O')]*2+[('BL','O')]*2+[('BM','O')]+[('BR','O')]*2
from collections import Counter as C2
deg=C2();[deg.update(e) for e in E];print('18',len(E),dict(deg))
# 19
print('19',[n for n in range(101,200) if n%10==9 and n%9==7])
# 9 hats
ok=True
for t in range(3000):
    h=[random.randrange(4) for _ in range(88)];S=sum(h)
    g=[( (i%4) - (S-h[i]) )%4 for i in range(88)]
    ok&= sum(g[i]==h[i] for i in range(88))>=22
print('9',ok)
# 15 construction check
import cmath
def inter(p1,p2,p3,p4):
    d=(p2-p1); e=(p4-p3); den=(d.conjugate()*e).imag
    t=((p3-p1).conjugate()*e).imag/den; return p1+t*d
def circ_line(c,r,p,q):
    d=(q-p)/abs(q-p); f=p-c; b=(f.conjugate()*d).real; cc=abs(f)**2-r*r; s=math.sqrt(b*b-cc)
    return [p+(-b+s)*d,p+(-b-s)*d]
okc=True
for _ in range(500):
    c=complex(random.uniform(-3,3),random.uniform(-3,3)); a=random.uniform(1,3); rot=cmath.exp(1j*random.uniform(0,6.3))
    V=[c+rot*a*z for z in (-1-1j,1-1j,1+1j,-1+1j)]  # square, sides V0V1,V1V2,V2V3,V3V0
    pts=[V[i]+random.uniform(.05,.95)*(V[(i+1)%4]-V[i]) for i in range(4)]
    A,B,Cc,D=pts  # A on side01,B side12 -> vertex V1 sees AB at 90
    cen=sum(pts)/4  # interior reference
    def mid_inner(P,Q):
        m=(P+Q)/2; r=abs(P-Q)/2; n=(Q-P)*1j/abs(Q-P)
        c1,c2=m+r*n,m-r*n
        return c1 if abs(c1-cen)<abs(c2-cen) else c2, m, r
    M,m1,r1=mid_inner(A,B); N,m2,r2=mid_inner(Cc,D)
    T=max(circ_line(m1,r1,M,N),key=lambda z:abs(z-M))
    S=max(circ_line(m2,r2,M,N),key=lambda z:abs(z-N))
    P=inter(T,A,S,D); Q=inter(T,B,S,Cc)
    sq=[T,Q,S,P]
    target=set(round(z.real,6)+1j*round(z.imag,6) for z in V)
    okc&= all(min(abs(z-v) for v in V)<1e-6 for z in sq)
print('15 construction',okc)
