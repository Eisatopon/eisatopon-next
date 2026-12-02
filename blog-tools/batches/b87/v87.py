import itertools,math
from fractions import Fraction as F
# 0 liar: ranks 1..5 (1 smallest)
names='ΑΒΓΔΕ';res=set()
for perm in itertools.permutations(range(1,6)):
    r=dict(zip(names,perm))
    st={'Α':r['Α'] not in(1,5),'Β':r['Β'] not in(1,5),'Γ':r['Γ']==1,'Δ':r['Δ']==5,'Ε':r['Ε']!=5}
    liars=[n for n in names if not st[n]]
    if len(liars)==1: res.add(liars[0])
print('0',res)
# 6 football: games AB, AC, BC with scores
sol=[]
for a1,b1,a2,c1,b2,c2 in itertools.product(range(6),repeat=6):
    gfA=a1+a2;gaA=b1+c1;gfB=b1+b2;gfC=c1+c2;gaC=a2+b2
    if (gfA,gaA,gfB,gfC,gaC)!=(5,3,2,3,2): continue
    pts=lambda x,y:3 if x>y else (1 if x==y else 0)
    if pts(a1,b1)+pts(a2,c1)!=3 or pts(b1,a1)+pts(b2,c2)!=1 or pts(c1,a2)+pts(c2,b2)!=4: continue
    sol.append(((a1,b1),(a2,c1),(b2,c2)))
print('6',sol)
# 9
c=[n for n in range(100000,1000000) if sum(map(int,str(n)))==43]
def sq(n): r=math.isqrt(n);return r*r==n
def cu(n): r=round(n**(1/3));return any((r+d)**3==n for d in (-1,0,1))
print('9',[n for n in c if [sq(n),cu(n),n<500000].count(True)==2])
# 10
a,b,n=1,1,2
while b%10**5: a,b=b,(a+b)%10**6;n+=1
print('10',n)
# 12
A,B,C=300,324,375;g=math.gcd
print('12',A+B+C-g(A,B)-g(B,C)-g(A,C)+g(g(A,B),C))
# 13
cnt=sum(1 for s in itertools.product('01',repeat=5) if '101' in ''.join(s));print('13',cnt,F(cnt,32))
# 18
from functools import lru_cache
print('18 regions',[(n*n+n+2)//2 for n in range(1,6)])
print('18 subsets',sum(1 for k in range(1024) if not (k & (k>>1))))
# 5
pos=lambda n:((n-1)//10,(n-1)%10)
print('5',[ (n, pos(n)[0]*10+(9-pos(n)[1])+1) for n in (100,48,73,52)])
