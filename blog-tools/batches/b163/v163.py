import itertools,math
from fractions import Fraction as F
import numpy as np
# 3 insect: triangle C=(0,0),A=(4,0),B=(0,3)
P=np.array([0.,0.]); sides=[(np.array([0.,0.]),np.array([4.,0.])),(np.array([0.,0.]),np.array([0.,3.])),(np.array([4.,0.]),np.array([0.,3.]))]
def foot(p,a,b):
    d=b-a; t=np.dot(p-a,d)/np.dot(d,d); return a+t*d
cur=None; tot=0
for it in range(200):
    opts=[(np.linalg.norm(foot(P,a,b)-P),i) for i,(a,b) in enumerate(sides) if i!=cur and np.linalg.norm(foot(P,a,b)-P)>1e-12]
    if it==0: opts=[(np.linalg.norm(foot(P,*sides[2])-P),2)]
    dist,i=min(opts); P=foot(P,*sides[i]); tot+=dist; cur=i
print('insect',tot)
# 4 ant: hitting time on cycle 6 from 1
import numpy as np
n=6; A=np.zeros((5,5)); b=np.ones(5)
for s in range(1,6):
    A[s-1,s-1]=1
    for t in (s-1,s+1):
        t%=6
        if t!=0: A[s-1,t-1]-=0.5
print('ant',np.linalg.solve(A,b)[0])
print('cards',[(n,10*n+45-2012) for n in range(1,1000) if n<=10*n+45-2012<=n+9])
print('ab',55*45)
# 11 beans
print('beans x,y', [(x,y) for x in range(200) for y in range(200) if 110+x==68+x+y==87+y])
z=0;n=0
while True:
    n+=1; z+=str(n).count('0')
    if z==35: print('zeros last',n, 'next has zero?', '0' in str(n+1)); break
# 13 students
for n in range(-20,30):
    row=[n+5,n+1,n+2,n+6,n+3,n+4,n]
    i=row.index(n+6)
    if any(2*row[j]==n+6 for j in (i-1,i+1)): print('students n',n,list(range(n,n+7)))
# 14
for N in range(1,100000):
    r1=F(14,100)*N; r2=F(25,100)*r1; w=F(8,100)*r2
    if r1.denominator==1 and r2.denominator==1 and w.denominator==1: print('contest',N,r1,r2,w); break
# 18
def tri(a,b,c): return a+b>c and a+c>b and b+c>a
def tall(a,b,c): return a+b==4*c or a+c==4*b or b+c==4*a
def low(a,b,c): return a*b==2*c or a*c==2*b or b*c==2*a
T=[t for t in itertools.combinations_with_replacement(range(1,200),3) if tri(*t)]
print('tall6',[t for t in T if 6 in t and tall(*t)])
print('low6',[t for t in T if 6 in t and low(*t)])
print('both4',[t for t in T if 4 in t and tall(*t) and low(*t)])
