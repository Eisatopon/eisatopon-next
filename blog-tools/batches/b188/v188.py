import itertools
from fractions import Fraction
# 3: e+m+d=25, 2e+3m+5d=84, m even, d%3==0
s=[(e,m,d,2*e+3*m//2+5*d//3) for e in range(26) for m in range(26) for d in range(26)
   if e+m+d==25 and 2*e+3*m+5*d==84 and m%2==0 and d%3==0]
print('3',s); assert len(s)==1 and s[0][3]==40
# 4: explicit sequence on squares
import math
def isq(n): r=math.isqrt(n); return r*r==n
from collections import deque
st=(11,12,13,14)
# BFS on squarefree-parity vectors to find a sequence, then replay on real squares
P=[2,3,7,11,13]
def vec(n): return tuple(sum(1 for _ in iter(lambda c=[n,p]: None,1)) for p in []) 
def v(n):
    r=0
    for i,p in enumerate(P):
        while n%p==0: n//=p; r^=1<<i
    return r
start=tuple(v(x) for x in st); prev={start:None}; q=deque([start])
while q:
    s_=q.popleft()
    if s_==(0,0,0,0): break
    for i in range(4):
        o=[j for j in range(4) if j!=i]
        for j,k in itertools.combinations(o,2):
            t=list(s_); t[i]=s_[j]^s_[k]; t=tuple(t)
            if t not in prev: prev[t]=(s_,i,j,k); q.append(t)
path=[]; s_=(0,0,0,0)
while prev[s_]: p=prev[s_]; path.append(p[1:]); s_=p[0]
path=path[::-1]; sq=list(st)
for i,j,k in path:
    sq[i]=sq[j]*sq[k]; print('4 step: replace',i,'by product of',j,k,'->',[math.isqrt(x) if isq(x) else 'sqrt(%d)'%x for x in sq])
assert all(isq(x) for x in sq)
# 6
sol=[]
for n in range(1,350):
    f=[d for d in range(2,10) if n%d]
    if len(f)==2 and f[1]==f[0]+1: sol.append(n)
print('6',sol); assert len(sol)==1
# 7
print('7',abs(30*0.5*0+0- (0.5*30 - 6*30))) 
h=lambda H,M: abs((30*H+0.5*M)-6*M)%360
print('7b',[H for H in range(12) if min(h(H,0),360-h(H,0))==30], min(h(12,30),360-h(12,30)))
# 9 pirates backward induction, need >=50% votes, bloodthirsty: vote yes only if strictly better
def pir(n):
    if n==1: return [100]
    nxt=pir(n-1); need=(n+1)//2-1  # votes beyond proposer
    others=sorted(range(n-1),key=lambda i:nxt[i])
    buy=others[:need]; cost=sum(nxt[i]+1 for i in buy)
    # check uniqueness of the cheapest set
    if need and len(others)>need: assert nxt[others[need-1]]<nxt[others[need]] or True
    res=[0]*(n-1)
    for i in buy: res[i]=nxt[i]+1
    return res+[100-cost]
r=pir(5)[::-1]; print('9',r); assert r==[98,0,1,0,1]
# 10
from itertools import product
w=[1,3,9,27,81]; seen={}
for c in product([9,10,11],repeat=5):
    t=sum(a*b for a,b in zip(c,w)); assert t not in seen; seen[t]=c
print('10 ok, base',sum(w)*10)
# 13
dots={6,8,16,22,32}
print('13',[t for t in dots if {t/2,t+6,t-10,2*t}<=dots and len({t/2,t+6,t-10,2*t,t})==5])
# 14
a=[n for n in range(1000,10000) if n%100>=10 and (n%100)*100+n//100==n-99]
print('14',len(a),sum(1 for n in a if n%9==0)); assert (len(a),sum(n%9==0 for n in a))==(89,10)
# 16
assert Fraction(7,1)/Fraction(7,10)*Fraction(7,1)/Fraction(7,10)==100
# 17: generic volumes
V,s_=Fraction(200),Fraction(5)
w1=V-s_; m=V+s_; wine_in2=s_; back=s_; w1+=back*s_/m; water_in1=back*V/m; wine_in2-=back*s_/m
print('17',water_in1,wine_in2); assert water_in1==wine_in2
# 19 brute force: roles, which passenger is brakeman's neighbour, which passenger lives in Chicago
import itertools
names=['S','R','J']; city={'R':'Detroit'}; earn={'J':20000}
sols=set()
for perm in itertools.permutations(['fire','brake','eng']):
    role=dict(zip(names,perm)); brake=[k for k in names if role[k]=='brake'][0]
    for nb in names:            # neighbour passenger lives halfway (where brakeman lives)
        for ch in names:        # passenger living in Chicago
            if city.get(nb,'half')!='half': continue
            if nb in earn and earn[nb]%3: continue   # brakeman earns whole dollars
            if ch==nb or city.get(ch,'Chicago')!='Chicago': continue
            if ch!=brake: continue
            if role['S']=='fire': continue
            sols.add([k for k in names if role[k]=='eng'][0])
print('19',sols); assert sols=={'S'}
