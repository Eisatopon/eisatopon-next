import itertools, math
from fractions import Fraction as F
days=['Δε','Τρ','Τε','Πε','Πα','Σα','Κυ']
cd=lambda a,b:min((a-b)%7,(b-a)%7)
print('#0',[days[d] for d in range(7) if cd(d,6)==cd(d,3)])
# 3 cube: opposite pairs (0,1),(2,3),(4,5)
best=None
for s in itertools.combinations(range(1,20),6):
    if sum(s)>=(best[0] if best else 99): continue
    for p in itertools.permutations(s):
        ok=all(math.gcd(p[i],p[j])==1 for i in range(6) for j in range(6) if i<j and i//2!=j//2)
        if ok: best=(sum(s),p); break
print('#3',best)
print('#4',F(1,8))
print('#5',[n+49 for n in range(1,200) if 50*n+1225==4475])
# 6 backwards
a=[24,24,24]
for loser in (2,1,0):
    b=[x/2 if i!=loser else 0 for i,x in enumerate(a)]; b[loser]=a[loser]+sum(x/2 for i,x in enumerate(a) if i!=loser); a=b
print('#6',a)
# 8
s2=math.sqrt(2); P=[(0,0),(1,1),(s2,2-s2),(s2,0)]
print('#8',sum(math.dist(P[i],P[(i+1)%4]) for i in range(4)))
print('#11',[p for p in range(400,20000) if 106*(p-400)==100*(p-40)])
print('#12',[(b,a) for b in range(7,41) for a in range(0,25) if 12*b+20*a==480], max(a for b in range(7,41) for a in range(25) if 12*b+20*a<=480))
# 14
sol=[]
for N in range(21,200):
    for C in range(1,20000):
        if C%N==0 and C%(N-4)==0 and C%(N-6)==0 and C//(N-6)-C//(N-4)==3: sol.append((N,C,C//(N-6)))
print('#14',sol)
print('#15',600/20-600/25,600/25-600/30)
print('#16',2001*2002*2003//3, sum(k*(k+1) for k in range(1,2002)))
print('#17',[(n,k) for n in range(2,20) for k in range(1,50) if n*(k-n)==k+n])
print('#18',[x for x in range(8600,8700) if x%60==0])
