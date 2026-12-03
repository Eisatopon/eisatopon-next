import itertools
def kings(n):
    cells=[(i,j) for i in range(n) for j in range(n)]
    adj=lambda a,b:max(abs(a[0]-b[0]),abs(a[1]-b[1]))<=1
    return sum(1 for c in itertools.combinations(cells,3) if not any(adj(a,b) for a,b in itertools.combinations(c,2)))
print('2',kings(3),kings(8))
# 3 last digit sum of squares a..b inclusive; check example 2..9
def ld(a,b):
    # sum of squares mod 10 has period 10 in n
    per=[n*n%10 for n in range(10)]
    s=0
    N=b-a+1; full=N//10
    s=full*sum(per)
    for n in range(a+full*10,b+1): s+=n*n
    return s%10
print('3',ld(2,9),ld(222222222,999999999), (sum(n*n for n in range(2,10)))%10)
# check formula with direct closed form
f=lambda n:n*(n+1)*(2*n+1)//6
print('3b',(f(999999999)-f(222222221))%10)
# 5
S5=[(c,d,t,b) for c in range(1,33) for d in range(1,33) for t in range(1,33) for b in range(1,33) if c+2*d==d+t+2*b and d+t==2*b and c-2==d+t and c+2*d+d+t+2*b==32]
print('5',S5)
S6=[]
for c in range(1,93):
 for b in range(1,93):
  for s in range(1,47):
   for h in range(1,47):
    if b+2*s!=2*h: continue
    for d in range(1,93):
     t=c-d
     if t<1: continue
     if d+2*b!=t+2*c: continue
     if c+b+2*s+2*h!=d+2*b+t+2*c: continue
     if c+b+2*s+2*h+d+2*b+t+2*c!=92: continue
     S6.append(dict(c=c,b=b,s=s,h=h,d=d,t=t))
print('6',S6)
# parity check for 0
import random
ok=True
for _ in range(2000):
    w=[10]*25+[random.choice([9,11]) for _ in range(25)];random.shuffle(w)
    ch=w[0];rest=w[1:];L,R=rest[:24],rest[24:]
    diff=abs(sum(L)-sum(R))
    if (diff%2==1)!=(ch==10): ok=False
print('0',ok)
print('7',9*9+1,'8',1*8,'10',26*2,'12',486*3//2,'14',int(str(72)[::-1]),'16',36,216,'17',101*7)
x=120;seq=[x]
for _ in range(7): x+=sum(map(int,str(x)));seq.append(x)
print('19',seq)
import math
print('15',all(sum(math.factorial(k)*k for k in range(1,n+1))==math.factorial(n+1)-1 for n in range(1,30)))
