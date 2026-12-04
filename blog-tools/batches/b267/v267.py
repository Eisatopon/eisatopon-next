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
print(4,e.get(F(182)))
def dela(n):
    g=[[0]*n for _ in range(n)];g[0][0]=1
    for i in range(n):
        for j in range(n):
            if i or j: g[i][j]=(g[i-1][j] if i else 0)+(g[i][j-1] if j else 0)+(g[i-1][j-1] if i and j else 0)
    return g[-1][-1]
print(0,dela(4),dela(8))
import datetime;print(2,datetime.date(1812,2,7).strftime('%A'))
# 3 equilateral triangles on triangular lattice with r rows
def eq(r):
    pts=[(i,j) for i in range(r) for j in range(i+1)]
    def xy(p): i,j=p;return (j-i/2, i*math.sqrt(3)/2)
    P=[xy(p) for p in pts];c=0
    for a,b,cc in itertools.combinations(P,3):
        d1=math.dist(a,b);d2=math.dist(b,cc);d3=math.dist(a,cc)
        if abs(d1-d2)<1e-9 and abs(d2-d3)<1e-9: c+=1
    return len(pts),c
print(3,eq(5),eq(10),math.comb(7,4),math.comb(12,4))
print(6,(44*100000+50000)/1800)
# 7 goat
from scipy.optimize import brentq
def lens(R,r):
    d=R
    a=r*r*math.acos((d*d+r*r-R*R)/(2*d*r))+R*R*math.acos((d*d+R*R-r*r)/(2*d*R))-0.5*math.sqrt((-d+r+R)*(d+r-R)*(d-r+R)*(d+r+R))
    return a
k=brentq(lambda x: lens(1,x)-math.pi/2,0.5,1.9);R=math.sqrt(4046.8564224/math.pi);print(7,k,R,k*R)
# 8 eggs
def maxfloors(t,e):
    if t==0 or e==0: return 0
    return maxfloors(t-1,e-1)+1+maxfloors(t-1,e)
print(8,min(t for t in range(1,30) if maxfloors(t,2)>=100))
fl=[];s=0
for k in range(14,0,-1):
    s+=k;fl.append(min(s,100))
print(8,fl)
# 9 simulate
import random
def last(f,n):
    while f+n>1:
        bag=['F']*f+['N']*n;a,b=random.sample(bag,2)
        if a==b:
            if a=='F': f-=1
            else: n-=2;f+=1
        else: f-=1
    return 'N' if n==1 else 'F'
print(9,set(last(32,17) for _ in range(200)))
print(10,5*30000/4)
print(12,'sim',sum(1 for _ in range(200000) if (lambda a,b,c: c>a if b>a else None)(*[random.random() for _ in range(3)]) is True)/sum(1 for _ in range(200000) if (lambda a,b: b>a)(*[random.random() for _ in range(2)])))
# 15 clock
t=F(360,1)/F(11,2);print(15,t,t//60,t%60)
# 16 bridge
from scipy.optimize import minimize_scalar
f=lambda h:40*math.hypot(h,6)+20*(8-h)
r=minimize_scalar(f,bounds=(0,8),method='bounded');print(16,r.x,math.hypot(r.x,6),8-r.x,r.fun,160+120*math.sqrt(3))
# 18 all expressions 24
sols=set()
nums=[1,4,5,6]
def ex(ns):
    if len(ns)==1: return {(F(ns[0]),str(ns[0]))}
    out=set()
    for i in range(1,len(ns)):
        for L in itertools.combinations(ns,i):
            R=list(ns)
            for x in L: R.remove(x)
            for a,sa in ex(list(L)):
                for b,sb in ex(R):
                    out|={(a+b,f'({sa}+{sb})'),(a-b,f'({sa}-{sb})'),(a*b,f'({sa}*{sb})')}
                    if b: out.add((a/b,f'({sa}/{sb})'))
    return out
print(18,sorted({s for v,s in ex(nums) if v==24})[:10])
