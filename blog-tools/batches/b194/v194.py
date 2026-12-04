import itertools,random,math
from fractions import Fraction as F
assert 70**3+105**3==35**4; print('0 ok')
s=[]
for P,O,C,M,U,H in itertools.permutations(range(10),6):
    if P==0 or M==0: continue
    poco=1000*P+100*O+10*C+O; mucho=10000*M+1000*U+100*C+10*H+O
    if 15*poco==mucho: s.append((poco,mucho))
print('2',s)
a=F(1,4);b=F(1,3);c=F(1,2); tot=(a+b+c)/2; print('3',1/(tot-c))
g=F(-3,4); assert g+21+6==5*(g+6); print('5 son age',g)
# 6 doors parity: random multigraph rooms + outside
for _ in range(500):
    n=random.randint(1,8); deg=[0]*(n+1)
    for _ in range(random.randint(0,20)):
        a_,b_=random.sample(range(n+1),2); deg[a_]+=1; deg[b_]+=1
    if all(d%2==0 for d in deg[1:]): assert deg[0]%2==0
print('6 ok')
t=F(16-20,60-72); print('7',20+60*t)
p=1-F(math.comb(5,3),math.comb(7,3)); print('8 friend wins',p)
# 10 Loyd
days='Δευ Τρι Τετ Πεμ Παρ Σαβ Κυρ'.split()
dist=lambda a,b:min((a-b)%7,(b-a)%7)
print('10',[days[T] for T in range(7) if dist(T+3,6)==dist(T-3,6)])
# 11
k=[F(360*j,143) for j in range(143)]; coin=[x for x in k if (12*x)%360==x]
print('11',2*(len(k)-len(coin)))
print('12 digit sum',sum(range(1,10)))
print('13',28+2*math.pi, 6+9>13)
s=[n for n in range(2000,2101) for a_ in range(1,n) if 2*a_*(n-a_)*2==n*(n-1)]; print('14',sorted(set(s)))
print('17 ratio two small/big',2*F(6,12)**2)
print('18',F(10,3)*F(3,F(5,2)))
# 19 mother step 3 units, daughter 2 units, both start right at t=0
both_left=[t for t in range(0,600) if t%3==0 and t%2==0 and (t//3)%2==1 and (t//2)%2==1]
print('19',both_left)
