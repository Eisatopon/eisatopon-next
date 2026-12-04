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
print(9,e.get(F(183)))
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def pf(n):
    s=set();d=2
    while d*d<=n:
        while n%d==0: s.add(d);n//=d
        d+=1
    if n>1: s.add(n)
    return s
c=[p for p in range(10,10000) if isprime(p) and '0' in str(p) and int(str(p)[0])==sum(map(int,str(p)[1:]))]
print(0,len(c),[p for p in c if (lambda r: len(pf(r))==3 and {19,29}<=pf(r))(int(str(p)[::-1]))])
print(1,[(a,b,c) for a in range(1,28) for b in range(a+1,28) for c in range(b+1,28) if a+b+c==27 and a*b*c==585])
r=2**(2/3);print(2,(r-1)**3)
import datetime
cnt=[0]*7
for y in range(2000,2400):
    for m in range(1,13): cnt[datetime.date(y,m,13).weekday()]+=1
print(7,dict(zip('Mon Tue Wed Thu Fri Sat Sun'.split(),cnt)))
print(8,sum(str(n).count('9') for n in range(1,1998)))
best=None
for c_ in range(1,1000):
    for a in range(1,c_):
        b2=c_*c_-a*a;b=math.isqrt(b2)
        if b>=a and b*b==b2:
            P=a+b+c_;A=a*b//2
            if a*b%2==0 and math.isqrt(P)**2==P and round(A**(1/3))**3==A:
                best=(a,b,c_,P,A);break
    if best: break
print(10,best)
v=6*(1+math.sqrt(2));print(11,v,1/(v-6)+1/(v+6))
print(12,'L/w min',2*math.sqrt(2)/3)
sols=[]
for E_,V,D,I in itertools.permutations(range(10),4):
    if E_==0 or D==0: continue
    num=100*E_+10*V+E_;den=100*D+10*I+D
    if num>=den: continue
    x=F(num,den);talk=x*9999
    if talk.denominator==1:
        t=f'{int(talk):04d}';T,A,L,K=map(int,t)
        if T and len({E_,V,D,I,T,A,L,K})==8: sols.append((num,den,t))
print(13,sols)
nums=['641','852','973'];res=set()
for k,nn in enumerate(nums):
    for pos in range(3):
        for d in '0123456789':
            if d==nn[pos]: continue
            m=nums[:];m[k]=nn[:pos]+d+nn[pos+1:]
            if sum(map(int,m))==2456: res.add(nn[pos])
print(14,res)
# 17
import sympy as sp
G,r,c,g,h,T=sp.symbols('G r c g h T',positive=True)
sol=sp.solve([G+45*r-45*(c+g),G+60*r-60*(c+h),G+90*r-90*c,G+90*r-90*(g+h)],[G,c,g,h],dict=True)[0]
print(17,sol,sp.solve(sp.Eq(sol[G]+T*r,T*(sol[c]+sol[g]+sol[h])),T))
