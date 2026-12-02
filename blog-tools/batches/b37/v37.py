import itertools, math, random
from fractions import Fraction as F
p=F(0)
# 0 coin game
print('coins', F(1,4)/(1-F(9,16)))
print('doors',[k for k in range(1,101) if sum(1 for d in range(1,k+1) if k%d==0)%2])
# 4 basketballs
K=[]
for t in range(1,200):
    for f in range(6*t,7*t+1):
        k=f-15
        if 3*(t+15)<=k<=4*(t+15): K.append(k)
print('balls min',min(K),'max',max(K))
# 5 diamonds
sols=[c for c in itertools.combinations(range(1,84),5) if sum(c)==83 and len({b-a for a,b in itertools.combinations(c,2)})==10 and all(sum(t)>41.5 for t in itertools.combinations(c,3))]
print('diamonds',sols)
# 7 coin
P=1-math.pi/(2*math.sqrt(3));print('coin prob',P,[(8*math.sqrt(3)-4*math.pi)/(k*math.sqrt(3)) for k in range(7,12)])
# Monte Carlo check
cnt=0;N=200000;random.seed(1)
V=[(0,0),(1,0),(0.5,math.sqrt(3)/2)]
for _ in range(N):
    while True:
        a,b=random.random(),random.random()
        if a+b<=1: break
    x=a*1+b*0.5;y=b*math.sqrt(3)/2
    if all(math.hypot(x-vx,y-vy)>0.5 for vx,vy in V): cnt+=1
print('MC',cnt/N)
# 9 overlaps
def E(w): return sum(26**k for k in range(1,len(w)+1) if w[:k]==w[-k:])
print('abra',E('abracadabra')-26**11,E('abracadabrx')-26**11)
print('polydiv',[n for n in map(lambda p:int(''.join(p)),itertools.permutations('123456789')) if all(int(str(n)[:k])%k==0 for k in range(1,10))])
# 11 Au-Bu classes
L=9
words=[''.join(w) for n in range(1,L+1) for w in itertools.product('AB',repeat=n)]
par={w:w for w in words}
def f(x):
    while par[x]!=x: par[x]=par[par[x]];x=par[x]
    return x
rules=[('AA','A'),('BB','B'),('ABA','BAB')]
for w in words:
    for a,b in rules:
        for src,dst in ((a,b),(b,a)):
            i=w.find(src)
            while i>=0:
                v=w[:i]+dst+w[i+len(src):]
                if v in par: par[f(w)]=f(v)
                i=w.find(src,i+1)
cls={}
for w in words: cls.setdefault(f(w),[]).append(w)
print('AuBu classes',len(cls),sorted(min(v,key=len) for v in cls.values()))
print('spiral',[4*n*n-3*n for n in range(1,6)],4*14*14-3*14)
print('cards',sum(1 for s in [1,27]) ,[s for s in range(1,28) if sum(1 for n in range(100,1000) if sum(map(int,str(n)))==s)<3])
# 16 windows
ok=True
for _ in range(20000):
    a=[1]*12+[0]*12;random.shuffle(a)
    if not any(sum(a[i:i+12])==6 for i in range(13)): ok=False
print('windows',ok)
w=[2,3,4,5,6];print('bus',[sum(w[j]*abs(i-j)*100 for j in range(5)) for i in range(5)])
print('parking',[(c,100-c) for c in range(101) if 4*c+2*(100-c)==326], 63*2+37)
