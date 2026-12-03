import itertools,datetime,math
print('0',sum(1 for n in range(221,10**6+1,221) if n%5))
d=(datetime.date(2024,4,9)-datetime.date(2023,4,1)).days; W=['Σάββατο','Κυριακή','Δευτέρα','Τρίτη','Τετάρτη','Πέμπτη']; print('king',d,W[d%6])
apps=5*200+4.2*200+720+3*200+1.75*200; print('apps',apps,apps/2.5,apps/2.5-1000)
print('ages',[(p,g) for p in range(50,80) for g in range(50,80) if p>g and (p+g)*(p-g)+p+g==492])
# 4 charity
P=['Θωμάς','Ιάκωβος','Μάριος','Πέτρος']; base=[3,2,1,0]; sols=set()
for i2 in range(4):
  for p3 in itertools.combinations(range(4),2):
    for p4 in itertools.combinations(range(4),2):
      for p5 in itertools.combinations(range(4),2):
        t=base[:]; t[i2]+=8
        for i in p3: t[i]+=2
        for i in p4: t[i]+=4
        for i in p5: t[i]+=8
        if sorted(t)==list(range(min(t),min(t)+4)): sols.add((P[t.index(min(t))],P[t.index(max(t))],tuple(t)))
print('charity',sols)
# 6
h=5000-397-397; print('mauna h',h,h+5000,h+5000-358)
# 7
nums=[2,4,6,8,12,14,21]
segs=[('A','D','F'),('A','B','C'),('C','E','F'),('F','G','H')]
res=[]
for perm in itertools.permutations(nums):
    m=dict(zip('ABCEFGH',perm)); m['D']=3
    pr={m[a]*m[b]*m[c] for a,b,c in segs}
    if len(pr)==1: res.append((m,pr))
print('product',len(res),res[:2])
print('mice',[N for N in range(1,500) if N%60==0 and (N - N/2 - N/2/3 - (N*2/6)/4 - 0) or True][:0])
for N in range(1,1000):
    r=N; mon=r/2; r-=mon; tue=r/3; r-=tue; wed=r/4; r-=wed; thu=r/5; r-=thu
    if all(abs(x-round(x))<1e-9 for x in (mon,tue,wed,thu,r)) and abs(r-tue-2)<1e-9: print('mice',N)
# 11 bridge
from sympy import symbols,solve
h,R=symbols('h R',positive=True); print('bridge',solve(h*(2*R-h)-(h/3)*(4*R-h/3),h))
# 12
from fractions import Fraction as F
b=F(1); a=16/b; c=27/b; d=32/c; t=1/d; print('t/a',t/a)
# 14,15
print('pool',[(g,2*g,2*2+3*g) for g in range(1,10) if 2+g==5])
print('sheet',[ {2*k-1,2*k,61-2*k,62-2*k} for k in range(1,16) if 25 in {2*k-1,2*k,61-2*k,62-2*k}])
# 17 medals
names=['Δ','Α','Ο']
for perm in itertools.permutations(['G','S','B']):
    m=dict(zip(names,perm))
    st={'Δ':m['Ο']=='G','Α':m['Ο']=='S','Ο':m['Ο'] not in ('G','S')}
    g=[n for n in names if m[n]=='G'][0]; br=[n for n in names if m[n]=='B'][0]
    if st[g] and not st[br]: print('medals',m)
# 18
print('fives',sum(1 for hh in range(24) for mm in range(60) if '5' in f'{hh:02d}{mm:02d}'))
# 19
for a in range(0,41):
    seq=[a];k=0
    while seq[-1]<1000: seq.append(seq[-1]+[1,3,5][k%3]);k+=1
    if 40 in seq and 874 in seq:
        print('guard a',a,seq[seq.index(40)+1],seq[seq.index(874)+1],[(x,y) for x,y in zip(seq,seq[1:]) if x+y==491])
