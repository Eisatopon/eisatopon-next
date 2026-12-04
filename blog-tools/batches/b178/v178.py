import itertools, math
from fractions import Fraction as F
best=None
for m in range(1,2**10):
    A=[i for i in range(1,11) if m>>(i-1)&1]; B=[i for i in range(1,11) if not m>>(i-1)&1]
    if not B: continue
    pa=math.prod(A); pb=math.prod(B); l=pa*pb//math.gcd(pa,pb)
    if best is None or l<best[0]: best=(l,[(A,B)])
    elif l==best[0]: best[1].append((A,B))
print('lcm',best[0],len(best[1]),best[1][:4])
from sympy import primerange
print('963',[(p,q,r,p*q*r) for p,q,r in itertools.combinations(list(primerange(2,1000)),3) if (p+1)*(q+1)*r-p*q*r==963])
print('frog',[(e,s,math.comb(e+s,e)) for e in range(0,10) for s in range(0,6) if 2*e+5*s==14])
nums=sorted({int('2'+d+'15') for d in '0123456789'}|{int('21'+d+'5') for d in '0123456789'})
print('diff120',[(a,b) for a in nums for b in nums if a-b==120])
print('sum4360',[(a,b) for a in nums for b in nums if a<=b and a+b==4360])
print('snow',[(d,3*d+6) for d in range(1,20) if 3*d+6<=20])
# swallows: D at dist 7 from A, integer DB, DC
import numpy as np
A=np.array([0,0]);B=np.array([1,0]);C=np.array([.5,math.sqrt(3)/2])
sols=set()
for k in range(2000000):
    t=2*math.pi*k/2000000; D=A+7*np.array([math.cos(t),math.sin(t)])
    db,dc=np.linalg.norm(D-B),np.linalg.norm(D-C)
    if abs(db-round(db))<2e-5 and abs(dc-round(dc))<2e-5: sols.add((round(db),round(dc)))
print('swallow',sols)
print('digsum',[n for n in range(90,151) if sum(map(int,str(sum(map(int,str(n))))))==1])
print('pm',sum((1 if (k-1)%4<2 else -1)*k for k in range(1,2025)))
print('clock',[(m,divmod(m//1,60)) for m in [F(612)/F(54,60)+120]])
print('pants',[h for h in range(100,250) if F(5,8)*h*F(4,100)==4])
def nuts(N):
    k=1;rem=N;shares=[]
    while rem>0:
        if rem<k: return None
        take=k+F(rem-k,10)
        if take.denominator!=1: return None
        shares.append(int(take)); rem-=take; k+=1
    return shares if len(set(shares))==1 else None
print('nuts',[(N,nuts(N)) for N in range(1,2000) if nuts(N)])
print('target',[(a,b,c) for a in range(1,40) for b in range(a+1,40) for c in range(b+1,40) if 12 in (a,b,c) and F(2*b-2*a,10)==1 and F(2*c-2*b,10)==1])
cons=[]
for a in range(1,200):
    for b in range(a+2,200):
        L=list(range(a,b+1)); 
        if not all(x in L for x in (70,82,103,122,123)): continue
        m=F(sum(L),len(L)); L1=[x for x in L if x not in (70,82,103)]; L2=[x for x in L if x not in (122,123)]
        if F(sum(L1),len(L1))==m and F(sum(L2),len(L2))==m-1: cons.append((a,b))
print('consec',cons)
print('A8A',[(A,B,Cc,A+B+Cc) for A in range(1,10) for B in range(1,10) for Cc in range(10) if (101*A+80)-(100*B+69)==100*B+10*Cc+5])
def meas(w):
    s=set()
    for c in itertools.product((-1,0,1),repeat=len(w)):
        v=sum(x*y for x,y in zip(c,w))
        if v>0: s.add(v)
    return s
print('weights 2,3,5 missing',[k for k in range(1,11) if k not in meas((2,3,5))])
print('triples covering 1..10',[t for t in itertools.combinations_with_replacement(range(1,11),3) if all(k in meas(t) for k in range(1,11))][:10])
print('diag',[(n,m,n+m-math.gcd(n,m)) for n,m in [(3,5)]])
def cross(n,m):
    c=0
    for i in range(m):
        for j in range(n):
            # square [i,i+1]x[j,j+1], line y = n/m x, interior intersection
            lo=max(F(i),F(j*m,n)); hi=min(F(i+1),F((j+1)*m,n))
            if hi>lo: c+=1
    return c
print('diag check',all(cross(n,m)==n+m-math.gcd(n,m) for n in range(1,12) for m in range(1,12)), cross(3,5))
