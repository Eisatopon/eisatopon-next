from fractions import Fraction as F
import math,random,itertools
vK=F(100);vD=F(95)  # per unit time
tK=F(105)/vK;tD=F(100)/vD;print('0',tK,tD,tK<tD)
print('1',(1782**12+1841**12)==1922**12, 1782**12+1841**12-1922**12>0)
print('2',F(1001,3001)>F(1000,3000))
print('3',[13+34-21,21+34-13,13+21-34])
import math
def fubini(n): return sum(math.comb(n,k)*fubini(n-k) for k in range(1,n+1)) if n else 1
print('6',math.factorial(4),fubini(4))
def sim(N,H):
    for _ in range(2000):
        cards=[1]*H+[0]*(N-H);random.shuffle(cards)
        g1=[1-c for c in cards[:H]];g2=cards[H:]
        if sum(g1)!=sum(g2): return False
    return True
print('7,18',sim(100,23),sim(112,38))
print('8',4*math.pi)
# 9
print('9 total km',F(10)/(F(1,60)+F(1,120)) if False else 10/(1/40))
for n in range(1,8):
    p=F(0)
    for a in range(n+2):
        for m in range(n+1):
            if a>m: p+=F(math.comb(n+1,a)*math.comb(n,m),2**(2*n+1))
    print('12',n,p)
# 14 annulus with tangent chord 2 -> R^2-r^2=1
for r in (0.1,0.5,0.9): print('14',math.pi*((r*r+1)-r*r))
# 15 enumerate: arrangements of digits with optional exponent splits (a^b, a^(b^c))
best=[]
for p in itertools.permutations('123'):
    s=''.join(p)
    best.append((int(s),s))
    for i in (1,2): best.append((int(s[:i])**int(s[i:]),s[:i]+'^'+s[i:]))
    best.append((int(p[0])**(int(p[1])**int(p[2])),p[0]+'^'+p[1]+'^'+p[2]))
print('15',sorted(best)[-3:])
# 17 ladder midpoint
L=2
print('17',all(abs(math.hypot(L*math.cos(t)/2,L*math.sin(t)/2)-L/2)<1e-12 for t in [i/10 for i in range(16)]))
