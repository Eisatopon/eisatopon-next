import itertools,random,math
from fractions import Fraction as F
def cross(nums,op_h,op_v):
    sols=set()
    for p in itertools.permutations(nums):
        top,shared,bot=p[0],p[1],p[2]; h=[p[3],shared,p[4],p[5]]  # row: left, shared, r1, r2
        V=[top,shared,bot]
        if op_h(h)==op_v(V): sols.add((frozenset([top,bot]),shared,frozenset([p[3],p[4],p[5]])))
    return sols
prod=lambda l:math.prod(l)
print('22',cross([10,12,20,25,50,1],prod,prod))
print('23',cross([-2,-3,-4,5,10,19],sum,prod))
print('24',cross([-1,-2,3,-4,5,-6],prod,prod))
# 26
L=[n for n in range(1,1001) if sum(map(int,str(n)))==4]
isp=lambda n:n>1 and all(n%d for d in range(2,int(n**.5)+1))
print('26',L,[n for n in L if isp(n)])
print('27',[n for n in range(2,40) if n*(n-1)//2==120])
# 28
row=[F(1,4),F(4,3),F(3,5),F(5,2),F(2,5),F(5,3),F(3,4),F(4,1)]
print('28',[str(x) for r in row for x in (F(r.numerator,r.numerator+r.denominator),F(r.numerator+r.denominator,r.denominator))])
# 29 random search intersections triangle vs quadrilateral (simple)
def inter(p1,p2,p3,p4):
    d=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return d(p1,p2,p3)*d(p1,p2,p4)<0 and d(p3,p4,p1)*d(p3,p4,p2)<0
def simple(q):
    e=[(q[i],q[(i+1)%4]) for i in range(4)]
    return not inter(*e[0],*e[2]) and not inter(*e[1],*e[3])
best=0;random.seed(1)
for _ in range(300000):
    t=[(random.random(),random.random()) for _ in range(3)];q=[(random.random(),random.random()) for _ in range(4)]
    if not simple(q): continue
    n=sum(inter(t[i],t[(i+1)%3],q[j],q[(j+1)%4]) for i in range(3) for j in range(4))
    if n>best: best=n;bt=(t,q)
print('29 max found',best)
# 30
b=F(35)/F(14,10);print('30 baby',b,'dog',b*F(4,10),'mother',170-b-b*F(4,10))
# 32
h=F(6)*2/10;s=F(3)*h/(6-h);print('32',h,s)
# 34
w=[50];m=[50]
for k in range(2,6): m.append(m[-1]+1); w.append(m[-1]*k-sum(w))
print('34',w)
print('36',(3*6-12+4)+(9+4*3+1))
print('37',[(a,26-a) for a in range(27) if 5*a+3*(26-a)==100])
ang=lambda h,mi:min(abs(30*h+0.5*mi-6*mi)%360,360-abs(30*h+0.5*mi-6*mi)%360)
print('38',ang(9,15),ang(1,0),ang(1,35))
print('39',min(n for n in range(100,1000) if sum(map(int,str(n)))==13))
