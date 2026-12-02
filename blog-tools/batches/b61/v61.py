import itertools,datetime
from fractions import Fraction as F
# 0
N=10**6;tot=N*N;om=sum(2*k-1 for k in [2**i for i in range(1,21)] if k<=N);print('0',tot-om,om)
# 3
print('3',F(3,2)*12/2/1)  # days: 1 hen 1 egg per 1.5 day -> 6 eggs * 1.5
# 4
print('4',85204%400,datetime.date(2004,10,10).strftime('%A'),(85204-2004)%400)
# 5
t=0;pos=0
while True:
  if pos+36>=127: t+= (127-pos)/12; break
  pos+=36-15;t+=6
print('5',t,F(round(t*6),6))
# 7 squares in 5x5 grid points
P=[(x,y) for x in range(5) for y in range(5)];S=set(P);c=0
for a in P:
  for b in P:
    if a<b:
      dx,dy=b[0]-a[0],b[1]-a[1]
      c3=(b[0]-dy,b[1]+dx);d=(a[0]-dy,a[1]+dx)
      if c3 in S and d in S:c+=1
print('7',c//2)
# 8 coconuts
for n in range(1,100000):
  x=n;ok=True
  for i in range(5):
    if x%5!=1: ok=False;break
    x=(x-1)//5*4
  if ok and x%5==1: print('8',n);break
# fractions puzzles: digits 1-9 each once
def solve(tmpl):
  # tmpl: list of 9 slots, given digits or None, expression fn
  pass
def run(name,given,f):
  rest=[d for d in range(1,10) if d not in given.values()]
  slots=[i for i in range(9) if i not in given]
  sols=[]
  for p in itertools.permutations(rest):
    v=dict(given);v.update(zip(slots,p))
    if f(v)==1: sols.append([v[i] for i in range(9)])
  print(name,sols)
# 9: a/(b*c)+d/(e*f)-g/(h*i)=1
fx=lambda v:F(v[0],v[1]*v[2])+F(v[3],v[4]*v[5])-F(v[6],v[7]*v[8])
run('9',{0:5,1:1,4:2,5:4,6:9,8:6},fx)
run('11',{0:5,2:4,3:6,6:7,7:3},fx)
run('19',{0:6,4:4,5:1,6:5},fx)
# 10
print('10',[(x,y,z) for x in range(14) for y in range(13) for z in range(12) if 28*x+30*y+31*z==365])
# 14
d=lambda n:sum(1 for k in range(1,n+1) if n%k==0)
m=max(d(n) for n in range(100,1000));print('14',m,[n for n in range(100,1000) if d(n)==m])
# 15 fly
pk=40.0;pi=0.0;fly=pi;t=0;dist=0;dirn=1  # Ioanna at 0 moving +17, Katerina at 40 moving -23
K=lambda t:40-23*t;I=lambda t:17*t
f=F(0);tt=F(0);dist=F(0);toK=True
for it in range(200):
  if toK:  # fly at pos f moving +40; meets K: f+40s = 40-23(tt+s)
    s=(40-23*tt-f)/(40+23)
    f+=40*s;dist+=40*s;tt+=s
  else:
    s=(f-17*tt)/(30+17)
    f-=30*s;dist+=30*s;tt+=s
  toK=not toK
print('15',float(dist),float(tt))
# 17 parenthesizations
toks=[2,2,3,3,4,4,5,5];ops=['/','-','/','-','/','-','/']
from functools import lru_cache
@lru_cache(None)
def vals(i,j):
  if i==j: return {F(toks[i])}
  r=set()
  for k in range(i,j):
    for a in vals(i,k):
      for b in vals(k+1,j):
        o=ops[k]
        if o=='-': r.add(a-b)
        elif b!=0: r.add(a/b)
  return frozenset(r)
V=vals(0,7);print('17',max(V),sorted(v for v in V if v>39))
# 18 999
c=0;ex=None
for p in itertools.permutations(range(1,10)):
  if 100*(p[0]+p[3]+p[6])+10*(p[1]+p[4]+p[7])+p[2]+p[5]+p[8]==999:
    c+=1; ex=ex or p
print('18',c,ex)
