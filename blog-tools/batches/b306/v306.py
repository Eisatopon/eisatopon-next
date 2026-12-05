from sympy import factorint,isprime
from itertools import permutations,product
x=1729; y=sum(map(int,str(x))); print(0,y*int(str(y)[::-1])==x, factorint(int(str(x)[::-1])), sum(p*p for p in factorint(9271))//2)
import math
print(1,2/math.pi, math.pi/4)
# dodeca / icosa in unit sphere
phi=(1+5**.5)/2
a_i=4/math.sqrt(10+2*5**.5); Vi=5*(3+5**.5)/12*a_i**3
a_d=4/(3**.5*(1+5**.5)); Vd=(15+7*5**.5)/4*a_d**3
print(1,Vi/(4/3*math.pi),Vd/(4/3*math.pi))
d=[1,2,4,4,5,5,6,7,8]; print(2,sum(1 for p in set(permutations(d)) if int(''.join(map(str,p[:3])))+int(''.join(map(str,p[3:6])))+int(''.join(map(str,p[6:])))==888)>0)
# 4 Hamiltonian path 4x4 από (0,0) σε (3,3)
def ham(pos,vis):
    if len(vis)==16: return pos==(3,3)
    x,y=pos
    for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
        n=(x+dx,y+dy)
        if 0<=n[0]<4 and 0<=n[1]<4 and n not in vis:
            if ham(n,vis|{n}): return True
    return False
print(4,ham((0,0),{(0,0)}))
# 5 αμφορείς
P=[p for p in range(2,200) if isprime(p)]
sol=[]
for g in P:
  for h in P:
    if h>=g: continue
    for m in P:
      if len({g,h,m})<3 or not isprime(g+h+m) or g+h+m in (g,h,m): continue
      for K in range(2,20):
        for t1 in range(1,10):
          G,H,M=g+t1,h-t1,m
          if H<=0 or G!=K*H: continue
          for t2 in range(1,10):
            H2,M2=H+t2,M-t2
            if M2<=0 or H2!=K*M2: continue
            for t3 in range(1,10):
              G3,M3=G-t3,M2+t3
              if G3>0 and M3==K*G3: sol.append((g+h+m,K,(g,h,m),(G3,H2,M3),(t1,t2,t3)))
print(5,sol[:5],len(sol))
# 6 Ναπολέων
best=None
for n in range(2,400):
  for m in range(1,n):
    a2=m*m+7*n*n; b2=m*m+14*n*n
    if math.isqrt(a2)**2==a2 and math.isqrt(b2)**2==b2:
      best=(m*m+14*n*n,n,m); break
  if best: break
print(6,best)
print(9,[b for b in range(4,1000) if math.isqrt(3*(b*b+b+1))**2==3*(b*b+b+1)][:3])
# 12 καρότα: αλεπού παίρνει τα μισά (άρτιος αριθμός)
res=set()
for start in range(1,200):
  for seq in product('RF',repeat=4):
    c=start; ok=True; zero=False
    for a in seq:
        if a=='R':
            if c==0: ok=False;break
            c-=1
        else:
            if c%2: ok=False;break
            c//=2
        if c==0: zero=True
    if ok and zero: res.add(start)
print(12,sorted(res))
print(13,1/(1/20000/2+1/30000/2)*0+4/(2/20000+2/30000),5/(2/20000+2/30000))
print(15,round(343**(1/3))*2)
print(16,8*9)
X=(10**20-1)//9; Y=(10**10-1)//3; Z=2*(10**10-1)//9; print(17,(X-Y*Y)/Z)
# 18 κωδικός
r=[]
for p in permutations(range(10),6):
    if 0 not in p or p[4]==0: continue
    if any((p[i]%2)==(p[i+1]%2) or abs(p[i]-p[i+1])<3 for i in range(5)): continue
    a,b,c=p[0]*10+p[1],p[2]*10+p[3],p[4]*10+p[5]
    if c and a%c==0 and b%c==0: r.append(''.join(map(str,p)))
print(18,r)
print(14,21-3*2-5)
