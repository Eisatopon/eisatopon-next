import itertools,math
from fractions import Fraction as F
# 0 Phoebe: 9 restaurants, 14 days, strategy check 2..8 then 8..2
n=9;strat=list(range(2,9))+list(range(8,1,-1))
def caught(start):
  # BFS over all walks: set of possible positions not yet caught
  S={start}
  for d,c in enumerate(strat):
    S={p for p in S if p!=c}
    if not S: return True
    S={q for p in S for q in (p-1,p+1) if 1<=q<=n}
  return False
print('0',all(caught(s) for s in range(1,10)),len(strat))
# 1
J=1/(0.1/56+0.1/72+0.8/63);R=0.1*56+0.1*72+0.8*63;print('1',J,R)
# 2 suitcases
names=['R','M','A']
for owner_labels in itertools.permutations(names):  # label on suitcase of R,M,A
  lab=dict(zip(names,owner_labels))
  if any(lab[x]==x for x in names): continue
  # Robert picks suitcase with label L, socks fall => owner R or M; he deduces his => unique
  for s in names:
    L=lab[s]
    cands=[o for o in names if lab[o]==L]  # suitcase with that label
    # From Robert's view: possible owners given label L and socks: owners != L, owner in R,M
    poss=[o for o in ['R','M'] if o!=L]
    if s=='R' and poss==['R']: print('2',lab)
# 4 grid paths 5x3
from math import comb
P=lambda a,b:comb(a+b,a)
A=(0,0);M=(2,1);N=(4,2);T=(5,3)
def paths(p,q): return P(q[0]-p[0],q[1]-p[1]) if q[0]>=p[0] and q[1]>=p[1] else 0
viaM=paths(A,M)*paths(M,T);viaN=paths(A,N)*paths(N,T);both=paths(A,M)*paths(M,N)*paths(N,T)
print('4',viaM,viaN,both,viaM+viaN-both,paths(A,T))
# 5 eggs
for p1 in range(1,8):
  for p2 in range(1,10):
    for k in range(1,11):
      res=[]
      for e in (50,30,10):
        sold=(e//k)*k;rest=e-sold;res.append((e//k)*p1+rest*p2)
      if len(set(res))==1 and p2>p1/k: print('5 k',k,'price',p1,'per',k,'then',p2,'each ->',res);break
# 6
print('6',abs(42*6-(4*30+42*0.5)))
# 11
d=__import__('sympy').symbols('d');sol=__import__('sympy').solve(d/12+(16-d)/5-(d/4+(16-d)/10),d)[0];print('11',sol,sol/12,sol/12+(16-sol)/5)
# 12 dwarfs brute
names='Χαρ Νυσ Σοφ Γκρ Χαζ Συν Ντρ'.split()
sols=[]
for p in itertools.permutations(range(1,8)):
  pos=dict(zip(names,p))
  if pos['Νυσ']-pos['Χαρ']!=pos['Σοφ']-pos['Γκρ'] or pos['Νυσ']-pos['Χαρ']<=0: continue
  if pos['Νυσ']%2 or pos['Χαζ']%2 or pos['Σοφ']%2==0: continue
  if not(pos['Συν']>pos['Σοφ'] and pos['Γκρ']>pos['Νυσ']): continue
  sols.append(sorted(names,key=lambda x:pos[x]))
print('12',sols)
# 13 snails
print('13',F(50,18)*9)
# 14 stairs
def foot(person,s):
  if person=='M': return 'L' if s%2 else 'R'
  if person=='S': return None if s%2 else ('L' if s%4==2 else 'R')
  if person=='T': return None if s%3 else ('L' if s%6==3 else 'R')
fa=next(s for s in range(1,200) if all(foot(x,s) for x in 'MST'))
fb=next(s for s in range(1,200) if all(foot(x,s)=='R' for x in 'MST'))
fc=[s for s in range(1,2000) if all(foot(x,s)=='L' for x in 'MST')][:1]
print('14',fa,fb,fc)
# 15
print('15',[(s,e) for s in range(8) for e in range(5) if comb(s+e,s)==28])
# 16 diving
G='ABCDE';sols=[]
for p in itertools.permutations(range(1,6)):
  r=dict(zip(G,p))
  st=[(r['B']==1,r['D']==5),(r['B']==2,r['A']==3),(r['C']==3,r['D']==4),(r['B']==3,r['A']==4),(r['E']==1,r['C']==5)]
  if all(a!=b for a,b in st): sols.append(sorted(G,key=lambda x:r[x]))
print('16',sols)
# 17 eggs boxes: draw from box labelled MP
print('17',1)
