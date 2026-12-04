import itertools, math
from fractions import Fraction as F
from sympy import primerange
sols=[]
V=[590,720,840]
for th,fr,sa in itertools.permutations(V):
    if th%8 or sa%6: continue
    p=th//8;q=sa//6
    for a in range(0,50):
        for b in range(1,50):
            if p*a+q*b==fr: sols.append((p,q,a,b))
print('micro',sols)
print('div6',[n for n in range(100,1000) if n%6==0 and all(int(s)%6==0 and len(str(int(s)))==2 for s in [str(n)[1:],str(n)[0]+str(n)[2],str(n)[:2]])])
s='2010'*100
for L in (4,5):
    occ=[s[i:i+L] for i in range(len(s)-L+1) if s[i:i+L]==s[i:i+L][::-1] and s[i]!='0']
    print('pal',L,len(occ),set(occ))
w='ΠΡΟΒΛΗΜΑ'*20; t=list(w)
while len(t)>1: t=t[1::2]
print('letter',t,len(w))
print('sand',[g for g in range(1,60) if 2*g<=25<3*g and 3*g<=35<4*g and 4*g<=52<5*g])
# 5: digits of 541 293 delete two digits (anywhere)
D=[('5',0),('4',0),('1',0),('2',1),('9',1),('3',1)]
res=[]
for c in itertools.combinations(range(6),2):
    a=''.join(D[i][0] for i in range(6) if i not in c and D[i][1]==0); b=''.join(D[i][0] for i in range(6) if i not in c and D[i][1]==1)
    if a and b: res.append((int(a)+int(b),abs(int(a)-int(b)),c,a,b))
print('del max',max(res)); print('del min diff',sorted(res,key=lambda r:r[1])[:3])
res1=[r for r in res if len(r[3])==2 and len(r[4])==2]
print('one each max',max(res1),'min',sorted(res1,key=lambda r:r[1])[:3])
# 7 cube bipartite parity
print('cube', 'black visits',25+3*20,'white',4*20)
print('cards',[(n,10*n+45-2012) for n in range(1,400) if n<=10*n+45-2012<=n+9])
# 11 peach
for P in [(F(25,13),F(60,13)),(F(144,13),F(60,13))]:
    x,y=P
    h1=13*y/x; h2=13*y/(13-x)
    print('peach',P,'diag from A h',h1,'from B h',h2)
print('concert',[(n,130-F(1595,n), 60-n-7) for n in range(1,54) if 1595%n==0 and 130-1595//n>0])
cnt=0
for p in itertools.permutations(range(10),9):
    if p[0]==0 and False: pass
    if not (p[0]<p[1]<p[2]<p[3]): continue
    if math.isqrt(p[3]+p[4]+p[5])**2!=p[3]+p[4]+p[5]: continue
    if math.isqrt(sum(p[5:]))**2!=sum(p[5:]): continue
    if p[8] not in (0,5) or sum(p)%3: continue
    cnt+=1
print('phone',cnt)
print('perf',[(x,y,z) for y in range(1,31) for z in range(1,31) for x in [30-y-z] if x>=1 and 6*y==F(5,2)*z])
z=0
for n in range(1,1000):
    z+=str(n).count('0')
    if z==35: print('zeros',n); break
print('beans',[(r1,r2) for r1 in range(200) for r2 in range(200) if 110+r1==68+r1+r2==87+r2])
pr=list(primerange(2,71))
print('primes',{min(c) for c in itertools.combinations(pr,4) if sum(c)==240})
