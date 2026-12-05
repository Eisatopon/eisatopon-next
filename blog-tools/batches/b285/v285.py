from itertools import permutations as P, combinations_with_replacement as CR
from collections import Counter
import datetime
# 1
print(1,[n for n in range(1,200) if (n%10==0 or 30<=n<=39) and (n%5 or 1<=n<=19) and (n%8==0 or 20<=n<=29)])
# 2
c=Counter(''.join(map(str,range(1,2026)))); print(2,sum(c.values()),sorted(c.items()))
# 5
res=[]
for s in CR(range(1,11),5):
    if sum(s)%5: continue
    mean=sum(s)//5; med=s[2]; cn=Counter(s); mx=max(cn.values())
    modes=[k for k in cn if cn[k]==mx]
    if mx<2 or len(modes)>1: continue
    if sorted([mean,med,modes[0]])==[7,8,9]: res.append((s,mean,med,modes[0]))
print(5,res)
# 10
J=['Ba','Bu','Fa','Jo','Pl']
for job in P(J):
  for fat in P(J):
    sur=dict(zip(J,zip(job,fat)))  # surname -> (job, father)
    if any(s==j or s==f or j==f for s,(j,f) in sur.items()): continue
    who_job=lambda x:[s for s in J if sur[s][0]==x][0]
    who_fat=lambda x:[s for s in J if sur[s][1]==x][0]
    team={'Ba','Pl',who_fat('Bu'),who_job('Jo')}
    if len(team)!=4: continue
    if who_fat('Ba')=='Bu': continue
    band=[who_fat('Fa'),who_job('Pl'),'Bu']
    if len(set(band))!=3: continue
    # joiner only unmarried: Butcher and son of retired baker married -> not joiner; plumber's son engaged -> not married -> must be joiner
    if who_fat('Pl')!=who_job('Jo'): continue
    if who_job('Jo') in ('Bu',who_fat('Ba')): continue
    print(10,sur)
# 11
D=[(5,14),(5,15),(5,18),(6,16),(6,19),(7,12),(7,15),(8,12),(8,14),(8,16)]
cd=Counter(d for m,d in D)
s1=[x for x in D if all(cd[d]>1 for m,d in D if m==x[0])]
s2=[x for x in s1 if sum(1 for y in s1 if y[1]==x[1])==1]
s3=[x for x in s2 if sum(1 for y in s2 if y[0]==x[0])==1]
print(11,s3)
# 13
G=['D','K','A','V']
for p in P(range(4)):
 for rows in [None]: pass
import itertools
sols=[]
perms=list(P(range(1,5)))
for y1 in perms:
 for y2 in perms:
  for y3 in perms:
   for y4 in perms:
    Y=[y1,y2,y3,y4]  # Y[year][girl]=place
    if any(len({Y[k][g] for k in range(4)})<4 for g in range(4)): continue
    if Y[1][0]!=3 or Y[3][1]!=3 or Y[2][2]!=2 or Y[0][3]!=4: continue
    if sum(Y[k][1]<Y[k][0] for k in range(4))!=1: continue
    sols.append(Y)
print(13,len(sols),{['Δανάη','Κατερίνα','Άννα','Βικτωρία'][Y[3].index(2)] for Y in sols})
# 15
from sympy import factorint,isprime
for a in range(30,120):
    if isprime(a):
        f=factorint(a-1)
        g=factorint(a+1)
        if len(f)==3 and all(v==1 for v in f.values()):
            ok=any((a+1)%(x*x*y**3)==0 and (a+1)==x*x*y**3 for x in range(2,12) for y in range(2,6))
            if ok: print(15,a)
# 16
for y in range(2001,2030):
    if y%4: 
        c=sum(datetime.date(y,m,13).weekday()==4 for m in range(1,13)); 
        print(16,y,c,end='; ')
print()
print(16,Counter(sum(datetime.date(1,1,1).toordinal()*0+ (datetime.date(2023,m,13)-datetime.date(2023,1,13)).days%7==k for m in range(1,13)) for k in range(7)))
