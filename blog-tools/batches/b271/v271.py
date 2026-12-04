from itertools import permutations, product
from fractions import Fraction as F
import datetime, math
# 1 εκτεταμένη αναζήτηση (q10 λύνεται αναλυτικά ή είναι λέξη)
S=[]
for q4 in range(-300,301):
  if q4==0: continue
  q1=q4*q4
  for q2,q6 in product(range(0,11),range(1,11)):
    base=[q1,q2,q4,q6]
    opts=['σωστό','λάθος','λέξη']
    t=F(5*q1,6)-sum(base)  # αν q10 αριθμός: S=5q1/6
    if t.denominator==1: opts.append(int(t))
    for q10 in opts:
      nums=base+([q10] if isinstance(q10,int) else [])
      q8=F(sum(nums),len(nums)); allnums=nums+[q8]
      if q1!=sum(allnums): continue
      for q3,q5,q7,q9 in product([True,False],repeat=4):
        A=[q1,q2,q3,q4,q5,q6,q7,q8,q9,q10]
        if q2!=sum(1 for a in A if a is True or a=='σωστό'): continue
        if q3!=all(x>0 for x in allnums): continue
        if q5!=all(q1>x for x in allnums[1:]): continue
        if q6!=sum(1 for a in A if not isinstance(a,(bool,str)) and a==q6): continue
        if q7!=(q6>q2): continue
        if q9!=(q8==(q6-q2)-q6*q4): continue
        S.append(A)
print('1',S)
# 2 πάστορας
tr=[(a,b,c) for a in range(1,2451) for b in range(a,2451) for c in range(b,2451) if a*b*c==2450] if False else []
tr=[]
for a in range(1,51):
  for b in range(a,2451):
    if 2450%(a*b)==0:
      c=2450//(a*b)
      if c>=b: tr.append((a,b,c))
from collections import Counter
cnt=Counter(sum(t) for t in tr); amb=[s for s in cnt if cnt[s]>1]
print('2 διφορούμενα αθροίσματα',amb,[t for t in tr if sum(t) in amb])
for s in amb:
  T=[t for t in tr if sum(t)==s]
  print('2 ηλικίες πάστορα που ξεχωρίζουν',[p for p in range(1,120) if sum(1 for t in T if t[2]>p)==1])
# 3
print('3',2-1/(2-F(1,2)))
# 5
pal=lambda n:str(n)==str(n)[::-1]
print('5',[(x,sum(map(int,str(x)))) for x in range(100,1000) if pal(x) and pal(x+32) and x+32>=1000])
# 6
print('6',15-3-4-9,[p%4 for p in (17,83,144,210)])
# 7
print('7',[(J,G) for J in range(1,150) for G in range(1,150) if 3*J==4*G and 2*J+10==3*G])
J,G=F(40),F(30); t1=(J+G)/2-J; t2=2*(G+t1)-J; assert J==G+t2; t3=(G+10)/2-G; assert G==J+t3
# 9
d=[y for y in range(2009,2030) if datetime.date(y,5,27).weekday()==5]; print('9',datetime.date(2008,5,27).strftime('%A'),d[0])
# 10 (10^k+2)^2 αντιστρέφεται στο (2*10^k+1)^2
for k in range(1,15):
  a=(10**k+2)**2; r=int(str(a)[::-1]); assert r==(2*10**k+1)**2
print('10 ok', [n*n for n in range(1,40) if math.isqrt(int(str(n*n)[::-1]))**2==int(str(n*n)[::-1]) and str(n*n)[::-1]!=str(n*n) and not str(n*n).endswith('0')][:8])
# 12 Recamán
a=[0]; seen={0}
for n in range(1,200000):
  b=a[-1]-n
  if b<=0 or b in seen: b=a[-1]+n
  a.append(b); seen.add(b)
print('12 πρώτοι',a[:12],'4 στο βήμα',a.index(4),'μικρότερος που λείπει (200000 βήματα)',min(set(range(1,10**6))-seen))
# 13 κύβος: E0 = 1+E1, E1=1+(1/3)E0+(2/3)E2, E2=1+(2/3)E1+(1/3)*0
import sympy as sp
e0,e1,e2=sp.symbols('e0 e1 e2'); print('13',sp.solve([e0-1-e1,e1-1-e0/3-2*e2/3,e2-1-2*e1/3],[e0,e1,e2]))
import random
tot=0;N=200000
V=[(x,y,z) for x in (0,1) for y in (0,1) for z in (0,1)]
for _ in range(N):
  p=(0,0,0);t=0
  while p!=(1,1,1):
    i=random.randrange(3); p=tuple(v^(j==i) for j,v in enumerate(p)); t+=1
  tot+=t
print('13 προσομοίωση',tot/N)
# 15,17,18,19
print('15',(44-4)/4,'17',math.factorial(10)/(7*24*3600),'18',F(9,16)/(F(9,16)+F(1,16)),'19',F(15*720-8400,10)/30)
# 16 ζέβρα
cols=['κόκκινο','πράσινο','λευκό','κίτρινο','μπλε']
sols=[]
for C in permutations(cols):
  if C.index('πράσινο')+1!=C.index('λευκό'): continue
  if abs(C.index('μπλε')-0)!=1: continue
  for N_ in permutations(['Βρετανός','Σουηδός','Δανός','Νορβηγός','Γερμανός']):
    if N_[0]!='Νορβηγός' or C[N_.index('Βρετανός')]!='κόκκινο': continue
    for D in permutations(['τσάι','καφές','γάλα','λεμονάδα','νερό']):
      if D[2]!='γάλα' or D[N_.index('Δανός')]!='τσάι' or D[C.index('πράσινο')]!='καφές': continue
      for Jb in permutations(['ταχυδρόμος','πυροσβέστης','φούρναρης','οδηγός','υδραυλικός']):
        if Jb[C.index('κίτρινο')]!='πυροσβέστης' or D[Jb.index('οδηγός')]!='λεμονάδα' or Jb[N_.index('Γερμανός')]!='υδραυλικός': continue
        if abs(D.index('νερό')-Jb.index('φούρναρης'))!=1: continue
        for P in permutations(['σκύλος','πουλιά','γάτες','άλογο','ζέβρα']):
          if P[N_.index('Σουηδός')]!='σκύλος' or P[Jb.index('ταχυδρόμος')]!='πουλιά': continue
          if abs(Jb.index('φούρναρης')-P.index('γάτες'))!=1 or abs(Jb.index('πυροσβέστης')-P.index('άλογο'))!=1: continue
          sols.append((C,N_,D,Jb,P))
print('16',len(sols)); [print('  ',s) for s in sols]
print('16 ζέβρα',{s[1][s[4].index('ζέβρα')] for s in sols},'νερό',{s[1][s[2].index('νερό')] for s in sols})
