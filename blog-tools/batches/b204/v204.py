import itertools,math,cmath
from fractions import Fraction as F
def minwin(p):
    return min(v for v in range(p+1) if 3*(v-1)>=p-v)
w=sorted(minwin(p) for p in [99,199,299,399,499]); print('1',w,sum(w[:3]))
# 2 zigzag: station n height: 0 at h2, up to 3(h5), down to 8(h0), period 10
def h(n):
    m=(n-3)%10
    return 5-m if m<=5 else m-5
assert [h(n) for n in range(0,21)]==[2,3,4,5,4,3,2,1,0,1,2,3,4,5,4,3,2,1,0,1,2]
print('2 west of 100:',max(n for n in range(100) if h(n)==h(100)))
# 4 Kaprekar
def step(n):
    d=sorted(f'{n:03d}'); return int(''.join(d[::-1]))-int(''.join(d))
ok=True
for n in range(100,1000):
    if len(set(str(n)))==1: continue
    x=n
    for _ in range(10): x=step(x)
    ok&= x==495
print('4',ok)
print('5',[A for A in range(10) if int(f'4{A}8{A}2{A}')%int(f'8{A}')==0])
S=set(i*i for i in range(1,1000) if i*i<10**6)
for c in range(1,101):
    for v in (c**3-1,c**3+1):
        if 0<v<10**6: S.add(v)
print('6',len(S))
print('7',F(750*14,22),float(F(750*14,22)))
print('8',2+math.pi/2)
sols=[]
for code in itertools.permutations('0123456789',4):
    def info(g):
        right=sum(g[i]==code[i] for i in range(4)); common=len(set(g)&set(code)); return right,common-right
    if info('9285')==(0,1) and info('1937')==(0,2) and info('5201')==(1,0) and info('6507')==(0,0) and info('8524')==(0,2): sols.append(''.join(code))
print('9',sols)
print('11',[(h0,x) for x in range(1,40) for h0 in range(1,40) if h0+4*x==34 and h0+x==19])
# 15 lovely polygons
best=None
for n in range(3,11):
    w=[cmath.exp(2j*math.pi*k/n) for k in range(n)]
    maxs=n+3
    for sides in itertools.permutations(range(1,maxs+1),n):
        if sides[0]!=min(sides): continue
        if abs(sum(s*z for s,z in zip(sides,w)))<1e-9:
            p=sum(sides)
            if best is None or p<best[0]: best=(p,n,sides)
            break
    if n>=7 and best: break
print('15',best)
# 16
days=['Δευ','Τρι','Τετ','Πεμ','Παρ','Σαβ','Σαβ2','Κυρ']
apr24=31+28+31+24-1
start=(days.index('Παρ')-apr24)%8
cnt={d:0 for d in days}
for k in range(365): cnt[days[(start+k)%8]]+=1
print('16',cnt['Δευ'],cnt['Τρι'],days[start])
# 17
s=''; k=1
while len(s)<1000: s+='0'*k+'7'; k+=1
print('17',s[999])
# 18 numeric
import random
cnt=0;N=10**6
for i in range(N):
    t=i/N*720  # minutes in 12h
    a=abs(0.5*t-6*t)%360; a=min(a,360-a); cnt+=a<90
print('18',cnt/N)
print('19',sum(1 for c in itertools.combinations(range(15),5) if all((c[(i+1)%5]-c[i])%15!=1 for i in range(5))))
