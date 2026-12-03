import math, numpy as np
from scipy.optimize import brentq
R=100
def area(r):  # intersection area of circle radius R centered 0 and circle radius r centered at distance R
    d=R
    a1=r*r*math.acos((d*d+r*r-R*R)/(2*d*r)); a2=R*R*math.acos((d*d+R*R-r*r)/(2*d*R))
    a3=0.5*math.sqrt((-d+r+R)*(d+r-R)*(d-r+R)*(d+r+R)); return a1+a2-a3
r=brentq(lambda r:area(r)-math.pi*R*R/2,1,199); print('goat',r)
# Monte Carlo check
rng=np.random.default_rng(1); P=rng.uniform(-100,100,(4_000_000,2)); P=P[(P**2).sum(1)<=1e4]
print('mc frac',(((P[:,0]-100)**2+P[:,1]**2)<=r*r).mean())
print('cube',1/(3*math.sqrt(3)), math.sqrt(3)/9)
print('rain',[D for D in range(1,30) for m in range(8) if (D-(7-m))==5 and D-m==6])
print('sec/year',365*86400,'hours/century',36525*24)
n=1000; A=np.zeros((n,n))
for i in range(n): A[i,i]=2; A[i,(i-1)%n]-=1; A[i,(i+1)%n]-=1
print('rank',np.linalg.matrix_rank(A))
print('perfect',[n for n in range(2,10000) if sum(d for d in range(1,n) if n%d==0)==n][:4], [2**(p-1)*(2**p-1) for p in (2,3,5,7,13,17,19)])
print('fish',[w for w in range(1,100) if w==10+w/2])
print('vowels',7/24,1/6)
print('fact',math.factorial(math.factorial(0)*3))
H=lambda k:sum(1/i for i in range(1,k+1)); print('overhang d/2*H',[round(0.5*H(k),3) for k in (4,10,100,10000)])
