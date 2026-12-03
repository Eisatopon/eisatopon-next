import itertools
from fractions import Fraction as F
print('75%',[n for n in range(10,100) if n%10 and (F(int(str(n)[::-1]),n) in (F(7,4),F(1,4)))])
# 1 giants dwarfs
sol=[]
for n in range(9,200,2):
    for d in range(1,500):
        g=2*d+4*n-6; m=(n-1)//2
        if 3*d+6*m==g+2*m and 4*d+12==g+2*(n-8): sol.append((n,d,g,g+2*(n-1)-d))
print('giants',sol[:5])
# 2 dates
import datetime
D=[]
d0=datetime.date(1901,1,1)
while d0<=datetime.date(2000,12,31):
    if d0.day*d0.month==d0.year%100: D.append(d0)
    d0+=datetime.timedelta(1)
print('dates',len(D),[x.strftime('%d.%m.%Y') for x in D][:5], any(x.year==2000 for x in D))
D2=[x for x in D if x.year<2000]
# 3 sheep
for n in range(1,15):
    sons=[F(1,4)*F(3,4)**(k-1) for k in range(1,n+1)]; dau=F(3,4)**n
    if sum(1 for s in sons if s>dau)==1: print('sheep sons',n)
print('pipes',F(3)/(F(1,10)+F(1,30)+F(1,60)))
print('sys5',[(x,y) for x in range(-20,21) for y in range(-20,21) if x*x+y==7 and x+y*y==11])
print('jog L',[L for L in range(1,1000) if 6*2*(L+60)==4*2*(L+120+60)], 6*2*(180+60))
# 10 tennis
girls=['Σύλβια','Μαρίνα','Ζωή']
for fl in itertools.permutations(['τουλίπα','τριαντάφυλλο','νάρκισσος']):
  for sp in itertools.permutations(['βόλεϊ','μπάσκετ','τένις']):
    for ins in itertools.permutations(['πιάνο','κιθάρα','φλάουτο']):
        F_=dict(zip(girls,fl));S_=dict(zip(girls,sp));I_=dict(zip(girls,ins))
        if S_['Σύλβια']=='βόλεϊ': continue
        t=[g for g in girls if F_[g]=='τουλίπα'][0]
        if S_[t]!='μπάσκετ' or I_[t]=='πιάνο': continue
        if I_['Ζωή']!='κιθάρα' or F_['Ζωή']!='τριαντάφυλλο' or I_['Μαρίνα']!='φλάουτο': continue
        v=[g for g in girls if S_[g]=='βόλεϊ'][0]
        if F_[v]=='νάρκισσος': continue
        print('tennis',[g for g in girls if S_[g]=='τένις'],F_,S_,I_)
print('dogs',(14+16-18)//2+18)
print('cable',208//8+(673-208)//5,(673-208)%5)
# 14 camp
for a,b,c,d,e in itertools.product(range(5,80,5),repeat=4+0) if False else []: pass
sols=[]
for a in range(0,81,5):
  for b in range(0,81):
    for c in range(0,81):
      for d in range(0,81):
        e=80-a-b-c-d
        if e<0: continue
        g=[a,b,c,d,e]; ok=True
        for i in range(5):
            if g[i]%5: ok=False;break
            m=g[i]//5; g[i]-=m; g[(i+1)%5]+=m
        if ok and g==[16]*5: sols.append((a,b,c,d,e))
print('camp',sols)
print('106',next(n for n in range(100,1000) if n%5==1 and len(set(str(n)))==3))
print('13codes',sum(1 for n in range(100000) if '13' in f'{n:05d}'))
# 9 system
import math
f=lambda t:t**(1/t)
print('sys9 f(1)',f(1)**2+2*f(1), 'max f', max(f(k/1000) for k in range(1,20000)))
# 15 deletions
s='9635347'; c=set()
for m in range(1,128):
    t=''.join(s[i] for i in range(7) if m>>i&1); c.add(t)
print('del1',max(int(t) for t in c if sum(map(int,t))<20),'del2',min(int(t) for t in c if sum(map(int,t))<23 and t[0]!='0'))
# 17 cheese
L,D,H=21,12,8; out=[]
for who,ax in [('dad','D'),('nikos','L'),('mom','D'),('anna','L')]:
    if ax=='D': out.append((who,L,1,H)); D-=1
    else: out.append((who,1,D,H)); L-=1
print('cheese',out,(L,D,H))
# 2 compact list
from collections import defaultdict
g=defaultdict(list)
for x in D2: g[x.year%100].append(f'{x.day}.{x.month}')
print('dates excl 1948-16.3:',len(D2)-1,'years w/o:',[y for y in range(1,100) if y not in g])
