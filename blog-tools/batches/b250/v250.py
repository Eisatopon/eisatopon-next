import itertools, math, cmath
from fractions import Fraction as F
# #0 gorilla: simulate
g=9.81; mG,mC,mW=100,350,450
v=math.sqrt(0.1*16*g/9); rel=9/8*v
# numeric sim
dt=1e-6; yg=0; vg=v; yc=0; vc=-v/8; best=0; t=0
while True:
    vg-=g*dt; yg+=vg*dt; vc+=g/8*dt; yc+=vc*dt; t+=dt
    best=max(best,yg-yc)
    if yg-yc<0: break
print('#0 ground v',v,'relative',rel,'max rel height',best)
# #1 multiple choice self-reference
opts=range(6)
def holds(T):
    a,b,c,d,e,f=T
    return [a==all(T[1:]), b==(not any(T[1:])), c==all(T[:2]), d==(sum(T[:3])==1), e==(not any(T[:4])), f==(not any(T[:5]))]
sols=[T for T in itertools.product([False,True],repeat=6) if all(holds(T)) and sum(T)==1]
print('#1',[ 'αβγδεστ'[T.index(True)] if True in T else None for T in sols], len(sols))
# #2
r=[int(''.join(p)) for p in itertools.permutations('123456789') if all(int(''.join(p[:k]))%k==0 for k in range(1,10))]
print('#2',r)
# #3
print('#3 corners same colour',(0+0)%2==(9+19)%2)
# #6 happy
def happy(n):
    seen=set()
    while n!=1 and n not in seen: seen.add(n); n=sum(int(c)**2 for c in str(n))
    return n==1
print('#6a',[(n,n+1) for n in range(10,99) if happy(n) and happy(n+1)])
for N in (5,10,2021,2500):
    x=int('112'+'0'*(N-4)+'1'); assert len(str(x))==N and happy(x) and happy(x+1)
print('#6b construction ok')
# #8
print('#8',50+45-80)
# #9 small check of reasoning: n kids, maximize singles s.t. each kid sees a repeated value
def ok(cfg):
    for i in range(len(cfg)):
        rest=cfg[:i]+cfg[i+1:]
        if len(set(rest))==len(rest): return False
    return True
for n in (5,6,7):
    best=0
    for cfg in itertools.product(range(n),repeat=n):
        if ok(list(cfg)):
            s=sum(1 for v in set(cfg) if cfg.count(v)==1); best=max(best,s)
    print('#9 n',n,'max singles',best,'(n-3 =',n-3,')')
# #10 Anna speed a, Babis b, distance d (Babis behind): (b-a)*30=d+... solve
# day1 both 8:00: b*30 = d + a*30 ; day2 Babis 8:10: b*40 = d + a*50 -> b*10 = a*20 -> b=2a, d=30a ; meet at her door at 8:00: leave d/b = 15 min earlier
print('#10 leave 7:45')
# #12
sols=set()
for pat in itertools.product('OE',repeat=7):
    p=('O','O','O')+pat+('E','E')
    O=[i for i,x in enumerate(p) if x=='O']; E=[i for i,x in enumerate(p) if x=='E']
    if len(O)%2==0 or len(E)%2==0: continue
    mo=O[len(O)//2]; me=E[len(E)//2]
    if abs(mo-me)==1: sols.add(len(O))
print('#12',sols)
# #14
x=1
for _ in range(2024): x = x+3 if x<10 else x-2
print('#14',x)
# #15 compare log values
import math
def tower(a):
    v=a[4]
    for k in (3,2,1,0): v=a[k]**v if not (a[k]<0 and abs(v)>50) else None
    return v
print('#15 change 4 ->',(-4)**9,'exponent; change 2 ->', 5**(4**(3**(-2))))
# #16 fish: search minimal n with distinct positive integer weights
from itertools import combinations
def can_split(ws,k):
    T=sum(ws)
    if T%k: return False
    t=T//k; ws=sorted(ws,reverse=True)
    if ws[0]>t: return False
    b=[0]*k
    def rec(i):
        if i==len(ws): return True
        seen=set()
        for j in range(k):
            if b[j]+ws[i]<=t and b[j] not in seen:
                seen.add(b[j]); b[j]+=ws[i]
                if rec(i+1): return True
                b[j]-=ws[i]
        return False
    return rec(0)
found=None
for n in range(5,13):
    for ws in combinations(range(1,22),n):
        if can_split(ws,4) and can_split(ws[1:],3): found=(n,ws);break
    if found: break
print('#16',found)
# #17 largest number with digit sum 200 from digits of 1..50 keeping order
s=''.join(map(str,range(1,51))); total=sum(map(int,s))
from functools import lru_cache
import sys; sys.setrecursionlimit(10000)
L=len(s); digs=list(map(int,s))
suf=[0]*(L+1)
for i in range(L-1,-1,-1): suf[i]=suf[i+1]+digs[i]
# maximize: first maximize length? largest number = longest (no leading zero), then lexicographic. DP feasibility: can we pick subsequence from i with sum t and length l
@lru_cache(None)
def maxlen(i,t):
    if t==0: return 0
    if i==L or suf[i]<t: return -10**9
    best=maxlen(i+1,t)
    if digs[i]<=t: best=max(best,1+maxlen(i+1,t-digs[i]))
    return best
# greedy construct
res='';i=0;t=200
Lbest=max(1+maxlen(j+1,200-digs[j]) for j in range(L) if digs[j]>0 and digs[j]<=200)
need=Lbest
first=True
while need>0:
    for d in range(9,-1,-1):
        if first and d==0: continue
        js=[j for j in range(i,L) if digs[j]==d and d<=t and 1+maxlen(j+1,t-d)>=need and (1+maxlen(j+1,t-d))>=need]
        js=[j for j in js if (t-d==0 and need==1) or maxlen(j+1,t-d)>=need-1]
        if js:
            j=js[0]; res+=str(d); t-=d; i=j+1; need-=1; first=False; break
print('#17 total digit sum',total,'len',len(res),'first10',res[:10],'sum',sum(map(int,res)))
# #18
S=0;d=1000;z=cmath.exp(1j*math.pi/4);k=0
while d>0.001: S+=d*z; z*=-1j; d/=2
inf=1000*cmath.exp(1j*math.pi/4)/(1+0.5j)
print('#18',S,inf,(600*math.sqrt(2),200*math.sqrt(2)))
# #19
print('#19',sum(1 for c in range(1,101) if sum(1 for d in range(1,c+1) if c%d==0)%2))
# #17 exact: R[i][t] = bitmask of lengths l achievable from suffix i with digit sum t
R=[[0]*201 for _ in range(L+1)]
R[L][0]=1
for i in range(L-1,-1,-1):
    for t in range(201):
        m=R[i+1][t]
        if digs[i]<=t: m|=R[i+1][t-digs[i]]<<1
        R[i][t]=m
Lmax=max(l for j in range(L) if digs[j]>0 for l in range(1,100) if (R[j+1][200-digs[j]]>>(l-1))&1)
res='';i=0;t=200;need=Lmax;first=True
while need>0:
    for d in range(9,-1,-1):
        if first and d==0: continue
        j=next((j for j in range(i,L) if digs[j]==d and d<=t and (R[j+1][t-d]>>(need-1))&1),None)
        if j is not None: res+=str(d);t-=d;i=j+1;need-=1;first=False;break
print('#17 exact len',Lmax,'first10',res[:10],'sum',sum(map(int,res)),len(res))
