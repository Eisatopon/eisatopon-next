import itertools,math
from fractions import Fraction as F
print('0',[x for x in range(-50,50) if x*x+3==3*x+13])
def flea(t):
    for n in range(1,50):
        if any(sum(s*(i+1) for i,s in enumerate(sg))==t for sg in itertools.product([1,-1],repeat=n)): return n
print('1',flea(7))
s=[]
for a in range(1,10):
  for b in range(10):
    for third in (100*a+b,100*b+a):
        if third>=100 and (10*b+a)-(10*a+b)==third-(10*b+a)>0: s.append((10*a+b,10*b+a,third,third-(10*b+a)))
print('3',s)
print('4',[r for r in range(1,100) if (r-8)**2+(r-9)**2==r*r])
# 5 grapes rule >=2 moldy neighbours
rows=[5,4,3,2,1]; pts=[(r,i+r/2) for r,n in enumerate(rows) for i in range(n)]
def adj(a,b):
    dy=(a[0]-b[0])*math.sqrt(3)/2; dx=a[1]-b[1]; return abs(dx*dx+dy*dy-1)<1e-9
mold={(2,1.0),(3,1.5)}; day=0
while len(mold)<len(pts):
    new={p for p in pts if p not in mold and sum(adj(p,q) for q in mold)>=2}
    if not new: print('5 stuck',len(mold)); break
    mold|=new; day+=1
print('5 days',day,len(mold),len(pts))
print('8',[p for p in range(7,15) if F(math.comb(p,7),math.comb(14,7))==F(1,2)])
cnt=0
for seq in itertools.product('KMF',repeat=7):
    if seq[2]!='F': continue
    ok=all(seq[i]!=seq[i+1] for i in range(6)) and all(not(seq[i]=='F' and 'F' in seq[i+1:i+3]) for i in range(7))
    cnt+=ok
print('9',cnt)
# 11
S={3,24}; lim=10**9; frontier=list(S)
while frontier:
    new=set()
    for k in list(S):
        for n in list(S):
            v=k*n+k+n
            if v<=lim and v not in S: new.add(v)
    if not new: break
    S|=new
print('11',[x in S for x in (9999999,499999999,48999999)], sorted(S)[:8])
print('12',[(t+25,t) for t in range(100) if 2*(t+12)==t+25+12])
print('13',sum(1 for x in itertools.product('12',repeat=8) if ''.join(x[::-1])>''.join(x)))
print('14',[n for n in range(100,1000) if n%4==0 and n//100==n%10+1 and (n//100)*(n%10)==(n//10%10)-1])
print('15',37-math.hypot(5,12))
# 16 seven-seg, units digit missing top-right (b)
SEG={0:'abcdef',1:'bc',2:'abdeg',3:'abcdg',4:'bcfg',5:'acdfg',6:'acdefg',7:'abc',8:'abcdefg',9:'abcdfg'}
def disp(n):
    u=frozenset(SEG[n%10])-{'b'}; return (n//10,u)
N=9999
from collections import defaultdict
best=1;bestp=None
# for each pair (n up from n, m down from m) with n!=... ambiguous: sequences equal
D={m:disp(m) for m in range(1,N+1)}
idx=defaultdict(list)
for m in range(2,N+1): idx[(D[m],D[m-1])].append(m)
for n in range(1,N):
    for m in idx.get((D[n],D[n+1]),[]):
        k=0
        while n+k<=N and m-k>=1 and D[n+k]==D[m-k]: k+=1
        if k>best: best=k;bestp=(n,m)
print('16',best,bestp)
# 17 elections DP
comps=[(a,b,5-a-b) for a in range(6) for b in range(6-a) ]
def votesA(a,b,c):
    sup=[x>=2 for x in (a,b,c)]
    if not sup[0]: return 0
    return 2 if sum(sup)==1 else 1
dp={(0,0):{0}}
for g in range(8):
    nd={}
    for (A,B),vs in dp.items():
        for a,b,c in comps:
            if A+a<=16 and B+b<=12 and (g*5+5)-(A+a)-(B+b)<=12:
                nd.setdefault((A+a,B+b),set()).update(v+votesA(a,b,c) for v in vs)
    dp=nd
v=dp[(16,12)]; print('17',min(v),max(v),min(v)*max(v))
# 19 Carroll
for n in range(3,30):
    for a in range(0,60):
        m=[a+n-1-i for i in range(n)]; give=1; i=0
        while m[i]>=give:
            m[i]-=give; m[(i+1)%n]+=give; give+=1; i=(i+1)%n
        for j in range(n):
            x,y=m[j],m[(j+1)%n]
            if (x==4*y or y==4*x) and min(x,y)>0: print('19',n,a,m); break
