import itertools, math, random
from fractions import Fraction as F
print('triplets mom now',3*8,'in5',3*8+5)
ops=[[('-',5),('/',3),('*',7)],[('*',3),('+',3),('/',5)],[('*',2),('-',11),('*',2)],[('+',2),('/',9),('+',12)]]
def chains(o):
    r=[]
    for a in range(1,17):
        c=[F(a)]
        for op,v in o:
            x=c[-1]; c.append(x/v if op=='/' else x+v if op=='+' else x-v if op=='-' else x*v)
        if all(y.denominator==1 and 1<=y<=16 for y in c) and len(set(c))==4: r.append(tuple(int(y) for y in c))
    return r
C=[chains(o) for o in ops]; print(C); print('chains',[p for p in itertools.product(*C) if len(set(sum(p,())))==16])
print('mult',[(m,M) for m in range(10,100) for M in range(m,100) if m*M-400==67*m+56])
# mirror 7seg
seg={'0':'abcdef','1':'bc','2':'abdeg','3':'abcdg','4':'bcfg','5':'acdfg','6':'acdefg','7':'abc','8':'abcdefg','9':'abcdfg'}
mir={'a':'a','d':'d','g':'g','b':'f','f':'b','c':'e','e':'c'}
inv={frozenset(v):k for k,v in seg.items()}
def m(d): return inv.get(frozenset(mir[s] for s in seg[d]),'?')
shown='1520'; print('mirror',''.join(m(d) for d in shown[::-1]))
print('tennis',F(9,15))
# ants simulation n=5
for n in (3,4,5,6):
    P=[complex(math.cos(2*math.pi*k/n),math.sin(2*math.pi*k/n)) for k in range(n)]
    s=abs(P[1]-P[0]); P=[p/s for p in P]; dist=0; dt=1e-5
    while abs(P[1]-P[0])>1e-4:
        Q=[P[k]+(P[(k+1)%n]-P[k])/abs(P[(k+1)%n]-P[k])*dt for k in range(n)]; P=Q; dist+=dt
    print('ants',n,round(dist,3),round(1/(1-math.cos(2*math.pi/n)),3))
# 7 floor log
def S(n):
    m=n.bit_length()-1; return (n+1)*m-2**(m+1)+2
assert all(S(n)==sum(int(math.log2(k)) if 2**int(math.log2(k))<=k else 0 for k in range(1,n+1)) for n in range(1,300))
assert all(S(n)==sum(k.bit_length()-1 for k in range(1,n+1)) for n in range(1,3000))
def first(T):
    lo,hi=1,1
    while S(hi)<=T: hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if S(mid)>T: hi=mid
        else: lo=mid+1
    return lo
for e in (6,9,12,100): print('log',e,first(10**e))
print('emp',max(range(300,420),key=lambda n:F(n)*F(364,365)**n), F(364)*F(364,365)**364==F(365)*F(364,365)**365)
print('jugs',{k:d*d*h for k,d,h in zip('ABCDE',[5,4,3,2,1],[1,2,3,4,5])})
# Cantor mean distance
random.seed(1); N=400000; tot=0
for _ in range(N):
    x=sum(2*random.getrandbits(1)/3**k for k in range(1,30)); y=sum(2*random.getrandbits(1)/3**k for k in range(1,30)); tot+=abs(x-y)
print('cantor',tot/N)
x=y=0;d=0
for k in range(1,2000001):
    v=1/k; dd=d%4
    if dd==0:x+=v
    elif dd==1:y+=v
    elif dd==2:x-=v
    else:y-=v
    d+=1
print('spiral',x,y,math.pi/4,math.log(2)/2)
