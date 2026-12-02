import itertools
from fractions import Fraction as F
def reach(boxes,M=200):
    ok=[False]*(M+1);ok[0]=True
    for n in range(1,M+1): ok[n]=any(n>=b and ok[n-b] for b in boxes)
    return ok
ok=reach([4,6,9,20]);print('eggs impossible',[n for n in range(1,200) if not ok[n]])
ok=reach([6,9,20]);bad=[n for n in range(1,200) if not ok[n]];print('without 4 max',max(bad),'next six ok',all(ok[44:50]))
p=95;c=0
while p>0:
    c+=1;p-=1
    if c%5==0 and p>0: p+=1
print('petals',c,['λίγο','πολύ','με πάθος','μέχρι τρέλας','καθόλου'][(c-1)%5])
p=95;c=0
while p>0:
    c+=1;p-=1
    if c%5==0: p+=1
print('petals (regrow even at 0)',c)
n=[k for k in range(1,40) if k*(k+1)//2==276][0]
cost=sum(sum(int(d)+1 for d in str(100*f+r)) for f in range(1,n+1) for r in range(1,f+1));print('hotel floors',n,'cost',cost)
lit=[0]*101
for k in range(0,2019): lit[(k*k)%101]^=1
print('lanterns',sum(lit))
print('kayak idle min',(F(63,20)/3-F(63,20)/7)*60)
S=lambda n:n*(n+1)*(2*n+1)//6;T=lambda m:m*(m+1)*(m+2)//6
Ts={T(m):m for m in range(1,3000)}
print('snow',[(n,S(n),S(n)+1,Ts[S(n)+1]) for n in range(1,1500) if S(n)+1 in Ts])
print('dice',2*F(51,6)-13)
print('clock wait min',F(720,11)-3)
print('lattice',[F(3*n*n,2)-F(3*n,2)+1 for n in (1,2,3,9)])
# 13 supplements
for N in range(1,300):
    if N+N//2==250: print('omega days',N,'wife starts B-day',360-N+1+1, '-> days after B start',360-N+1)
t=F(0);v=F(1,3)+5*(F(1,15)+F(1,20));print('sink',10+(1-v)/(F(1,15)+F(1,20)-F(1,10)))
print('wallclock real hours',7*F(40,35))
for culprit in 'ABKD':
    s=[culprit!='A', culprit not in 'BA', culprit not in 'KB', culprit not in 'AB']
    if s.count(False)==1: print('jar',culprit)
print('watches hours',60/3)
