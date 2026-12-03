import math, random, itertools
from fractions import Fraction as F
# 0: player picks 1 of 10, host removes 7 stay-balls from other 9, player picks 1 of remaining 2 others
print('0',F(9,10)*F(1,2))
random.seed(0);n=200000;e=0
for _ in range(n):
    bad=random.randrange(10);pick=random.randrange(10)
    others=[i for i in range(10) if i!=pick]
    stays=[i for i in others if i!=bad];random.shuffle(stays)
    remaining=[i for i in others if i==bad]+stays[:2-(1 if bad!=pick else 0)]
    remaining=remaining[:2] if bad!=pick else stays[:2]
    e+= random.choice(remaining)==bad
print('0 sim',e/n)
# 1
print('1.1 time at 15 for 1km (min)',60/15,'allowed',2/30*60)
# 8 bishop path visits all white squares iff gcd(m-1,n-1)==1 ?
def path(m,n):
    r,c,dr,dc=0,0,1,1;vis={(0,0)}
    if m==1 or n==1: return vis
    while True:
        nr,nc=r+dr,c+dc
        if not 0<=nr<m: dr=-dr;nr=r+dr
        if not 0<=nc<n: dc=-dc;nc=c+dc
        r,c=nr,nc;vis.add((r,c))
        if (r,c) in ((0,0),(0,n-1),(m-1,0),(m-1,n-1)): return vis
ok=True
for m in range(2,25):
    for n in range(2,25):
        white={(i,j) for i in range(m) for j in range(n) if (i+j)%2==0}
        allw=white<=path(m,n)
        if allw!=(math.gcd(m-1,n-1)==1): ok=False;print('mismatch',m,n)
print('8 rule gcd(m-1,n-1)=1',ok)
# 10 squares: 4x4 grid unit + two small squares side 1 centered at (2,1) and (2,3) (x from left, y from top)
segsH=[];segsV=[]
for i in range(5): segsH.append((F(i),F(0),F(4)));segsV.append((F(i),F(0),F(4)))
for cx,cy in ((2,1),(2,3)):
    h=F(1,2)
    segsH+= [(cy-h,cx-h,cx+h),(cy+h,cx-h,cx+h)]
    segsV+= [(cx-h,cy-h,cy+h),(cx+h,cy-h,cy+h)]
def covH(y,x1,x2): return any(yy==y and a<=x1 and x2<=b for yy,a,b in segsH)
def covV(x,y1,y2): return any(xx==x and a<=y1 and y2<=b for xx,a,b in segsV)
xs=sorted({s[0] for s in segsV}|{s[1] for s in segsH}|{s[2] for s in segsH})
ys=sorted({s[0] for s in segsH}|{s[1] for s in segsV}|{s[2] for s in segsV})
cnt=0
for x1 in xs:
    for y1 in ys:
        for x2 in xs:
            s=x2-x1
            if s<=0: continue
            y2=y1+s
            if covH(y1,x1,x2) and covH(y2,x1,x2) and covV(x1,y1,y2) and covV(x2,y1,y2): cnt+=1
print('10 squares',cnt)
# 13
p=1-sum(F(1,k) for k in range(26,51));print('13',float(p),'naive',0.5**50)
# 14 tower: points on line at x=0,100,210; tan angles: d_i = h/tan(a)
import sympy as sp
h,p_,x0=sp.symbols('h p x0',real=True)
eqs=[p_**2+(0-x0)**2-(h*sp.sqrt(3))**2, p_**2+(100-x0)**2-(h/sp.sqrt(3))**2, p_**2+(210-x0)**2-h**2]
sols=sp.solve(eqs,[h,p_,x0],dict=True)
print('14',[ {k:sp.nsimplify(v) for k,v in s.items()} for s in sols], [float(s[h]) for s in sols])
# 15 bootstrap: diagonal n infects all; n-1 impossible by perimeter (check small n brute)
def spread(n,S):
    S=set(S);ch=True
    while ch:
        ch=False
        for i in range(n):
            for j in range(n):
                if (i,j) in S: continue
                if sum((a,b) in S for a,b in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)))>=2: S.add((i,j));ch=True
    return len(S)==n*n
for n in range(2,6):
    cells=[(i,j) for i in range(n) for j in range(n)]
    mn=next(k for k in range(1,n*n+1) if any(spread(n,c) for c in itertools.combinations(cells,k)))
    print('15 n',n,'min',mn)
# 16
print('16.1 x',4-2)
wins=[]
ranks=list(range(1,14))+[1]  # A..K,A
W=[set(ranks[i:i+5]) for i in range(10)]
best=min(k for k in range(1,14) if any(all(set(c)&w for w in W) for c in itertools.combinations(range(1,14),k)))
print('16.2 min ranks',best,'cards',4*best,[c for c in itertools.combinations(range(1,14),best) if all(set(c)&w for w in W)])
print('16.3',all((n**3-n)%6==0 for n in range(1,1000)))
# 18 roulette
print('18 no spin',F(1,4),'spin',F(2,6))
# 19
print('19',math.factorial(9)//(math.factorial(4)*2*6),12*11*10,math.comb(12,3))
D=[1,0]
for n in range(2,13): D.append((n-1)*(D[-1]+D[-2]))
print('19 D12',D[12])
