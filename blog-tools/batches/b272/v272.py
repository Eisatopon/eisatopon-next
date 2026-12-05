from fractions import Fraction as F
from itertools import product
import math, random, datetime
import numpy as np
from scipy.optimize import minimize
# 0 φύλλο: σελίδες p (περιττή), p+1
print('0',[(n,p,p+1) for n in range(2,400) for p in range(1,n,2) if n*(n+1)//2-(2*p+1)==15000])
# 2
ok=lambda f:all(abs(f(*[random.uniform(-9,9) for _ in range(3)]))<1e-9 for _ in range(100))
m=lambda a,b:(a+b)/2
print('2',ok(lambda x,y,z:m(x,y+z)-(m(x,y)+m(x,z))),ok(lambda x,y,z:x+m(y,z)-m(x+y,x+z)),ok(lambda x,y,z:m(x,m(y,z))-m(m(x,y),m(x,z))))
# 3
N=10**6; u=np.sort(np.random.rand(N,2),axis=1); a,b,c=u[:,0],u[:,1]-u[:,0],1-u[:,1]
print('3',np.mean((a<.5)&(b<.5)&(c<.5)))
# 4: v=60+20t/3 km/h, πάνω από 70 για t>1.5
from scipy.integrate import quad
print('4',quad(lambda t:60+20*t/3,1.5,3)[0])
# 5
print('5',F(5)-F(8,3),F(3)-F(8,3))
# 6
v=579
for k in range(569,8,-10): v=v*k-2
print('6',v%100)
# 7
print('7',1-math.sqrt(F(1,4)))
# 8
print('8',[n for n in range(1,1000) if F(1800,n)-F(1800,n+30)==3])
# 9
t=F(3)/F(4,5); print('9',t, 1-t/5==4*(1-t/4))
# 10 σκάλα: χρόνος = floor(N/k)+N%k
def tm(N,k): return N//k+N%k
print('10',[N for N in range(1,200) if tm(N,3)<tm(N,4) and tm(N,3)<tm(N,5)][:5])
# 11 τείχος: όρθιο ισοσκελές ορθογώνιο τρίγωνο πάνω στη διαγώνιο BD
A=np.array([0,0,0.]);B=np.array([1,0,0.]);C=np.array([1,1,0.]);D=np.array([0,1,0.])
M=(B+D)/2; P=M+np.array([0,0,math.sqrt(2)/2])  # κορυφή, BP=DP=1
def L(x):
    u,t,w=x
    X1=B+u*(D-B); X2=B+t*(P-B); X3=B+w*(D-B)
    return np.linalg.norm(X1-A)+np.linalg.norm(X2-X1)+np.linalg.norm(X3-X2)+np.linalg.norm(C-X3)
best=min(minimize(L,np.random.rand(3),bounds=[(0,1)]*3).fun for _ in range(50))
print('11 πάνω από το τείχος',best,'γύρω από την άκρη',2.0, 'BP',np.linalg.norm(P-B))
# 12
print('12',datetime.date(2045,1,23).strftime('%A'))
# 13
a=next(a for a in range(1,100) if (a+1)%2==0 and a%3==0 and a%5==0)
b=next(b for b in range(1,100) if b%2==0 and (b+1)%3==0 and b%5==0)
c=next(c for c in range(1,100) if c%2==0 and c%3==0 and (c+1)%5==0)
print('13',a,b,c)
# 14 προσομοίωση έντομα
for n in (3,4,6):
    pts=np.array([[math.cos(2*math.pi*k/n),math.sin(2*math.pi*k/n)] for k in range(n)])/ (2*math.sin(math.pi/n))
    dist=0;h=1e-4
    while np.linalg.norm(pts[0]-pts[1])>1e-4:
        d=np.roll(pts,-1,axis=0)-pts; d/=np.linalg.norm(d,axis=1)[:,None]; pts=pts+h*d; dist+=h
    print('14',n,round(dist,3),1/(1-math.cos(2*math.pi/n)))
# 15 καθαρός(Κ)/εφαρμοσμένος, λογικός(Λ)/παράφρων: δήλωση αληθής ⇔ (καθαρός==λογικός)
names=['Άλκηστη','Βύρων','Χαρίλαος','Δωροθέα']
sols=[]
for pure,sane in product(product([1,0],repeat=4),repeat=2):
    T=lambda i,s:(s==(pure[i]==sane[i]))
    st=[T(0,not sane[0]),T(1,pure[1]),T(2,not pure[2]),T(3,sane[3]),T(0,pure[2]),T(1,not sane[3]),T(2,not pure[1]),T(3,sane[2])]
    if all(st): sols.append((pure,sane))
print('15',sols)
# 16
print('16',F(5)/(F(2,42000)+F(2,58000)))
# 17
cnt=0
for a,b,c,d in product(range(2),range(4),range(12),range(34)):
    if 81*a+27*b+9*c+3*d<=100: cnt+=1
print('17',cnt)
# 18
print('18',[math.comb(10,k) for k in range(2,11)],sum(math.comb(10,k) for k in range(2,11)))
# 19 κέρματα
best=(0,None)
for q,dm,n,p in product(range(4),range(10),range(20),range(100)):
    tot=25*q+10*dm+5*n+p
    if tot<=best[0]: continue
    if any(25*a+10*b+5*c+d==100 for a in range(q+1) for b in range(dm+1) for c in range(n+1) for d in [100-25*a-10*b-5*c] if 0<=d<=p): continue
    best=(tot,(q,dm,n,p))
print('19',best)
