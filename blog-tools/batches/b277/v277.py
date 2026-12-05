from fractions import Fraction as F
from itertools import product, permutations, combinations
import math
# 0 ζυγαριά: ○=☆+△, □=○+△, 2□=3☆
import sympy as sp
c,t,s,q=sp.symbols('c t s q',positive=True)
sol=sp.solve([sp.Eq(c,s+t),sp.Eq(q,c+t),sp.Eq(2*q,3*s)],[c,q,s],dict=True)[0]
print('0 κύκλος/τρίγωνο',sp.simplify(sol[c]/t))
# 1
w='♣'
for _ in range(13): w=''.join('♣♥' if ch=='♥' else '♥♣' for ch in w)
print('1',len(w),sum(1 for i in range(len(w)-1) if w[i:i+2]=='♥♥'))
# 2 τένις
res=set()
def rec(seq,out,counts,n):
    if n==15:
        if counts==[12,11,7]: res.add(seq[6])
        return
    on=[p for p in range(3) if p!=out]
    for loser in on:
        c2=counts[:]; 
        for p in on: c2[p]+=1
        rec(seq+[tuple(sorted(on))],loser,c2,n+1)
for out in range(3): rec([],out,[0,0,0],0)
print('2 7ος αγώνας (0=Άννα,1=Βασίλης,2=Κώστας)',res)
# 3
print('3',[w for w in range(101,1000) if 3*100==w+70])
# 4
c=0
for p in permutations(range(10)):
    if sum(p[i]==i for i in range(10))==2 and all(abs(p[i]-i)<=1 for i in range(10)): c+=1
print('4',c)
# 5 ποδηλάτες: αργός 35 μήκη, γρήγορος 47 μήκη, χρόνος T=1
def posn(d):
    d=d%2; return d if d<=1 else 2-d
def dirn(d): return 1 if d%2<1 else -1
N=200000; meets=0; prev=None
vs,vf=F(35),F(47)
# μετωπικές: αντίθετη φορά και ίδια θέση· βρίσκουμε ακριβώς: λύνουμε για κάθε συνδυασμό
cnt=0
for k in range(0,200):
    # μετωπική όταν vs*t + vf*t = 2k (σε μονάδες μήκους, ξεδίπλωμα) → t=2k/82
    t=F(2*k,82)
    if 0<t<1:
        a,b=posn(vs*t),posn(vf*t)
        if a==b and dirn(vs*t)!=dirn(vf*t): cnt+=1
print('5 μετωπικές',cnt, 'τελική θέση', posn(vs*1),posn(vf*1))
# 6 δίδυμοι
cnt=0
for j in range(1,35*4):
    t=F(j,35*4)
    a=t%1; b=(6*t)%1
    # υπάρχει t2 στο (0,1) με t2≡b και 6t2≡a ;
    ok=any(((b+k)*6)%1==a for k in range(0,1)) 
    if ok: cnt+=1
print('6 στιγμιότυπα',cnt)
# 7
sols=[]
for IT,IC,GC,GT in product(range(56),repeat=4):
    if IT+IC+GC+GT!=55: continue
    if GC+GT!=44 or IC+GC!=33: continue
    if IT+GC==22 or IC+GT==22: sols.append(IT)
print('7',sorted(set(sols)))
# 8
r=2; print('8',(25-2*r)/2)
# 9
for k1,k2 in product([90,270,450],repeat=2):
    a_,b_=sp.symbols('a b')
    s_=sp.solve([a_+2*b_-k1,7*a_+4*b_-k2],[a_,b_])
    if s_[a_]>0 and s_[b_]>0 and 4*s_[b_]<=180 and 7*s_[a_]<=180: print('9',k1,k2,s_, 180/s_[a_]+1)
# 10
D=sorted([2,4,5,7,8,13,15,17,19])
res=set()
for xs in combinations(range(1,19),3):
    pts=[0,*xs,19]; d=sorted(b_-a_ for a_,b_ in combinations(pts,2))
    rest=list(d)
    for k in range(1,20):
        if sorted(D+[k])==d: res.add(k)
print('10',res)
# 11
for n in range(1,100):
    S=n*(n+1)//2
    if 1<=1986-S<=n: print('11',n,1986-S)
# 12
fl={0:0,1:1,2:2,5:5,6:9,8:8,9:6}
print('12',sum(1 for a,b,c_ in product(fl,repeat=3) if a!=0 and c_!=0))
# 13
print('13',[a*a for a in range(1,5000) if math.isqrt(a*a+99)**2==a*a+99 and math.isqrt(a*a+200)**2==a*a+200])
# 15
print('15',(F(3)/F(2,5))**2)
# 16
print('16',1/(F(1,600)+F(1,900)))
# 17 χωρίς χορδή κύκλοι 4 και διαστηματικό γράφημα
names='ΑΜΣΗΦΤΕ'
E17={'ΑΜ','ΑΣ','ΑΦ','ΑΤ','ΜΣ','ΜΗ','ΜΦ','ΜΕ','ΣΗ','ΗΦ','ΦΕ','ΤΕ'}
adj=lambda x,y:(x+y in E17) or (y+x in E17)
def interval(V):
    # μέγιστες κλίκες και διάταξη με συνεχόμενη εμφάνιση κάθε κορυφής
    cl=[set(c) for r in range(1,len(V)+1) for c in combinations(V,r) if all(adj(a,b) for a,b in combinations(c,2))]
    mx=[c for c in cl if not any(c<d for d in cl)]
    for perm in permutations(mx):
        if all((lambda idx:idx==list(range(idx[0],idx[-1]+1)))([i for i,c in enumerate(perm) if v in c]) for v in V): return True
    return False
print('17 ολόκληρο διαστηματικό;',interval(list(names)))
print('17 χωρίς ποια γίνεται;',[v for v in names if interval([u for u in names if u!=v])])
# 18 Αλκουίνος
for N in (20,30,100):
    print('18',N,[(m,w,ch) for m in range(N+1) for w in range(N+1-m) for ch in [N-m-w] if 6*m+4*w+ch==2*N])
# 19
tt=sp.symbols('t'); d2=(10-sp.Rational(3,10)*tt)**2+(sp.Rational(4,10)*tt)**2
tm=sp.solve(sp.diff(d2,tt),tt)[0]; print('19',tm,sp.sqrt(d2.subs(tt,tm)))
