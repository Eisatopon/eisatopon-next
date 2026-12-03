from fractions import Fraction as F
import itertools,math
f=F
segs=[((0,0),(0,1)),((1,0),(1,1)),((0,0),(1,0)),((0,1),(f(1,3),0)),((1,1),(f(2,3),0)),((0,f(2,3)),(f(2,3),0)),((1,f(2,3)),(f(1,3),0)),((0,f(1,3)),(1,0)),((1,f(1,3)),(0,0))]
segs=[tuple(tuple(F(c) for c in p) for p in s) for s in segs]
def inter(s,t):
    (x1,y1),(x2,y2)=s;(x3,y3),(x4,y4)=t
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    if d==0: return None
    a=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    b=-((x1-x2)*(y1-y3)-(y1-y2)*(x1-x3))/d
    if 0<=a<=1 and 0<=b<=1: return (x1+a*(x2-x1),y1+a*(y2-y1))
    return None
n=0
for a,b,c in itertools.combinations(segs,3):
    p,q,r=inter(a,b),inter(b,c),inter(a,c)
    if None in (p,q,r): continue
    if len({p,q,r})<3: continue
    n+=1
print('14 triangles',n)
# 1 cards
print('1 final',float(1000*F(3,2)**55*F(1,2)**45))
# 11 dates
import calendar
cnt={}
for y in range(2001,2101):
    yy=y%100;c=0
    for m in range(1,13):
        for d in range(1,calendar.monthrange(y,m)[1]+1):
            if d*m==yy: c+=1
    cnt[y]=c
mx=max(cnt.values());print('11',mx,[y for y in cnt if cnt[y]==mx],cnt[2013])
# 12 primes
pr=[p for p in range(2,40) if all(p%q for q in range(2,p))];print('12',[pr[2*i]+pr[2*i+1] for i in range(5)])
# 16
print('16',[n*n+1 for n in (6,12,2,9,5)])
# 18
import sympy as sp
R,B,O=sp.symbols('R B O');s=sp.solve([3*R+B-85,3*B+O-142,O+3*R-67],[R,B,O]);print('18',s,s[R]+s[B]+2*s[O])
# 19
a=[7];[a.append(a[-1]*k) for k in (2,4,6,8,10)];print('19',a)
# 10
a=[15];[a.append(2*a[-1]-2**i) for i in range(5)];print('10',a)
# 13 grid
g=[[1,5,6,3],[4,8,1,2],[9,1,2,3],[1,1,6,7]];print('13',[sum(r) for r in g],[sum(c) for c in zip(*g)])
# 3 captain
N=32118;div=[d for d in range(1,N+1) if N%d==0]
print('3',sp.factorint(N),[(a,c,N//(a*c)) for a in div for c in div if 18<=a<100 and 2<=c<a and N%(a*c)==0])
# 6 count solutions
cnt6=0;ex=None
nums=range(1,15)
for A in itertools.combinations(nums,2):
  if sum(A)!=20: continue
  r1=[x for x in nums if x not in A]
  for Bc in itertools.combinations(r1,3):
    if sum(Bc)!=15: continue
    r2=[x for x in r1 if x not in Bc]
    for Cc in itertools.combinations(r2,4):
      if sum(Cc)!=31: continue
      r3=[x for x in r2 if x not in Cc]
      if sum(r3)==39: cnt6+=1; ex=ex or (A,Bc,Cc,tuple(r3))
print('6',cnt6,ex)
# 8 hats simulation
import random
def sim(n=88,C=89):
    cols=list(range(C));random.shuffle(cols);hats=cols[:n];extra=cols[n]
    def par(perm):
        p=list(perm);s=0;seen=[False]*len(p)
        for i in range(len(p)):
            if not seen[i]:
                j=i;l=0
                while not seen[j]: seen[j]=True;j=p[j];l+=1
                s+=l-1
        return s%2
    miss=[c for c in range(C) if c not in hats[1:]]
    # back person index 0, sees 1..n-1
    a,b=miss
    X=a if par(hats[:0]+[a]+hats[1:]+[b])==0 else b
    said=[X];saved=int(X==hats[0])
    for i in range(1,n):
        seen=set(hats[i+1:])|set(said)
        cand=[c for c in range(C) if c not in seen]
        # cand: own + extra-ish (2 colors)
        assert len(cand)==2,cand
        for c in cand:
            other=[d for d in cand if d!=c][0]
            full=said[:]+[c]+hats[i+1:]+[other]
            if par(full)==0: g=c
        said.append(g);saved+=(g==hats[i])
    assert len(set(said))==n
    return saved
res=[sim() for _ in range(2000)];print('8',min(res),max(res),sum(res)/len(res))
