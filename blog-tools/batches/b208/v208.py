import itertools,datetime,math
from fractions import Fraction as F
from sympy import primerange
print('0 A gives',3*3-8,'B gives',5*3-8)
sol=[]
for X,Y,Z in itertools.permutations(['R','W','B']):
    st=[X=='R',Y!='R',Z!='B']
    if sum(st)==1: sol.append((X,Y,Z))
print('1',sol)
c=0
for y in range(2001,2401):
    if datetime.date(y,10,1).weekday()==4: c+=1
print('3',c,c/400)
nums=[220,245,330,350]
res=set()
ps=list(primerange(2,20))
for p,r,t in itertools.permutations(ps,3):
    Y=[n for n in nums if n%p==0 and n%r==0 and n%t]
    Bl=[n for n in nums if n%p==0 and n%t==0 and n%r]
    if len(Y)==2 and len(Bl)==2 and set(Y)|set(Bl)==set(nums): res.add((p+r+t,p,r,t,tuple(Y),tuple(Bl)))
print('5',res)
# 6 camel continuous: stage1: 5 trips per km until 2000 left (200 km), stage2: 3 per km until 1000 (333.33 km), then 1000-466.67
d1=1000/5; d2=1000/3; print('6',1000-(1000-d1-d2), 1000-d1-d2)
print('8',[(k,m) for k in range(76,2000) for m in range(16,500) if k*m==(k-75)*(m+20)==(k+100)*(m-15)])
print('9 I',60*1.2+60*0.8,' A buy',60/1.2+60/0.8)
h=6*2/10; print('10 height',h,' shadow',[s for s in [x/100 for x in range(1,500)] if abs(h/6-s/(3+s))<1e-9])
d=F(2,15)/(F(1,10)-F(1,15)); print('13 d',d, d/(d/10-F(4,60)))
r=0.375
for k in range(1,6): print('14',k,2*k*2*math.pi*r, 6*math.pi)
print('15',math.sqrt(49+16-1))
# 18
rem=F(200);kam=F(0);day=0
while rem>0:
    day+=1
    eat=min(F(30),rem); rem-=eat
    if rem<=0: break
    take=min(F(20),rem/4); kam+=take; rem-=take
print('18',kam,float(kam),day)
