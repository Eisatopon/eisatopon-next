import math
# 6
print(6,[n for n in range(1,1000) if (lambda s: len(s)==3 and set(s)<= {'6','9'})(str(n+int(str(n)[::-1])))])
# 14 clock swap: leave 3:m1, return 4:m2; hour hand angle in minutes-scale(0..60): H=5h+m/12
from fractions import Fraction as F
for m1n in range(0,60*143):
    m1=F(m1n,143)
    # leave: hour pos 15+m1/12, minute pos m1 ; return: hour pos 20+m2/12 = m1 ; minute m2 = 15+m1/12
    m2=15+m1/12
    if 20+m2/12==m1 and 0<=m2<60: print(14,'leave 3:',m1,float(m1),'return 4:',m2,float(m2)); break
# 15
def need(N):
    p=1;k=0
    while p>0.5: p*=(N-k)/N; k+=1
    return k
print(15,need(365),need(365*24),need(365*24*60))
# 16 rainbow deviation min for k internal reflections, n=4/3
n=4/3
for k in (1,2,3):
    i=math.acos(math.sqrt((n*n-1)/(k*(k+2)))); r=math.asin(math.sin(i)/n)
    D=math.degrees(2*(i-r)+k*(math.pi-2*r)) % 360
    print(16,k,round(D,1),'angle from antisolar',round(180-D,1) if D<=180 else round(D-180,1))
# 17
for N in (1,2,3,10): print(17,N,sum(F(1,2*k-1) for k in range(1,N+1)))
