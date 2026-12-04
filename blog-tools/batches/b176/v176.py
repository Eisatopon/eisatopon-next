import itertools
from fractions import Fraction as F
def var(n,L=3):
    s=str(n); out=[]
    for i in range(L):
        for d in '0123456789':
            if d!=s[i] and not (i==0 and d=='0'): out.append(int(s[:i]+d+s[i+1:]))
    return out
print('sub',[(a,b,c) for a in var(724) for b in var(307) for c in var(188) if a-b==c])
blue=0;pink_r=0;n=0
while blue<220:
    n+=1
    for k in range(4):
        if ((n-1)*4+k)%4==3: blue+=1
        else: pink_r+=1
    for k in range(5):
        if ((n-1)*5+k)%5==4: pass
        else: blue+=1
print('toys',n,blue,pink_r)
G=lambda n:n%6==0; Z=lambda n:'6' in str(n); V=lambda n:sum(map(int,str(n)))==6
print('girls all',[n for n in range(10,100) if G(n) and Z(n) and V(n)],'two',[n for n in range(10,100) if G(n)+Z(n)+V(n)==2])
print('tennis',[t for t in itertools.combinations_with_replacement(range(0,20),4) if sorted(a+b for a,b in itertools.combinations(t,2))==[8,10,12,12,14,16]])
print('cookies',max(k for k in range(1,30) if k*(k+1)//2<=200))
print('stars',[3*m for m in range(1,200) if sum(3*(m+i) for i in range(6))==sum(3*(m+i) for i in range(11,16))])
# river: log speed v, rower u: meets log at 1 mile downstream after t0; continues 1h, returns, arrives start same time as log
# standard: in water frame, she goes away from log 1h and returns 1h -> log drifts 1 mile in 2h
print('river',F(1,2))
sol=[]
for b in range(1,60):
  for j in range(1,120):
    vals=[3*b+j,5*b+3*j,8*b+4*j]
    pay=[{'Π':v+10,'Μ':v,'Θ':F(4,5)*v} for v in vals]
    for perm in itertools.permutations('ΠΜΘ'):
        if [pay[i][perm[i]] for i in range(3)]==[56,104,112]: sol.append((b,j,perm))
    for perm in itertools.product('ΠΜΘ',repeat=3):
        if [pay[i][perm[i]] for i in range(3)]==[56,104,112] and len(set(perm))<3: sol.append((b,j,perm,'rep'))
print('inn',sol)
print('tiles',[(2*x,3*x) for x in range(1,200) if 360%(2*x)==0 and 540%(2*x)==0 and 360%(3*x)==0 and 540%(3*x)==0 and 194400//(4*x*x)-194400//(9*x*x)==30])
print('petros',[n for n in range(10,100) if int(str(n)*2)%9==0 and int(str(n)*3)%8==0])
print('planes',[(A,M,V,B,J) for A in [F(k,10) for k in range(1,200)] for M in [A-F(9,10)] for V in [A+F(6,10)] if (M+A+V)/3==F(41,5)-F(1,5) for J in range(1,42) for B in [41-J-A-M-V] if B>M and J>max(A,V,B) and len({A,M,V,B,J})==5])
print('stairs',[(k,n,10*n) for k in range(0,6) for n in range(12,200) if k*n==(5-k)*(n-11) and (10*n)%(n-11)==0])
print('girls2',[(Z+5,S-8,32,S,Z) for S in range(1,100) for Z in [64-S] if Z>0 and len({Z+5,S-8,32,S,Z})==5 and min(Z+5,S-8,32,S,Z)==27])
x=F(2);y=F(3,4); print('window',8-x==3*x, 6*x/2==2*(8*y/2), x,8-x,y,6-y)
print('recyc',[(L,R,P,M) for R in range(0,200) for M in range(30,150) for P in [M+11] if R+P-M==86 and R+M-P==64 for L in [332-P+M]])
