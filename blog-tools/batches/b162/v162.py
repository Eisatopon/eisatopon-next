import itertools,math,datetime
from fractions import Fraction as F
# 0
from math import comb
print('spider',F(sum(comb(5,k) for k in range(3,6)),32)*1+F(sum(comb(5,k) for k in range(0,3)),32)*F(1,2))
# 1
s=[t for t in itertools.combinations(range(2,60),4) if sum(F(1,x) for x in t)==1]; print('egypt',len(s),s)
print('phone',math.factorial(10)//(1*2*6*24)*10/3600)
# 3 lock
c=sum(1 for x in range(60) for y in range(60) for z in range(1,60) if x*x*y==59*z); print('lock',c)
# 6 vacation: Sunday day d passed fraction 1/6 of N; Thursday (4 days later) 1/5
for N in range(1,1000):
    if F(N,6).denominator==1 and F(N,5)-F(N,6)==4: print('vac N',N,'half at +',N//2-N//6,'days after Sunday ->',['Κυριακή','Δευτέρα','Τρίτη','Τετάρτη','Πέμπτη','Παρασκευή','Σάββατο'][(N//2-N//6)%7])
# 7 triangle orientations D3: represent as permutations of vertices
def compose(p,q): return tuple(p[i] for i in q)
e=(0,1,2); f=(0,2,1); r=(1,2,0)
state=e; seen=[e]; ops=[f,r]; k=0
for step in range(1,50):
    state=compose(ops[(step-1)%2],state); seen.append(state)
    if state==e and len(set(seen))==6: print('triangle back after changes',step,'days',2*step); break
print('orientations seen',len(set(seen)), seen[:8])
# 9 chains
rows=[[('/',4),('+',2),('/',6)],[('+',1),('/',3),('*',4)],[('+',3),('/',7),('*',5)],[('+',2),('/',3),('+',2)]]
def ap(v,o):
    op,n=o
    if op=='+': return v+n
    if op=='*': return v*n
    return F(v,n)
cands=[]
for row in rows:
    cs=[]
    for a in range(1,17):
        v=[F(a)]
        for o in row: v.append(ap(v[-1],o))
        if all(x.denominator==1 and 1<=x<=16 for x in v) and len(set(v))==4: cs.append(tuple(int(x) for x in v))
    cands.append(cs)
sol=[c for c in itertools.product(*cands) if len(set(sum(c,())))==16]; print('chains',len(sol),sol)
# 13
print('clothes',F(1,comb(5,2)))
# 14
print('85204 ->', datetime.date(2004+400*0,10,10).strftime('%A'), 85204%400, datetime.date(2004,10,10).weekday())
# 17 temps
vals=[v for v in range(-180,181) if v and 180%abs(v)==0]
r=[c for c in itertools.combinations(vals,7) if math.prod(c)==180]; print('temps',r)
# 8 halving
a,b=F(1),F(3)
for _ in range(30):
    if a>b: a,b=a/2,b+a/2
    else: a,b=a+b/2,b/2
    if a==b: print('equal!')
print('halving ratio',float(max(a,b)/min(a,b)))
