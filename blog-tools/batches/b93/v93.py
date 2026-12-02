import math, itertools, random
from fractions import Fraction as F
# 2
print('2',[d for d in range(1,19) if 5*(22-d)>10*(18-d)][:1])
# 3
print('3',[(n*n,(n*n)+1111) for n in range(32,100) if all(c!='9' for c in str(n*n)) and math.isqrt(n*n+1111)**2==n*n+1111])
# 4
print('4',[(a,b,math.isqrt(a*a+b*b)) for a in range(1,100) for b in range(a,100) if math.isqrt(a*a+b*b)**2==a*a+b*b and a*b==2*(a+b+math.isqrt(a*a+b*b))])
# 6
print('6',99999%41, all((int(str(n)[1:]+str(n)[0]))%41==0 for n in range(10004,100000,41) if str(n)[1]!='0' or True))
# 7
def z(n):
    c=0;p=5
    while p<=n: c+=n//p;p*=5
    return c
print('7',z(100),z(10**9))
# 8
best=min(math.ceil(0) for _ in [0])
print('8',min(max(0,N*2//5+N*3//4-N) for N in range(20,2001,20)))
# 10
for X in range(1,10001):
    if (50000-5*X)%1==0:
        Z=50000-5*X
        if Z>0 and X%3==0 and Z%5==0 and Z+X//3==10002: print('10',X,Z)
# 12 brute small analog: minimal max for n elements
def ok(s):
    s=set(s)
    return not any(a+b in s for a,b in itertools.combinations(s,2))
for n in range(2,7):
    M=n
    while not any(ok(c+(M,)) for c in itertools.combinations(range(1,M),n-1)): M+=1
    print('12 n',n,'minmax',M,'2n-2=',2*n-2)
# 14 Farey neighbours of 5/8 with denominators <=99
fr=sorted(set(F(a,b) for b in range(1,100) for a in range(0,b+1)))
i=fr.index(F(5,8));print('14',fr[i-1],fr[i+1])
# 15
print('15',[10*a+b for a in range(1,10) for b in range(10) if F(10*b+a,2)+6==10*a+b])
# 17
print('17',[n for n in range(1,1000) if n%20==0 and n%9==7][:1])
# 0 random check of the 6-circle claim
bad=0
for _ in range(20000):
    C=[(random.uniform(-1,1),random.uniform(-1,1)) for _ in range(6)]
    R=[math.hypot(*c)+random.uniform(1e-6,0.5) for c in C]
    if not any(i!=j and math.hypot(C[i][0]-C[j][0],C[i][1]-C[j][1])<R[j] for i in range(6) for j in range(6)): bad+=1
print('0 bad',bad)
