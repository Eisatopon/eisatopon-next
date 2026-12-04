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
for t in (175,176): print(t,e4.get(F(t)))
print(3,sum(7**k for k in range(1,6)))
print(4,F(4,6)*10)
print(6,[(d,m) for d in range(1,30) for m in range(1,30) if m+1==2*(d-1) and m-1==d+1])
print(8,'CoM 1m rise',1.6/0.14+1.0)
h=24;H=27;print(9,H*F(2,6),h*F(1.5,4) if False else h*F(3,8))
print(11,[x for x in range(1,100) if 2*x+F(2*x,4)+F(2*x,8)+1==100])
# 13 quad max area check: sides 3,4,5,6, vary angle
def area(a,b,c,d,th):  # th angle between a and b
    p=math.sqrt(a*a+b*b-2*a*b*math.cos(th))  # diagonal
    if not (abs(c-d)<p<c+d): return None,None
    A1=0.5*a*b*math.sin(th); s=(p+c+d)/2;A2=math.sqrt(max(0,s*(s-p)*(s-c)*(s-d)))
    phi=math.acos((c*c+d*d-p*p)/(2*c*d))
    return A1+A2, th+phi
best=max((area(3,4,5,6,t/10000*math.pi)[0] or 0,t) for t in range(1,10000))
A,sumang=area(3,4,5,6,best[1]/10000*math.pi);s=9;print(13,A,math.degrees(sumang),math.sqrt((s-3)*(s-4)*(s-5)*(s-6)))
print(15,[(a,p,100-a-p) for a in range(1,21) for p in range(1,100) if 100-a-p>0 and 100*a+20*p+(100-a-p)==2000])
print(16,150//2,150//2*9,150//2*7)
# 17 swaps
shelf=[4,5,7,6,8,1,9,2,3]
for x,y in ((4,1),(4,6),(5,2),(5,8),(7,3),(7,9)):
    i,j=shelf.index(x),shelf.index(y);shelf[i],shelf[j]=shelf[j],shelf[i]
print(17,shelf)
print(18,(20+80+240+100+100)*800)
# 19 moon plan check
fuel={'A':F(1,2),'B':F(1,2),'C':F(1,2)};fuel={k:v-F(1,8) for k,v in fuel.items()}
fuel['A']+=F(1,8);fuel['B']+=F(1,8);fuel['C']-=F(2,8);ok=fuel['C']>=F(1,8)
fuel['A']-=F(1,8);fuel['B']-=F(1,8);fuel['A']+=F(1,8);fuel['B']-=F(1,8);ok&=fuel['B']>=F(1,4) and fuel['A']==F(1,2)
fuel['A']-=F(1,2);ok&=fuel['A']==0
C=F(1,2)-F(1,4);C-=F(1,8);A=F(1,8);ok&=C>=0
A-=F(1,8);C-=F(1,8);B=F(1,2)-F(1,8);B-=F(2,8);A+=F(1,8);C+=F(1,8);ok&= A==C==B==F(1,8)
print(19,ok)
