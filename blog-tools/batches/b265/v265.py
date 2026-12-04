import math, itertools, random
from fractions import Fraction as F
# four 4s search: leaves 4, 44, 444, .4, sqrt4=2, 4!=24, (sqrt4)! =2
import functools
def unary(v,s):
    out={v:s}
    if v>=0 and v==int(v) and v<=10:
        f=math.factorial(int(v)); out.setdefault(F(f),f'({s})!')
    if v>0:
        r=math.isqrt(int(v)) if v==int(v) else None
        if r is not None and r*r==v: out.setdefault(F(r),f'√({s})')
    return out
@functools.lru_cache(None)
def E(k):
    res={}
    base={1:[(F(4),'4'),(F(2,5),'.4')],2:[(F(44),'44')],3:[(F(444),'444')]}
    for v,s in base.get(k,[]):
        for vv,ss in unary(v,s).items(): res.setdefault(vv,ss)
    for i in range(1,k):
        for a,sa in E(i).items():
            for b,sb in E(k-i).items():
                cand=[(a+b,f'{sa}+{sb}'),(a-b,f'{sa}-({sb})'),(a*b,f'({sa})·({sb})')]
                if b: cand.append((a/b,f'({sa})/({sb})'))
                for v,s in cand:
                    if abs(v)<5000 and v not in res:
                        res[v]=s
                        for vv,ss in unary(v,s).items():
                            if abs(vv)<5000: res.setdefault(vv,ss)
    return res
e4=E(4)
for t in (177,178,179): print(t,e4.get(F(t)))
print(0,'weight',10*50+10*40+20*F(40)/F(7,4),'cost',10*240+10*120+20*80)
# 1 rings regions a|b|c d|e f|g h|i : ring1 a+b, ring2 b+c+d, ring3 d+e+f, ring4 f+g+h, ring5 h+i
S=set();cnt={}
for p in itertools.permutations(range(1,10)):
    a,b,c,d,e,f,g,h,i=p
    s=a+b
    if b+c+d==s and d+e+f==s and f+g+h==s and h+i==s: S.add(s);cnt[s]=cnt.get(s,0)+1
print(1,sorted(S),cnt)
# 2
for r in range(1,200):
  for m in range(1,200):
    t=(585-3*r-2*m)
    if t%4==0:
        t//=4
        if 2*r+4*m+3*t==560 and r+m+2*t==260: print(2,r,m,t)
# 11 clocks
for k in range(1,2000):
    t=60*k
    fast=t*67
    if fast%3600==0 and ((fast//3600)-k)%12==0: print(11,'hours',k,'days',k/24);break
print(14,'search')
def ds(n): return sum(map(int,str(n)))
sq=lambda x: math.isqrt(x)**2==x
runs=[];cur=0
for n in range(1,200000):
    if sq(ds(n*n)): cur+=1
    else: cur=0
    if cur>=7: runs.append(n-6)
print(14,runs[:10])
# 16 SG
N=600;g=[0]*(N+1)
for n in range(1,N+1):
    s={g[n-k*k] for k in range(1,int(n**.5)+1)}
    m=0
    while m in s: m+=1
    g[n]=m
print(16,g[:11],g[200],[k*k for k in range(1,15) if k*k<=200 and g[200-k*k]==0],g[500],[k*k for k in range(1,23) if k*k<=500 and g[500-k*k]==0])
# 17 ages
rev=lambda x:int(str(x).zfill(2)[::-1])
sol=[t for t in itertools.combinations_with_replacement(range(1,100),3) if t[0]+t[1]==rev(t[2]) and t[0]+t[2]==rev(t[1]) and t[1]+t[2]==rev(t[0])]
print(17,sol[:20],len(sol),{sum(t) for t in sol})
# 19 Alice
from functools import lru_cache
ways=[]
for seq in itertools.product('DC',repeat=8):
    if seq.count('D')==5:
        h=120;ok=True
        for s in seq:
            h+= -60 if s=='D' else 100
            if h<=0: ok=False;break
        if ok: ways.append(''.join(seq))
print(19,len(ways),ways)
