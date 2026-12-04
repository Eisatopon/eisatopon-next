import itertools, math, random, datetime
from fractions import Fraction as F
# 0 hex board radius 2 (19 tiles), ring of radius 3
def ring(k): return 6*k if k else 1
print(0,'tiles',sum(ring(k) for k in range(3)),'border',ring(3),'white',6+ring(3),'diff',6+ring(3)-13)
print(1,2/(1/10+1/6))
perms=sorted(int(''.join(p)) for p in itertools.permutations('12345'))[::-1]
b1=perms.index(21345)+1;b2=perms.index(45321)+1;print(2,b1,b2,b1+b2)
print(4,[ (n,math.factorial(n)+1) for n in range(1,12) if math.isqrt(math.factorial(n)+1)**2==math.factorial(n)+1])
# 6 locker lotto
random.seed(2);T=200000;win=0
for _ in range(T):
    bags=['R']*9+['B']*10+['M'];random.shuffle(bags)
    for b in bags:
        if b=='M': win+=1;break
        if b=='B': break
p=win/T;print(6,p,1/11,7*p-(1-p),F(7,11)-F(10,11))
# 7
for g in itertools.product((0,1),repeat=4):
    a,b,c,d=g
    if sum(g)==2 and (not a or b) and (not b or c) and (not c or d): print(7,g)
# 8
H=(30+30)*2;print(8,H,H/20)
# 9
a=8;b=a**2;c=[c for c in range(1,10) if b**c==64][0];print(9,2**a,b,c,c**b)
# 10
print(10,[x for x in range(10,100) if sum(map(int,str(sum(map(int,str(x))))))==3])
# 11
for G in (1,3,5,7,9,10):
    rest=[a for a in (1,3,5,7,9,10) if a!=G and a!=9]
    for cin in itertools.combinations(rest,2):
        if sum(cin)==12:
            bb=[a for a in rest if a not in cin]
            if len(bb)==2 and all(x<G for x in bb): print(11,G,cin,bb)
print(12,0.2*60+0.35*20+0.35*40)
r1,r2,d=3,9,12;L=2*math.sqrt(d*d-(r2-r1)**2);ang=math.acos((r2-r1)/d);print(13,L,L+2*(math.pi-ang)*r2+2*ang*r1,12*math.sqrt(3)+14*math.pi)
for n in range(2,200):
    for k in range(1,n+1):
        if F(n*(n+1)//2-k,n-1)==F(602,17): print(15,n,k)
print(16,100*sum(F(1,k) for k in range(1,17)),float(100*sum(F(1,k) for k in range(1,17))))
# 17 simulate the 7-race strategy correctness
def strat(speed):
    groups=[list(range(5*i,5*i+5)) for i in range(5)]
    for g in groups: g.sort(key=lambda h:-speed[h])
    winners=sorted(range(5),key=lambda i:-speed[groups[i][0]])
    G=[groups[i] for i in winners]
    cand=[G[0][1],G[0][2],G[1][0],G[1][1],G[2][0]]
    cand.sort(key=lambda h:-speed[h])
    return [G[0][0]]+cand[:2]
ok=all((lambda s: strat(s)==sorted(range(25),key=lambda h:-s[h])[:3])(random.sample(range(1000),25)) for _ in range(20000))
print(17,ok)
# 18 clock strikes
t=datetime.datetime(2025,8,4,0,0);n=0
while True:
    strikes=(t.hour%12 or 12) if t.minute==0 else 1
    n+=strikes
    if n>=2025: print(18,t,n);break
    t+=datetime.timedelta(minutes=1)
print(19,1/(F(1,8)-F(1,10)))
