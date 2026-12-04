import itertools, math, functools
from fractions import Fraction as F
exec(open('/dev/stdin').read()) if False else None
# four 4s search (same as before, with .4 and .4bar)
def isq(v):
    if v<0: return None
    n,d=v.numerator,v.denominator;a,b=math.isqrt(n),math.isqrt(d)
    return F(a,b) if a*a==n and b*b==d else None
def unary(v,s):
    out={v:s}
    for _ in range(2):
        for vv,ss in list(out.items()):
            if vv>=0 and vv.denominator==1 and vv<=8: out.setdefault(F(math.factorial(int(vv))),f'({ss})!')
            r=isq(vv)
            if r is not None: out.setdefault(r,f'√({ss})')
    return out
@functools.lru_cache(None)
def E(k):
    res={}
    base={1:[(F(4),'4'),(F(2,5),'.4')],2:[(F(44),'44'),(F(22,5),'4.4')],3:[(F(444),'444')]}
    for v,s in base.get(k,[]):
        for vv,ss in unary(v,s).items(): res.setdefault(vv,ss)
    for i in range(1,k):
        for a,sa in E(i).items():
            for b,sb in E(k-i).items():
                cand=[(a+b,f'{sa}+{sb}'),(a-b,f'{sa}-({sb})'),(a*b,f'({sa})·({sb})')]
                if b: cand.append((a/b,f'({sa})/({sb})'))
                if b.denominator==1 and abs(b)<=6 and a!=0 and abs(a)<100: cand.append((a**int(b),f'({sa})^({sb})'))
                for v,s in cand:
                    if abs(v)<20000 and v.denominator<1000 and v not in res:
                        for vv,ss in unary(v,s).items():
                            if abs(vv)<20000: res.setdefault(vv,ss)
    return res
e=E(4)
for t in (180,181): print(t,e.get(F(t)))
print(0,2**4)
for N in range(150,251):
    reps=[(a,b) for a in range(1,16) for b in range(a,16) if a*a+b*b==N]
    if len(reps)>=2: print(1,N,reps)
print(2,F(math.comb(5,2)*math.comb(10,2),math.comb(15,4)))
w=27*F(4,5);h=27*F(3,5);print(3,w,h,(h-w/2)/2)
print(5,[(a,b) for a in range(1,44) for b in range(a,44) if a*a+b*b==1865])
for t in range(1,30):
    v=65-5*t
    if v>0: print(6,t,v,10*t+2*v+20)
x=F(3);print(7,(12-x)/(12-2*x),F(4)/(12-2*x))
# 8 suitcases
owners='ΑΜΕ'
for lab in itertools.permutations(owners):  # lab[i]=label on owner i's case
    if any(lab[i]==owners[i] for i in range(3)): continue
    for opened in range(3):
        L=lab[opened]
        # Andreas sees label L and socks: possible owners consistent among all derangements
        poss=set()
        for lab2 in itertools.permutations(owners):
            if any(lab2[i]==owners[i] for i in range(3)): continue
            for o in range(3):
                if lab2[o]==L and owners[o]!='Ε': poss.add(owners[o])
        if owners[opened]=='Α' and poss=={'Α'}: print(8,'labels',dict(zip(owners,lab)),'opened label',L)
# 9 tunnel
H=[1,6,11,14,16,21,26,31,36,41,44,46,51,56];J=[2,7,12,17,22,24,27,32,37,42,47,52,54,57]
def occ(dep,t): return any((t-d)%60<3 for d in dep)
empty=[];both=[]
for i in range(600):
    t=i/10
    a=occ(H,t);b=occ(J,t)
    if not a and not b: empty.append(t)
    if a and b: both.append(t)
def runs(ts):
    r=[];s=None;p=None
    for t in ts:
        if s is None: s=t
        elif abs(t-p-0.1)>1e-9: r.append((s,round(p+0.1,1)));s=t
        p=t
    if s is not None: r.append((s,round(p+0.1,1)))
    return r
print(9,'empty',runs(empty));print(9,'both',runs(both))
# 10 josephus
def jos(n,k):
    p=list(range(1,n+1));i=0;out=[]
    while p:
        i=(i+k-1)%len(p);out.append(p.pop(i))
    return out
print(10,jos(41,3)[-2:],jos(41,2)[-1])
print(13,[m for m in range(0,33) if 54-m==2*(32-m)],22+31)
print(16,F(2)*F(2,3)-1,F(9,2)*F(2,3)-3)
print(19,math.hypot(30,5*8))
# 18 knight tour Warnsdorff
def tour():
    N=8;vis=[[0]*N for _ in range(N)];r,c=0,0;path=[(0,0)];vis[0][0]=1
    mv=[(1,2),(2,1),(2,-1),(1,-2),(-1,-2),(-2,-1),(-2,1),(-1,2)]
    def deg(r,c): return sum(1 for dr,dc in mv if 0<=r+dr<N and 0<=c+dc<N and not vis[r+dr][c+dc])
    for _ in range(63):
        opts=[(deg(r+dr,c+dc),r+dr,c+dc) for dr,dc in mv if 0<=r+dr<N and 0<=c+dc<N and not vis[r+dr][c+dc]]
        if not opts: return None
        _,r,c=min(opts);vis[r][c]=1;path.append((r,c))
    return path
p=tour();print(18,len(p),len(set(p)),' '.join('abcdefgh'[c]+str(r+1) for r,c in p))
