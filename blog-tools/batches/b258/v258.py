import itertools, math, random
from fractions import Fraction as F
# 0
for n in range(1,1000):
    s=sum((-1)**k*7*k for k in range(1,n+1))
    if s==-868: print(0,n,7*n)
# 1
T=F(30);r=(T-6)/3;print(1,(2*r+6)-(2*T/3))
# 2 Aladdin: answer yes iff fake in triple
coins=range(5)
def abu(fake,g,x,y): truth= fake in (x,y); return truth if fake!=g else (not truth)
sols=[]
for qs in itertools.combinations([(g,x,y) for g in coins for x in coins for y in coins if len({g,x,y})==3 and x<y],3):
    codes=[tuple(abu(f,*q) for q in qs) for f in coins]
    if len(set(codes))==5: sols.append(qs);break
print(2,sols[0],[tuple(abu(f,*q) for q in sols[0]) for f in coins])
# 3 Dirac
for n in range(1,8):
    v=2.0
    for _ in range(n): v=math.sqrt(v)
    print(3,n,-math.log2(math.log2(v)),end='; ')
print()
# 5 flea DFS
best=None
def dfs(pos,vis,path,limit):
    global best
    if len(vis)==20: best=path[:];return True
    if len(path)>=limit: return False
    need=20-len(vis)
    if len(path)+need>limit: return False
    for d in (3,5,-3,-5):
        np_=pos+d
        if np_<-5 or np_>25: continue
        add = 1<=np_<=20 and np_ not in vis
        if add: vis.add(np_)
        path.append(d)
        if dfs(np_,vis,path,limit): return True
        path.pop()
        if add: vis.discard(np_)
    return False
for L in range(20,23):
    if dfs(0,set(),[],L): print(5,'jumps',L,best);break
# 6 truffles: verify strategy for all (light,heavy)
def strat(w):
    A,B,C,D,E=w
    r1=(A>B)-(A<B); r2=(C>D)-(C<D)
    if r1 and r2:
        l1='A' if r1<0 else 'B'; l2='C' if r2<0 else 'D'
        x=w['ABCDE'.index(l1)];y=w['ABCDE'.index(l2)]
        return l1 if x<y else l2
    if r1==0 and r2==0: return 'E'
    if r1==0:
        l='C' if r2<0 else 'D'; return l if w['ABCDE'.index(l)]<A else 'E'
    l='A' if r1<0 else 'B'; return l if w['ABCDE'.index(l)]<C else 'E'
ok=True
for li in range(5):
    for hi in range(5):
        if li==hi: continue
        w=[20]*5;w[li]=19;w[hi]=21
        if strat(w)!='ABCDE'[li]: ok=False;print('fail',li,hi)
print(6,ok)
# 8
x=(F(348,100)*F(72,10)-F(12,10)*F(72,10))/(5-F(12,10));print(8,x,F(72,10)-x)
# 11
print(11,[a for a in range(0,20) if 8*(a+2)+(a+2)+(a+6)==64])
# 13
print(13,max(a+18 for a in range(0,100) if a+18<18+(54-a) and 54-a>0))
# 14
b,c=24,44;print(14,3*b+2*c==160,b+c==68,400-(4*b+c))
# 15
def seq(A,N): return [A+(k+2 if k%2 else k) for k in range(N)]
print(15,max((N,A) for A in range(1,50) for N in range(2,200) if N%2==0 and A+seq(A,N)[-1]==83 and min(seq(A,N))>0))
# 16 floor-3 difference range (integers in thousands, strictly monotone)
lo1,hi1=202,397  # b1 f1=200<f2<f3<f4<f5<f6=400 -> f3 in [202,397]
lo3,hi3=102,337
# b2 increases downward: f5=340 < f4 < f3 < f2 < f1=600 -> f3 in [342,598]
lo2,hi2=342,598
print(16,'D range',lo1+lo3-hi2,hi1+hi3-lo2,[v for v in (500,370,300,280,120) if not (lo1+lo3-hi2<=v<=hi1+hi3-lo2)])
# 17 hex triangle
def top(row):
    while len(row)>1: row=[a if a==b else 3-a-b for a,b in zip(row,row[1:])]
    return row[0]
def pred(a,b): return a if a==b else 3-a-b
for L in (4,7,10,13,28):
    good=all(top(r)==pred(r[0],r[-1]) for r in (tuple(random.randrange(3) for _ in range(L)) for _ in range(3000)))
    print(17,L,good)
# 18
print(18,[(x,4-x,a,28-a) for x in range(0,3) for a in range(29) if a*x+(28-a)*(4-x)==68])
names='ΚΛΜ'
for r in itertools.product(range(3),repeat=7):
    if top(r)!=pred(r[0],r[-1]): print(17,'counter',''.join(names[i] for i in r),'top',names[top(r)]);break
print(17,'all 4',all(top(r)==pred(r[0],r[-1]) for r in itertools.product(range(3),repeat=4)),'all 10',all(top(r)==pred(r[0],r[-1]) for r in itertools.product(range(3),repeat=10)))
