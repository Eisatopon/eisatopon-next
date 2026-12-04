import math, itertools
from fractions import Fraction as F
# 0
for N in range(1,1000):
    a=N//3+1; b=3*N//10+1; c=4*N//11+1
    if a+b+c<=N: print('#0',N,a,b,c); break
# 1
print('#1 stopped at real',F(240,40),'h; now',F(240,40)+4)
# 2
print('#2',[(A,B,C,D,A+B+C+D) for A,B,C,D in itertools.product(range(10),repeat=4) if A and 1110*A+111*B+11*C+D==1374])
# 3
u=F(120,160); print('#3',140-140*u)
# 5
print('#5',1/(F(1,20)+F(1,30)))
# 7
print('#7',24*75/40)
# 8
for A,B,C in itertools.product([0,1],repeat=3):  # 1=guilty
    s1=(A==1) or (B==1 and C==1)
    s2=(B==0) or (C==0)
    s3=(A==0) or (B==1)
    if s1 and s2 and s3: print('#8 guilty A,B,C =',A,B,C)
# 9
print('#9',[y for y in (30,32,36,40,44) if y>40])
# 10,14,15
print('#14',(435+7)//2,(435-7)//2,(435+7)//2-32+5,(435-7)//2+32-5)
print('#15',[(x,y) for x in range(10) for y in range(10) if 2012-(1900+10*x+y)==1+9+x+y and 2003-(1900+10*y+x)==1+9+x+y])
# 16 Steinhaus: center (sqrt2,1/3): distinct distances -> every n achievable
cx,cy=math.sqrt(2),1/3
d=sorted(math.hypot(i-cx,j-cy) for i in range(-40,43) for j in range(-40,41))
gaps=min(d[k+1]-d[k] for k in range(2000))
print('#16 min gap among first 2000 distances',gaps)
# 19
v=F(73,2); D=10*v-45; print('#19',D, 8*v+28, D/v, float(D/v)*60)
