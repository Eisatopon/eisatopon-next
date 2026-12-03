from fractions import Fraction as F
import itertools, math
# 0
for S in range(0,60):
    A,B,C,D,E,Fv=S-15,S-16,S-15,S-19,S-13,S-12
    if 11+A+B==S and 14+C+D==S and 5+E+Fv==S: print('0',S,A,B,C,D,E,Fv)
# 1
print('1',math.ceil(math.log(64,3)))
# 2
C,E,Fv,H,N=5,13,31,12,61
D=H-C;I=D+E;L=H+I;K=N-L;G=K-H;B=G-C;A=Fv-B;J=Fv+G;M=J+K;print('2 P=',M+N,dict(A=A,B=B,D=D,G=G))
# 3
print('3',[n for n in range(10,100) if n==7*(n//10+n%10)])
# 4.3
print('4.3',10**9+10**9-1)
# 6
print('6',[(x,y) for x in range(1,30) for y in range(1,30) if x==y+2 and F(x+y,2)**2-F(x-y,2)**2==24])
# 7 hotel
c=[]
for N in range(901,1000):
    if N%2==0 or N%3==0 or N%5==0: continue
    for f in range(2,10):
        for r in range(2,100):
            if N%(f*r)==0 and N//(f*r)>=2: c.append((N,N//(f*r),f,r,f*100+r))
print('7',c)
# 11 cups: simulate linear map find fixed points
import sympy as sp
x=sp.symbols('x0:7');v=list(x)
for i in range(7):
    a=v[i];v=[v[j]+a/6 if j!=i else 0 for j in range(7)]
sol=sp.solve([v[j]-x[j] for j in range(7)]+[sum(x)-42],x,dict=True);print('11',sol)
# 16
print('16',(math.factorial(8)*8)**2)
# 19
print('19',[n for n in range(1,21) if n*(n+1)//2%2==0], 1+2-3+4-5-6+7)
# 14.3
print('14.3',2**29, 'start2 days',29-1+1)
