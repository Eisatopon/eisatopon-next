from itertools import product
from fractions import Fraction as F
import itertools,random,math
# 0 cookies: eaten 15 choc, 3 plain; order K,T,L,M,S
sol=[]
for p in product(range(4),repeat=5):
  if sum(p)!=3: continue
  for c in product(range(16),repeat=5):
    if sum(c)!=15: continue
    K,T,L,M,S=range(5)
    if any(p[i]+c[i]<1 for i in range(5)): continue
    if c[K]!=0: continue
    if c[L]!=2*p[L]: continue
    if p[S]+c[S]+p[M]+c[M]!=p[L]+c[L]+p[K]+c[K]: continue
    if not c[S]>c[M]: continue
    sol.append((p,c))
print('0 cookies',len(sol),sol[:5])
# 1 bears: simulate recursive construction for n up to 12
def run(n):
  a=[2**i for i in range(n)];ops=[0]
  def op(i,j):
    s=a[i]+a[j];a[i]=a[j]=s//2;ops[0]+=1
  def red(i,ones):  # reduce bear i (power of 2) to 1 using indices in ones (all 1)
    if a[i]==1: return
    p=ones[0];op(i,p)
    red(i,ones[1:]);red(p,[i]+ones[1:])
  for j in range(1,n): red(j,list(range(j)))
  return a
for n in range(2,13): assert run(n)==[1]*n
print('1 bears ok')
# 2 gravel
print('2 gravel',3200*sum(0.6*0.4**k*0.9**k for k in range(200)))
# 3
a=[3,5]
while len(a)<2018: a.append(a[-1]-a[-2])
print('3a',a[2017],'3b',(99+2)**2-99**2,'3c',sum(F(1,k*(k+1)) for k in range(1,100)))
# 4 trains
T=['0632','0643','0650','0717','0746','0819','0832','0917','0919','0950']
h=lambda t:t[:2];m=lambda t:t[2:]
s1=[t for t in T if all(sum(m(u)==m(v) for v in T)>1 for u in T if h(u)==h(t))]
s2=[t for t in s1 if sum(m(u)==m(t) for u in s1)==1]
s3=[t for t in s2 if sum(h(u)==h(t) for u in s2)==1]
print('4 trains',s1,s2,s3)
# 7
x=F(32);seq=[]
while x.denominator==1: seq.append(int(x));x=x*3/2
print('7',seq,sum(seq))
# 8
print('8',F(18,38)-F(20,38),float(F(18,38)-F(20,38)))
# 9 santa: simulate
cnt=0;N=200000
for _ in range(N):
  hat=['A','M','K']
  def draw(me):
    while True:
      c=random.choice(hat)
      if c!=me or len(hat)==1: hat.remove(c);return c
  draw('A');draw('M');cnt+=(hat[0]=='K')
print('9',cnt/N)
# 10 boats numeric
TA,TB=35,25
def posA(t): t%= 2*TA; return t/TA if t<TA else 2-t/TA
def posB(t):
  if t<5: return 1
  t=(t-5)%(2*TB); return 1-t/TB if t<TB else t/TB-1
ts=[k/1000 for k in range(5000,60000)]
meet=[t for t,u in zip(ts,ts[1:]) if (posA(t)-posB(t))*(posA(u)-posB(u))<=0]
print('10 meetings',meet[:4],[posA(t) for t in meet[:2]])
# 11
print('11 area', max(0.5*2*3*math.sin(t) for t in [k*math.pi/2000 for k in range(2001)]), math.sqrt(13))
# 14 game
from functools import lru_cache
@lru_cache(None)
def win(n,o):  # o: Odysseus to move; returns True if Odysseus wins
  if n==0: return None
  if o:
    mv=[n-k for k in (1,3) if k<=n]
    return any(k==n or win(n-k,False) for k in (1,3) if k<=n)
  else:
    if n==1: return win(1,True)
    return not any(k==n or (win(n-k,True)==False) for k in (2,4) if k<=n)
for n in (15,16): print('14',n,'O first ->Odys wins',win(n,True),'P first ->Odys wins',win(n,False))
# 15
ys=[y for y in range(2015,10000) if y//100+y%100==(y//10)%100]
print('15',ys[:2],sum(ys[:2]))
# 16 robots random phases
for trial in range(300):
  Ns=[1];
  for _ in range(random.randint(1,4)): Ns.append(Ns[-1]*random.uniform(3,4))
  ph=[random.uniform(0,2*n) for n in Ns]
  big=Ns[-1];found=False
  t=0
  while t<4*big:
    if all(((t+p)%(2*n))>=n for n,p in zip(Ns,ph)): found=True;break
    t+=Ns[0]/50
  assert found
print('16 ok')
# 17 cinderella small n exhaustive
def surv(n,edges):
  alive=set(range(n));adj={i:set() for i in range(n)}
  for a,b in edges: adj[a].add(b);adj[b].add(a)
  for k in range(1,n+1):
    rem={v for v in alive if len(adj[v]&alive)==k-1}
    alive-=rem
  return len(alive)
for n in range(3,7):
  E=list(itertools.combinations(range(n),2));best=0
  for mask in range(1<<len(E)):
    best=max(best,surv(n,[E[i] for i in range(len(E)) if mask>>i&1]))
  print('17 n',n,best)
# 19 wheel
print('19',3*math.pi/2)
