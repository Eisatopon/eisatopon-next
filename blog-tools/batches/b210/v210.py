from itertools import permutations, combinations
from fractions import Fraction as F
import datetime, math
# 0
s='2994'; seq=[s]
for i in range(2023):
    t=''.join(str(int(c)-1) if c!='0' else 'X' for c in s)+str(len(s))
    if 'X' in t: print('#0 breaks at step',i,s); break
    s=str(int(t)); seq.append(s)
print('#0',seq)
# 1
for n in range(5,200,5):
    for k in range(0,n+1):
        if F(k, F(9*n,5)+k)==F(5,14): print('#1 n',n,'k alive',k,'dead',n-k); break
    if n>20: break
# 2 adaptive pooling, 2 of 5
from functools import lru_cache
U=list(combinations(range(5),2))
@lru_cache(None)
def need(S):
    S=frozenset(S)
    if len(S)<=1: return 0
    best=99
    for m in range(1,32):
        pos=frozenset(c for c in S if any(m>>i&1 for i in c)); neg=S-pos
        if not pos or not neg: continue
        best=min(best,1+max(need(pos),need(neg)))
    return best
print('#2',need(frozenset(U)))
# 3
d=1; v=(d-d*(2**.5-1))/10; t=d/v; print('#3 min',t, 'sec',(t-17)*60)
# 4
a=(F(1,4)+F(1,3)+F(1,2))/2-F(1,2); print('#4',1/a)
# 5
for real in (F(200*60,64),F(200*56,60)):
    dist=F(5000)/F(1020,1000); sp=dist/real*F(36,10); print('#5',float(sp),'limit',90*1.04)
# 6
print('#6',abs(90+18*0.5-18*6))
# 7
cap={'A':7,'B':4,'C':3}; v={'A':7,'B':0,'C':0}
for x,y in ['AB','BC','CA','BC','AB','BC']:
    m=min(v[x],cap[y]-v[y]); v[x]-=m; v[y]+=m
print('#7',v)
# 9
days=[datetime.date(2024,1,1)+datetime.timedelta(i) for i in range(366)]
def ok(b,day,claim): return (claim==b)!=(day==b)  # truthful iff not birthday
d17=datetime.date(2024,7,17); d18=datetime.date(2024,7,18); one=datetime.timedelta(1)
A=[b for b in days if ok(b,d17,d17-one) and ok(b,d18,d18-one)]
M=[b for b in days if ok(b,d17,d17+one) and ok(b,d18,d18+one)]
print('#9',A,M)
# 11
P=F(35,12)
for t0 in (F(0),F(1,2),F(99,100)):
    for end in (F(31),F(32)):
        print('#11',t0,end,math.floor((end-t0)/P))
# 12
print('#12',datetime.date(1900,12,31)+datetime.timedelta(81))
# 13
c=0
for y in range(2001,2101):
    yy=y%100 if y<2100 else 100
    for m in range(1,13):
        for d in range(1,32):
            try: datetime.date(y,m,d)
            except: continue
            if m*d==yy: c+=1
print('#13',c)
# 14
M=[None,1,14,43]
for J in range(4,2013): M.append((4*M[J-1]-5*M[J-2]+2*M[J-3])%2012)
print('#14',M[4:10],M[2012])
Mi=[None,1,14,43]
for J in range(4,10): Mi.append(4*Mi[J-1]-5*Mi[J-2]+2*Mi[J-3])
print('#14 raw',Mi)
# 16
def zz(p):
    if p[0]==0: return False
    s=[1 if p[i+1]>p[i] else -1 for i in range(9)]
    return all(s[i]!=s[i+1] for i in range(8))
Z=[int(''.join(map(str,p))) for p in permutations(range(10)) if zz(p)]
print('#16 count',len(Z),min(Z),max(Z))
print('#16 max /2520',max(z for z in Z if z%2520==0), 'n',sum(z%2520==0 for z in Z))
print('#16 10&11',[z for z in Z if z%110==0][:5],sum(z%110==0 for z in Z))
# 19
def ways(a): return sum(1 for d in range(1,int(a**.5)+1) if a%d==0 and d<a//d)
print('#19',next(a for a in range(1,10**4,2) if ways(a)==4), ways(63))
# 17 bands: G Y W(A) O Gr B(=3) P
from itertools import permutations
base={('G','W'),('G','O'),('G','P'),('Y','W'),('Y','B'),('Y','P'),('W','O'),('W','B'),('W','Gr'),('O','Gr'),('O','P'),('B','Gr'),('Gr','P')}
R=['G','Y','W','O','Gr','B','P']
for extra in ([],[('G','Gr')],[('Y','Gr')],[('G','Gr'),('Y','Gr')]):
    E=base|set(extra); sols=[]
    for p in permutations(range(1,8)):
        v=dict(zip(R,p))
        if v['B']!=3: continue
        if all(abs(v[a]-v[b])!=1 for a,b in E): sols.append(v)
    print('#17',extra,len(sols),sorted({s['W'] for s in sols}))
