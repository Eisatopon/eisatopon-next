import itertools, math
from fractions import Fraction as F
# #0
s=F(82,10); t=F(168,10); a=(t-s)/2; b=s-a; print('#0',a,b, (a+b)-(a+b)/2, (3*a+b)-(3*a+b)/2)
# #2 largest: digits d with each inner digit < mean of neighbours (strictly convex)
best=0
def ext(seq):
    global best
    v=int(''.join(map(str,seq)))
    if v>best: best=v
    for d in range(10):
        if len(seq)<2 or 2*seq[-1]<seq[-2]+d: ext(seq+[d])
for d in range(1,10): ext([d])
print('#2',best)
# #3
sols=[(a,tr,bl,br) for a in range(1,100) for tr in range(1,100) for bl in range(1,100) for br in range(1,100) if a+tr==24 and tr*br==24 and bl+br==18 and a*bl==14*a]
print('#3',sols)
# #4
print('#4',20000%3, 'pieces always 1 mod 3 after first move: 4%3=',4%3)
# #6
def star(a,b): return a*b+a+b
for n in range(2,8):
    q=n
    for k in range(n-1,0,-1): q=star(k,q)
    assert q==math.factorial(n+1)-1
print('#6 ok')
# #7
s='12345'; res=set()
for i,j in itertools.combinations(range(1,5),2):
    parts=[s[:i],s[i:j],s[j:]]
    nums=set(int(''.join(p)) for p in itertools.permutations(parts))
    for x,y in itertools.permutations(nums,2):
        if x-y==28926: res.add((tuple(parts),x,y))
print('#7',res)
# #9
print('#9',sum(1 for c in itertools.combinations(range(10),8)))
# #10
def a(n): return (n+1)//2 if n%2 else a(n//2)
seq=[a(n) for n in range(1,50)]; print('#10',seq[:43]==[1,1,2,1,3,2,4,1,5,3,6,2,7,4,8,1,9,5,10,3,11,6,12,2,13,7,14,4,15,8,16,1,17,9,18,5,19,10,20,3,21,11,22], 'X=',seq[43])
# #11 perimeter of monotone chain
def perim(n):
    cells=[];x=y=0;pat=[(1,0)]*3+[(0,-1)]*3
    cells.append((0,0))
    for i in range(n-1):
        dx,dy=pat[i%6]; x+=dx;y+=dy; cells.append((x,y))
    S=set(cells); p=0
    for (x,y) in S:
        for d in [(1,0),(-1,0),(0,1),(0,-1)]:
            if (x+d[0],y+d[1]) not in S: p+=1
    return p
print('#11',perim(2025),[perim(n)==2*n+2 for n in (5,12,100)])
# #12 look and say
def nxt(s):
    out='';i=0
    while i<len(s):
        j=i
        while j<len(s) and s[j]==s[i]: j+=1
        out+=str(j-i)+s[i]; i=j
    return out
t='1';ok4=ok333=True;okend=True
for k in range(50):
    if '4' in t: ok4=False
    if '333' in t: ok333=False
    if not t.endswith('1'): okend=False
    t=nxt(t)
print('#12 50 terms: no4',ok4,'no333',ok333,'end1',okend)
# #15
c=lambda n:(F(53,n))**n
print('#15',float(c(19)),float(c(20)), 'best n', max(range(1,53),key=lambda n:(53/n)**n))
# #16 negabinary
def nb(n):
    d=''
    while n:
        r=n%2; d=str(r)+d; n=(n-r)//-2
    return d or '0'
print('#16',nb(7),nb(19),all(sum(int(c)*(-2)**i for i,c in enumerate(reversed(nb(n))))==n for n in range(1,5000)))
# #17
types=list(itertools.product(['Θ','Ε'],['Λ','Τ']))  # theoretical/applied ; sane/mad
def says(t,stmt_true):  # statement uttered: belief = truth if sane else not; spoken = belief if Θ else not
    belief= stmt_true if t[1]=='Λ' else not stmt_true
    return belief if t[0]=='Θ' else not belief
sol=[]
for A,B,C,D in itertools.product(types,repeat=4):
    st=[(A,A[1]=='Τ'),(B,B[0]=='Θ'),(C,C[0]=='Ε'),(D,D[1]=='Λ'),(A,C[0]=='Θ'),(B,D[1]=='Τ'),(C,B[0]=='Ε'),(D,C[1]=='Λ')]
    if all(says(p,v) for p,v in st): sol.append((A,B,C,D))
print('#17',sol)
# #18 19992000 = 2^? ... construct
N=19992000
def two3(n):
    # greedy: classic construction (induction): if n even -> 2*rep(n/2); if n odd: subtract largest 3^b <= n then rep of rest*...
    if n==0: return []
    if n%2==0: return [2*x for x in two3(n//2)]
    if n%3==0: return [3*x for x in two3(n//3)]
    b=0
    while 3**(b+1)<=n: b+=1
    return [3**b]+two3(n-3**b)
r=two3(N)
okd=all(x%y for x in r for y in r if x!=y) and len(set(r))==len(r)
print('#18',r,sum(r)==N,okd, all(x>1 for x in r))
# #19
import cmath
z1=(1+cmath.sqrt(-3))/2; z2=(1-cmath.sqrt(-3))/2; print('#19',z1+z2,z1*z2)
