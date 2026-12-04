from fractions import Fraction as F
from itertools import product
import math, cmath
# 0 μπάντα
print('0',[k*k+5 for k in range(1,1000) for m in range(1,1000) if k*k+5==m*(m+7)])
# 3 παρτέρι: χρόνοι t..11t ισαπέχοντες, μέσος όρος 24
for N in range(2,30):
    t=F(48,12); ts=[t+(11*t-t)*i/(N-1) for i in range(N)]; assert sum(ts)/N==24
print('3 τελευταίος',t)
# 4
m=6*60+57+10*60+24; print('4',m//60-12,m%60)
# 5
print('5',[x for x in range(761) if 30*x==45*(760-x)])
# 6
print('6',F(35,60))
# 7
print('7',F(sum(i*i for i in range(10,15)),365))
# 8 μέλισσες
print('8',[x for x in range(1,10000) if x%18==0 and math.isqrt(x//2)**2*2==x and math.isqrt(x//2)+F(8,9)*x+2==x])
# 9
a=0
for _ in range(7): a=2*a+1
print('9',a)
# 10 πειρατές: πλειοψηφία = περισσότεροι από τους μισούς ζωντανούς (μαζί ο προτείνων)
def pir(n,thr):
    # επιστρέφει διανομή για n πειρατές (δείκτης 0..n-1, ο n-1 προτείνει) ή None αν πεθαίνει
    if n==1: return [1000]
    prev=pir(n-1,thr)
    need=thr(n)-1  # ψήφοι από άλλους
    # κόστος αγοράς ψήφου πειρατή i: prev[i]+1 αν prev υπάρχει, αλλιώς 0 (αν πέθανε ο επόμενος... απλοποίηση)
    if prev is None:
        # ο n-1 πεθαίνει κι ο n-2 πεθαίνει; οι ψήφοι κοστίζουν 0 για όσους σώζονται
        return None
    cost=sorted(range(n-1),key=lambda i:prev[i])[:need]
    d=[0]*n
    for i in cost: d[i]=prev[i]+1
    d[n-1]=1000-sum(d)
    return d if d[n-1]>=0 else None
for name,thr in [('αυστηρή',lambda n:n//2+1),('τουλάχιστον μισοί',lambda n:(n+1)//2)]:
    print('10',name,[pir(n,thr) for n in range(1,6)])
# 11: b hops=c skips, d jumps=e hops, f jumps=g m -> 1 m = ? skips
import sympy as sp
b,c,d,e,f,g=sp.symbols('b c d e f g',positive=True)
hop=c/b  # σε skips
jump=e*hop/d
meter=f*jump/g
print('11',sp.simplify(meter))
# 13
n=100
for _ in range(100): n=n//3 if n%3==0 else n+10
print('13',n)
# 14
sq=1;ci=2;tr=3
print('14',[sq*3+tr,sq*2+ci*2,tr*2+sq,ci+4*sq],tr+ci+sq)
# 15
print('15',sp.solve(25*sp.Symbol('t')-5*sp.Symbol('t')**2-20))
# 16
x=sp.Symbol('x'); print('16',sp.solve(sp.Eq(195+367+562+900,(900-437-234-x)*1+437*2+234*3+4*x)))
# 17 θησαυρός: φτελιά E=(-1,0), οξιά B=(1,0), αγχόνη G τυχαία
import random
for _ in range(5):
    G=complex(random.uniform(-9,9),random.uniform(-9,9)); E_=-1+0j; B_=1+0j
    P1=E_+(E_-G)*(-1j)   # δεξιά στροφή 90°
    P2=B_+(B_-G)*(1j)    # αριστερή στροφή 90°
    print('17',(P1+P2)/2)
# 18
dl=sp.Symbol('dl'); p,h=sp.symbols('p h')
print('18',sp.solve([(8-dl)*(p+h)-50,(F(31,5)-dl)*h-24,(F(56,5)-dl)*p-26],[dl,p,h]))
# 19
fb=[1,1]
for _ in range(14): fb.append(fb[-1]+fb[-2])
print('19',fb[14])
