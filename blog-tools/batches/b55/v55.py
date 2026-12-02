import itertools,random,math
from fractions import Fraction as F
# 2 von Neumann
p=0.7;w=[0,0]
for _ in range(200000):
  while True:
    a,b=random.random()<p,random.random()<p
    if a!=b: w[a]+=1;break
print('2',w[0]/sum(w))
# 3
print('3',65536*F(3,2)**6*F(1,2)**6)
# 4 LP: Peter paint a hrs, floor b; Paul paint c, floor d; minimize T
from scipy.optimize import linprog
r=linprog([0,0,0,0,1],A_ub=[[1,1,0,0,-1],[0,0,1,1,-1],[-40,0,-20,0,0],[0,-15,0,-30,0]],b_ub=[0,0,-4000,-1500],bounds=[(0,None)]*5)
print('4',r.x,r.fun)
# 6 chords
print('6',1+8+math.comb(8,2))
# 7
print('7',[(n,10*n+d,10*n+d-n) for n in range(1,100) for d in range(10) if n>=10 and n+10*n+d==260])
# 8 fly: K at 0 speed 23 ->, Katie at 40 speed 17 <-; fly 40 toward Katie, 30 back
t=F(0);xK=F(0);xC=F(40);fly=F(0);pos=F(0);toC=True;dist=F(0)
for it in range(200):
  if toC:
    dt=(xC-pos)/(40+17)
  else:
    dt=(pos-xK)/(30+23)
  pos2=pos+(40*dt if toC else -30*dt);dist+=(40 if toC else 30)*dt
  t+=dt;xK=23*t;xC=40-17*t;pos=pos2;toC=not toC
print('8',float(dist),float(t))
# exact: ratio per cycle
# 9
L=5/0.001;r_=L/math.pi;print('9',math.pi*r_**2/2)
# 11 bears
roles=['papa','mama','baby']
sols=[]
for perm in itertools.permutations(roles):
  col=dict(zip(['R','G','B'],perm))
  for bsex in 'MF':
    sex={'papa':'M','mama':'F','baby':bsex}
    par=lambda x,y: col[x] in('papa','mama') and col[y]=='baby'
    dad=lambda x,y: col[x]=='papa' and col[y]=='baby'
    s1=dad('R','B');s2=(col['R']=='baby' and sex['baby']=='F' and col['G'] in('papa','mama'))
    s3=sex[col['R']]!=sex[col['G']];s4=par('R','B') and par('G','B')
    if s1!=s2 and s3!=s4: sols.append((col,bsex))
print('11',sols)
# 12
print('12',[(a+b)*k for k,(a,b) in enumerate([(21,10),(22,20),(23,30),(24,50)],1)])
# 13 monkeys: harmonic strategy
print('13',3*12*(1+F(1,2)+F(1,3)+F(1,4)))
# 15
print('15','apple=2s, lemon=apple+s=3s, check third: s+apple=3s=lemon')
# 18
vals={s[0]*2+s[1]*3+s[2]*5 for s in itertools.product([-1,0,1],repeat=3)}
print('18',[x for x in range(1,11) if x not in vals])
# 19
print('19',[n for n in range(1,100) if all(n%k==1 for k in (2,3,4,5))])
