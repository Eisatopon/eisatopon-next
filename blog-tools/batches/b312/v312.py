from fractions import Fraction as F
import math,sympy as sp
x=1
while True:
    y2=13*x*x+1; y=math.isqrt(y2)
    if y*y==y2: print(5,x,y,13*x*x); break
    x+=1
# 6
k=sp.symbols('k',positive=True); M=5*k; W=11*k
w1=W-M; m1=0; w2=M; m2=M
a=w1+m1; w1+= (w2/(w2+m2))*a; m1+=(m2/(w2+m2))*a; t=w2+m2-a; w2,m2=w2*t/(w2+m2),m2*t/(w2+m2)
b=w2+m2; f=b/(w1+m1); w2+=w1*f; m2+=m1*f; w1-=w1*f; m1-=m1*f
kk=sp.solve(sp.Eq(w2-m2,1),k)[0]; print(6,sp.nsimplify((w1-m1).subs(k,kk)),sp.nsimplify((w1+m1).subs(k,kk)),sp.nsimplify((w2+m2).subs(k,kk)))
u,v=sp.symbols('u v',positive=True)
s=sp.solve([sp.Eq(440/u+20/(F(3,2)*u),420/v), sp.Eq(440/u+440/(F(3,2)*u)+F(1,2),440/v+440/(F(3,2)*v))],[u,v],dict=True)
for d in s: print(7,d, sp.nsimplify(440/d[u]+440/(F(3,2)*d[u])))
print(10,[(x,10*x,(200-21*x)//5) for x in range(1,10) if (200-21*x)%5==0 and 200-21*x>=0])
print(17,[''.join(map(str,range(1,101))).count(c) for c in '013'])
print(18,[n for n in range(1,100) if n*(n+2)==288])
