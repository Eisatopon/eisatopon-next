import itertools,math
from fractions import Fraction as F
s=[d for d in range(10) if sum(int(c)*w for c,w in zip(f'3170{d}4847',range(9,0,-1)))%11==0]; print('1',s)
print('2',[(a,b,F(a*10000+6790+b,7200)) for a in range(1,10) for b in range(10) if (a*10000+6790+b)%72==0])
print('4',[(15*a,a,k,15*a+k,a+k) for a in range(1,13) for k in range(1,200) if 100<15*a<183 and 15*a+k==11*(a+k)])
n=67184; sols=[]
for a in range(1,10):
  for b in range(a,100):
    for c in range(b,100):
      d=a+30
      if c<=d and a*b*c*d==n: sols.append((a,b,c,d))
print('5',sols)
N=(199-177); print('7 games',N-1 if False else [n for n in range(1,100) if 177*n+199==178*(n+1)], 183*23-178*22)
print('8',80+59)
t=math.sqrt(14400/81); print('9',t)
print('12',3*(50+20+10+5)+50)
small=math.pi*(150**2-(50*math.sqrt(2))**2); big=math.pi*(250**2-(150*math.sqrt(2))**2); print('14',small/math.pi,big/math.pi)
print('17',F(18,4)/(1-F(1,2)))
from collections import Counter
tr=[t for t in itertools.combinations_with_replacement(range(1,37),3) if t[0]*t[1]*t[2]==36]
cnt=Counter(sum(t) for t in tr); amb=[t for t in tr if cnt[sum(t)]>1]
print('18',amb,[t for t in amb if t[2]>t[1]])
