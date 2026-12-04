import itertools, math, datetime
from fractions import Fraction as F
from collections import deque
pts=['Β','ΒΑ','Α','ΝΑ','Ν','ΝΔ','Δ','ΒΔ']
def eat(start):
    alive=list(range(8));i=alive.index(start);order=[]
    while alive:
        order.append(alive.pop(i))
        if not alive: break
        i=(i+5)%len(alive)
    return order
for s in range(8):
    o=eat(s)
    if o[-1]==0: print(0,'start',pts[s],'order',[pts[k] for k in o])
t0=datetime.datetime(2025,1,1,12,40)
print(1,t0-datetime.timedelta(minutes=212.5/200*60),t0+datetime.timedelta(minutes=20+287.5/200*60))
print(2,[n**3 for n in range(10,22) if n**3<10000 and n%2==0 and len(set(str(n**3)))==4 and n**3%3])
L=math.lcm(9,10,11,12);print(3,L,'weeks',L*7/365.25,'years')
syn=1/(1/89-1/365.25);d0=datetime.date(2010,12,21)
print(4,syn,[d0+datetime.timedelta(days=k*syn) for k in (1,2,3)])
# 6 verify counterexample
kids='ΑΒΓΔ';name={'Α':1,'Β':1,'Γ':2,'Δ':2};sur={'Α':1,'Γ':1,'Β':2,'Δ':2};cl={'Α':1,'Δ':1,'Β':2,'Γ':2}
pairs_ok=all(name[a]==name[b] or sur[a]==sur[b] or cl[a]==cl[b] for a,b in itertools.combinations(kids,2))
triple=any(len({f[x] for x in t})==1 for t in itertools.combinations(kids,3) for f in (name,sur,cl))
print(6,pairs_ok,triple)
# 7 jars
best=(0,None)
for c1 in range(3):
  for c2 in range(3-c1):
    c3=2-c1-c2
    for g1 in range(99):
      for g2 in range(99-g1):
        g3=98-g1-g2
        jars=[(c1,g1),(c2,g2),(c3,g3)]
        if any(c+g==0 for c,g in jars): continue
        p=sum(F(c,c+g) for c,g in jars)/3
        if p>best[0]: best=(p,jars)
print(7,best)
# 9
print(9,min((a+b,a,b) for a in range(0,7) for b in range(0,21) if 36*a+12*b==240 and a+b<=10))
# 10
for m in range(33):
    a=32-m
    if 2*a+m+4==m+32: print(10,'m',m,'a',a,'total',2*a+m+4)
print(12,[x for x in range(1,100) if 500*(1-x/100)**3==108 or abs(500*(1-x/100)**3-108)<1e-9])
print(13,'N',75+25,50+50)
print(14,F(30*10,18))
# 15
for a,b in ((4,9),(1,1),(7,3)):
    s=[a,b]
    for _ in range(8): s.append(s[-1]+s[-2])
    print(15,sum(s),11*s[6],2*s[9]-s[1])
# 17 tennis
sols=set()
def rec(seq,counts):
    if len(seq)==15:
        if counts==[12,11,7]: sols.add(seq[6])
        return
    a,b=seq[-1]
    for w in (a,b):
        out=({0,1,2}-{a,b}).pop()
        g=tuple(sorted((w,out)))
        c=counts[:];c[g[0]]+=1;c[g[1]]+=1
        if all(c[i]<=[12,11,7][i] for i in range(3)): rec(seq+[g],c)
for first in ((0,1),(0,2),(1,2)):
    c=[0,0,0];c[first[0]]+=1;c[first[1]]+=1;rec([first],c)
print(17,sols)
# 19 fathers/daughters BFS
P=['F1','F2','F3','D1','D2','D3']
def safe(group):
    for i in (1,2,3):
        if f'D{i}' in group and f'F{i}' not in group and any(f'F{j}' in group for j in (1,2,3) if j!=i): return False
    return True
start=(frozenset(P),0);goal=(frozenset(),1);prev={start:None};q=deque([start])
while q:
    left,b=q.popleft()
    if (left,b)==goal: break
    side=left if b==0 else frozenset(P)-left
    for k in (1,2):
        for grp in itertools.combinations(sorted(side),k):
            g=set(grp)
            if not safe(g): continue
            nl=left-g if b==0 else left|g
            if safe(nl) and safe(frozenset(P)-nl):
                n=(frozenset(nl),1-b)
                if n not in prev: prev[n]=((left,b),grp);q.append(n)
path=[];s=goal
while prev[s]: s0,g=prev[s];path.append(g);s=s0
print(19,len(path),path[::-1])
