from fractions import Fraction as F
from itertools import product, combinations, permutations
from collections import defaultdict
import math
from scipy.integrate import quad
# 0
assert all(n*7*11*13==int(str(n)*2) for n in range(100,1000)); print('0 ok')
# 1
print('1',(1789%11)*9,(2000%9)*11,((((99%89)*11)%9)*7))
# 2
vals={abs(x-1) for x in range(10)}; print('2',[c for c in (37,56,115,209,244) if not all(int(d) in vals for d in str(c))])
# 3
print('3a',[x for x in range(-10,11) if F(x,2)==F(x,2)**3])
print('3b',[n for n in range(2,10**6) if (n+1)%2==0 and math.isqrt((n+1)//2)**2==(n+1)//2 and (n*n+1)%2==0 and math.isqrt((n*n+1)//2)**2==(n*n+1)//2][:3])
# 4 Pell
x=next(x for x in range(1,10**4) if math.isqrt(13*x*x+1)**2==13*x*x+1); print('4',x,13*x*x+1)
# 5
print('5',F(1,2)+F(1,3)+F(1,9)+F(1,18),[F(18,2),F(18,3),F(18,9)])
for t in [(2,3,7,42),(2,4,5,20),(3,3,4,12)]: assert sum(F(1,a) for a in t)==1
# 6 x^3≡x mod 10^30, 30ψήφιοι
M=10**30; m2,m5=2**30,5**30
S2=[0,1,m2-1,2**29+1,2**29-1]; S5=[0,1,m5-1]
def crt(a,b): return (a*m5*pow(m5,-1,m2)+b*m2*pow(m2,-1,m5))%M
sols=[crt(a,b) for a in S2 for b in S5]
assert all(pow(s,3,M)==s for s in sols)
print('6 λύσεις mod 10^30',len(set(sols)),'30ψήφιοι',sum(1 for s in sols if s>=10**29))
A=893380022607743740081787109376; print('6 A ιδεμπότενς',pow(A,2,M)==A)
# 7 (α) 5 νομίσματα, 2 ψεύτικα, ζυγαριά που δείχνει πόσα ψεύτικα έχει ένα υποσύνολο
coins=range(5); H=[frozenset(c) for c in combinations(coins,2)]
subs=[frozenset(s) for r in range(1,6) for s in combinations(coins,r)]
from functools import lru_cache
@lru_cache(None)
def need(cands):
    if len(cands)<=1: return 0
    best=99
    for s in subs:
        groups=defaultdict(list)
        for h in cands: groups[len(h&s)].append(h)
        if len(groups)<2: continue
        best=min(best,1+max(need(frozenset(g)) for g in groups.values()))
    return best
print('7α',need(frozenset(H)))
# 8 βολικοί
def poly(digs=None):
    res=[]
    def go(s):
        res.append(s)
        n=len(s)+1
        for d in '0123456789':
            if not s and d=='0': continue
            t=s+d
            if int(t)%n==0 and (digs is None or d not in s): go(t)
    go('')
    return res
P10=[x for x in poly(True) if len(x)==10]; print('8 10ψήφιοι διαφορετικά',P10)
allp=[x for x in poly() if x]; mx=max(allp,key=lambda s:(len(s),int(s))); print('8 μέγιστος',mx,len(mx))
# 9 άθροισμα-γινόμενο, 1<x<y, x+y≤100
pairs=[(x,y) for x in range(2,100) for y in range(x,100) if x+y<=100]
byP=defaultdict(list); byS=defaultdict(list)
for p in pairs: byP[p[0]*p[1]].append(p); byS[sum(p)].append(p)
s1=[p for p in pairs if len(byP[p[0]*p[1]])>1]
s2=[p for p in s1 if all(len(byP[q[0]*q[1]])>1 for q in byS[sum(p)])]
s3=[p for p in s2 if sum(1 for q in s2 if q[0]*q[1]==p[0]*p[1])==1]
s4=[p for p in s3 if sum(1 for q in s3 if sum(q)==sum(p))==1]
print('9',s4)
# 10 ΗΗ/ΜΜ/ΕΕΕΕ με τετράγωνα
import datetime
d=datetime.date(2025,9,17)
while True:
    if math.isqrt(d.day)**2==d.day and math.isqrt(d.month)**2==d.month and math.isqrt(d.year)**2==d.year: break
    d+=datetime.timedelta(1)
print('10',d)
# 11 κατσίκα
g=lambda y:2*math.sqrt(max(0,100-(2+math.sqrt(y*y+4))**2))
I,_=quad(g,0,math.sqrt(60)); print('11',50*math.pi+I,I)
# 12
print('12',10*1-4*2,6*2-10*1)
# 13
print('13',[(x,36-x) for x in range(19,36) if x*x-(36-x)**2==144])
# 15
print('15',8*5+2*0.25)
# 17
from collections import Counter
cards=Counter('001122334455')-Counter('2025')
best=None
for m in range(1,13):
    for dd in range(1,32):
        try: datetime.date(2025,m,dd)
        except: continue
        need_=Counter(f'{dd:02d}{m:02d}')
        if not need_-cards: best=(m,dd) if best is None or (m,dd)>best else best
print('17',best)
first=None
for m in range(1,13):
    for dd in range(1,32):
        try: datetime.date(2025,m,dd)
        except: continue
        if not Counter(f'{dd:02d}{m:02d}')-cards: first=first or (dd,m)
print('17 πρώτη',first)
# 19
print('19',1+2*3)
