import itertools,random,math
from fractions import Fraction as F
from collections import Counter,defaultdict
# 0
G=20
for bad in range(10):
    w=sum((i+1)*(G-(i==bad)) for i in range(10)); assert 55*G-w==bad+1
print('0 ok')
# 1 barrels: each son 7 barrels and 3.5 full worth of wine
sols=[]
for a in itertools.product(range(8),repeat=3):  # full per son
  if sum(a)!=7: continue
  for b in itertools.product(range(8),repeat=3):
    if sum(b)!=7: continue
    if all(2*a[i]+b[i]==7 for i in range(3)):
      c=[7-a[i]-b[i] for i in range(3)]
      if all(x>=0 for x in c): sols.append(tuple(sorted(zip(a,b,c))))
print('1',sorted(set(sols)))
# 2 Freudenthal
pairs=[(x,y) for x in range(2,100) for y in range(x+1,100) if x+y<=100]
byP=defaultdict(list); byS=defaultdict(list)
for p in pairs: byP[p[0]*p[1]].append(p); byS[sum(p)].append(p)
s1={s for s,l in byS.items() if all(len(byP[x*y])>1 for x,y in l)}
c2=[p for p in pairs if sum(p) in s1]
p2=defaultdict(list)
for p in c2: p2[p[0]*p[1]].append(p)
c2=[p for p in c2 if len(p2[p[0]*p[1]])==1]
s3=defaultdict(list)
for p in c2: s3[sum(p)].append(p)
ans=[l[0] for l in s3.values() if len(l)==1]; print('2',ans); assert ans==[(4,13)]
# 3 clock cut by two non-crossing straight lines: two arcs + middle (rest)
arcs=[]
for st in range(12):
    for L in range(1,12):
        a=[(st+i)%12+1 for i in range(L)]
        if sum(a)==26: arcs.append(frozenset(a))
res=set()
for A,B in itertools.combinations(set(arcs),2):
    if A&B: continue
    rest=frozenset(range(1,13))-A-B
    res.add(frozenset([A,B,rest]))
print('3',[[sorted(x) for x in r] for r in res])
# 5 horses: simulate 7-race strategy
def strat(sp):
    groups=[sorted(range(5*g,5*g+5),key=lambda h:-sp[h]) for g in range(5)]
    winners=sorted(range(5),key=lambda g:-sp[groups[g][0]])
    g1,g2,g3=winners[:3]
    cand=[groups[g1][1],groups[g1][2],groups[g2][0],groups[g2][1],groups[g3][0]]
    r=sorted(cand,key=lambda h:-sp[h])
    return [groups[g1][0],r[0],r[1]]
for _ in range(3000):
    sp=random.sample(range(1000),25); assert strat(sp)==sorted(range(25),key=lambda h:-sp[h])[:3]
print('5 ok 7 races')
# 6 hats: 3 red 2 blue
worlds=[w for w in itertools.product('RB',repeat=3) if w.count('B')<=2]
def knows(i,ws,w):
    poss={v[i] for v in ws if all(v[j]==w[j] for j in range(3) if j!=i)}
    return len(poss)==1
W=[w for w in worlds if not knows(0,worlds,w)]
W2=[w for w in W if not knows(1,W,w)]
W3=[w for w in W2 if knows(2,W2,w)]
print('6',{w[2] for w in W3}, len(W3)==len(W2)); assert {w[2] for w in W3}=={'R'}
# 7 tigers: eaten(n) = not eaten(n-1)
e={1:True}
for n in range(2,101): e[n]=not e[n-1]
print('7 sheep eaten with 100?',e[100]); assert e[100]==False
# 9 search n with product of divisors having exactly 42 trailing zeros
def tz(n):
    d=sum(1 for k in range(1,int(n**.5)+1) if n%k==0 for _ in ([0] if k*k==n else [0,0]))
    v2=0;m=n
    while m%2==0:m//=2;v2+=1
    v5=0;m=n
    while m%5==0:m//=5;v5+=1
    # exponent of n in product = d/2 ; trailing zeros = min(v2*d,v5*d)/2
    return min(v2*d,v5*d)//2 if min(v2*d,v5*d)%2==0 else None, d
ex=[n for n in range(1,200000) if tz(n)[0]==42][:5]; print('9',ex)
n=ex[0]; prod=1
for k in range(1,n+1):
    if n%k==0: prod*=k
s=str(prod); print('9 check',len(s)-len(s.rstrip('0'))); assert len(s)-len(s.rstrip('0'))==42
# 10 coloring 2x2x2 blocks
col=lambda x,y,z:(x//2+y//2+z//2)%2
cnt=Counter(col(x,y,z) for x in range(6) for y in range(6) for z in range(6)); print('10',cnt)
for x,y,z in itertools.product(range(6),repeat=3):
    for d in range(3):
        cells=[(x+i*(d==0),y+i*(d==1),z+i*(d==2)) for i in range(4)]
        if all(max(c)<6 for c in cells): assert sum(col(*c) for c in cells)==2
print('10 max bricks', 2*min(cnt.values())//4)
# 12 students
s=[]
for T in range(32):
  for L in range(32-T):
    A=31-T-L
    for a1 in range(A+1):   # alternators starting with truth
        a2=A-a1
        q1=T+L+a2   # truth->yes, liar->yes, alt truth first: "yes"? alternator truthfully says no ; lie first: yes
        q1=T+L+a2
        q2=L+a2   # 2nd: truthful no; liar yes; alt(t,l): lie -> no ; alt(l,t): truth-> yes
        q2=L+a2
        q3=a2     # 3rd: truthful no; liar no(lie->"no"); alt(t,l,t): truth->no; alt(l,t,l): lie->yes
        if (q1,q2,q3)==(22,15,9): s.append((T,L,A))
print('12',s)
# 15 hats sum
def worlds15(N=60): return [(a,b,c) for a in range(1,N) for b in range(1,N) for c in range(1,N) if a==b+c or b==a+c or c==a+b]
Wd=worlds15(130)
def poss(i,w,Ws): return {v[i] for v in Ws if all(v[j]==w[j] for j in range(3) if j!=i)}
WA=[w for w in Wd if len(poss(0,w,Wd))>1]
res=[w for w in WA if w[1]==15 and max(w)<40 and poss(1,w,WA)=={15}]
assert res==[(10,15,5)]
print('15',res)
# 16
for p,c in [(0.8,0.3),(0.6,0.5),(0.9,0.1)]:
    FCF=c*(1-(1-p)**2); CFC=p*(1-(1-c)**2); assert CFC>FCF
print('16 CFC better')
# 17
E=sum(k*F(5,6)**(k-1)*F(1,6) for k in range(1,400)); print('17',float(E))
