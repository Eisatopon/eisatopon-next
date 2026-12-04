import itertools, random
# #0 16 in bases 16..1
def rep(n,b):
    if b==1: return '1'*n
    s=''
    while n: s=str(n%b)+s; n//=b
    return s
print('#0',[rep(16,b) for b in range(16,0,-1)])
# #2
print('#2',[(a,m,k) for a in range(8) for m in range(8) for k in range(8) if a+m+k==7 and 2*a+3*m+6*k==19])
# #3 two cuts -> three positive integer pieces summing to 7 whose subset sums cover 1..7
ok=[]
for p in itertools.combinations_with_replacement(range(1,8),3):
    if sum(p)!=7: continue
    ss={sum(c) for r in range(4) for c in itertools.combinations(p,r)}
    if all(i in ss for i in range(1,8)): ok.append(p)
print('#3',ok)
# #4 BFS jugs
from collections import deque
st=(0,0);prev={st:None};q=deque([st])
while q:
    a,b=q.popleft()
    if a==4: break
    nx=[(5,b),(a,3),(0,b),(a,0)]
    t=min(a,3-b);nx.append((a-t,b+t)); t=min(b,5-a);nx.append((a+t,b-t))
    for s in nx:
        if s not in prev: prev[s]=(a,b);q.append(s)
path=[];s=(a,b)
while s: path.append(s);s=prev[s]
print('#4',path[::-1])
# #5 random check gas station
for _ in range(20000):
    n=random.randint(1,8)
    fuel=[random.random() for _ in range(n)]; d=[random.random() for _ in range(n)]
    s=sum(fuel)/sum(d); fuel=[f/s for f in fuel]
    good=False
    for st in range(n):
        tank=0;okk=True
        for i in range(n):
            j=(st+i)%n; tank+=fuel[j]-d[j]
            if tank< -1e-9: okk=False;break
        good|=okk
    assert good
print('#5 ok')
# #7 ledger: shop1 start: item(10). gives item and 40 to lady; gets 50 from shop2 for fake; pays 50 back
print('#7 loss',10+40+50-50)
# #8
from fractions import Fraction as F
x=(F(9,10)*7-F(3,4)-F(7,4))/4; print('#8',x)
# #10
mids=[10,9,8,14,13,12,11]
sol=[c for c in itertools.permutations(range(1,8)) if len({c[i]+mids[i]+c[(i+1)%7] for i in range(7)})==1]
print('#10',len(sol),sol, [sol[0][i]+mids[i]+sol[0][(i+1)%7] for i in range(7)] if sol else '')
# #11 simulate
L=19;vp=8;vn=11
import numpy as np
def pos(v,t,start,L):
    d=(v*t)%(2*L); x=d if d<=L else 2*L-d
    return x if start==0 else L-x
meet=[]
ts=np.linspace(0,10,2000001)
pp=np.array([pos(vp,t,0,L) for t in ts[:1]])
prevd=None
for t in np.arange(0,4,0.0005):
    dd=pos(vp,t,0,L)-pos(vn,t,1,L)
    if prevd is not None and dd*prevd<=0 and abs(dd)<1: meet.append((round(t,3),round(pos(vp,t,0,L),2)))
    prevd=dd
print('#11',meet[:3])
# #13
print('#13',next(k for k in range(1,20) if 365*k%7==0))
# #14
T=F(282,10)/(3-F(2,3)-F(3,4)-F(4,5)); print('#14',T)
# #15
def facts(n,k,m=2):
    if k==1: return [[n]] if n>=m else []
    return [[d]+r for d in range(m,n+1) if n%d==0 for r in facts(n//d,k-1,d)]
print('#15',facts(1989,4))
# #16 seven segment horizontals (top,mid,bottom)
H={'0':'101','1':'000','2':'111','3':'111','4':'010','5':'111','6':'111','7':'100','8':'111','9':'111'}
def pat(n): s=str(n).rjust(8,' '); return [H.get(c,'000') for c in s]
blank='000'
d1=[blank]*6+['010','111']; d2=[blank]*7+['111']; d3=[blank]*5+['111','111','100']
def cands(d,maxd=8):
    out=[]
    # build digit by digit: positions where display blank can be ' ' or '1'
    opts=[[c for c in '0123456789 ' if (H.get(c,'000')==p)] for p in d]
    for combo in itertools.product(*opts):
        s=''.join(combo).lstrip(' ')
        if not s or ' ' in s or s[0]=='0': continue
        out.append(int(s))
    return set(out)
A=cands(d1);B=cands(d2);C=cands(d3)
res=sorted((a,b) for a in A for b in B if a*b in C)
print('#16',len(A),len(B),len(C),res[:20],len(res))
# #19
print('#19',720/5*F(20,9))
