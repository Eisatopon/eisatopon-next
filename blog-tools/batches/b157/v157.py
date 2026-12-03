import itertools,random,math
r=sorted({a*b*c-487 for a in range(1,21) for b in range(a,21) for c in range(b,21) if a*b*c-(a-1)*(b-1)*(c-1)==487})
print('cubes invisible',r,[(a,b,c) for a in range(1,21) for b in range(a,21) for c in range(b,21) if a*b*c-(a-1)*(b-1)*(c-1)==487])
cards=[('O',1,'S'),('Q',3,'O'),('O',3,'O'),('Q',2,'F'),('D',3,'O'),('Q',1,'S'),('D',1,'S'),('D',2,'F'),('O',2,'F')]
ok=lambda x:all(len({c[i] for c in x}) in (1,3) for i in range(3))
S=[t for t in itertools.combinations(range(9),3) if ok([cards[i] for i in t])]; print('SET',len(S),[[i+1 for i in t] for t in S])
print('tricolore',36)
print('sys15',[(x,y) for x in range(1,60) for y in range(1,60) if x**(x+y)==y**3 and y**(x+y)==x**12])
from fractions import Fraction as F
a=F(2); seq=[a]
for _ in range(6): a=1+1/a; seq.append(a)
print('cf',seq)
# 8 salaries: construction check 10x10 odd rows high
n=10; sal={}
v=0
for i in range(n):
    for j in range(n): sal[(i,j)]=(1000+ i*10+j) if i%2==0 else j  # even index rows (rows 1,3,..) high, increasing along row
def nb(i,j): return [(i+a,j+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b) and 0<=i+a<n and 0<=j+b<n]
high=[p for p in sal if sum(sal[q]>sal[p] for q in nb(*p))<=1]; print('salaries construction',len(high))
# small brute upper bound check 4x4 via random search sanity
# 17 elongation numeric
bad=0
for _ in range(100000):
    m,nn=random.uniform(.1,5),random.uniform(.1,5); t=random.uniform(0,math.pi/2)
    p=m*math.cos(t)+nn*math.sin(t); q=m*math.sin(t)+nn*math.cos(t)
    if max(m,nn)/min(m,nn) < max(p,q)/min(p,q)-1e-9: bad+=1
print('elong bad',bad)
