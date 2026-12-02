from itertools import combinations,product,permutations
from fractions import Fraction as F
# 0 strobogrammatic
m={'0':'0','1':'1','8':'8','6':'9','9':'6'}
st=[n for n in range(1,200) if all(c in m for c in str(n)) and ''.join(m[c] for c in reversed(str(n)))==str(n)]
print('0',st[:8])
# 1
for n in range(1,2000):
    nums=range(n,n+4); s=''.join(map(str,nums))
    if len(s)==7: print('1',list(nums),sum(map(int,s)))
# 4
print('4',444+444+44+44+6*4, 3+3+2+2+6)
# 6 heptagon diagonals graph
V=range(7);D=[(i,j) for i,j in combinations(V,2) if (j-i)%7 not in (1,6)]
S=[(i,j) for i,j in combinations(V,2) if (j-i)%7 in (1,6)]
def tri_free(E,allowed_sides=()):
    Es=set(E)|set(allowed_sides)
    for a,b,c in combinations(V,3):
        tri=[(a,b),(a,c),(b,c)]
        if all(t in Es for t in tri) and any(t in set(E) for t in tri):
            if not allowed_sides or True: return False
    return True
best=0;bestE=None
for k in range(len(D),0,-1):
    for E in combinations(D,k):
        Es=set(E)
        if all(not all(t in Es for t in [(a,b),(a,c),(b,c)]) for a,b,c in combinations(V,3)):
            best=k;bestE=E;break
    if best: break
print('6 only-diagonal triangles',best,bestE)
best2=0
for k in range(len(D),0,-1):
    for E in combinations(D,k):
        Es=set(E)|set(S)
        if all(not (all(t in Es for t in [(a,b),(a,c),(b,c)]) and any(t in set(E) for t in [(a,b),(a,c),(b,c)])) for a,b,c in combinations(V,3)):
            best2=k;break
    if best2: break
print('6 incl sides',best2)
# 9
print('9',300/100, 10+20)
# 10
print('10',[x for x in range(181) if 180-x-48==2*x])
# 16
def pf(n):
    f=[];d=2
    while d*d<=n:
        while n%d==0: f.append(d);n//=d
        d+=1
    if n>1: f.append(n)
    return f
isp=lambda n:n>1 and all(n%d for d in range(2,int(n**.5)+1))
print('16',[n for n in range(2,2000) if len(set(pf(n)))>1 and n==sum(p for p in range(min(pf(n)),max(pf(n))+1) if isp(p))])
# 18 PIN
clues=[('725',1,0),('317',2,0),('793',1,1),('849',0,0),('891',1,0)]
def ok(pin,g,nc,np):
    right=sum(1 for c in g if c in pin); pos=sum(1 for a,b in zip(pin,g) if a==b)
    return right==nc and pos==np
for rep in (False,True):
    sols=[ ''.join(p) for p in product('0123456789',repeat=3) if (rep or len(set(p))==3) and all(ok(''.join(p),*c) for c in clues)]
    print('18 repeats' if rep else '18 distinct',sols)
# 19
c=sum(1 for t in product(range(1,7),repeat=3) if t[0]*t[1]*t[2]==72);print('19',c,F(c,216))
# 15 walkers
def pos(start,v,L,t):
    d=(v*t)%(2*L); x=d if d<=L else 2*L-d
    return x if start==0 else L-x
res=[]
for L10 in range(560,4000):
    L=L10/10; vp=55; va=L-55
    if va<=0: continue
    # times when equal: brute force fine steps
    n=200000;T=6;prev=None;meets=[]
    for i in range(1,n):
        t=T*i/n;a=pos(0,vp,L,t);b=pos(1,va,L,t);s=a<b
        if prev is not None and s!=prev: meets.append((t,a))
        prev=s
        if len(meets)==2: break
    if len(meets)==2 and abs((L-meets[1][1])-85)<0.05: res.append((L,meets))
print('15',res[:3])
