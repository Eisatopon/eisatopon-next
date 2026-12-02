import itertools, math
from fractions import Fraction as F
from collections import deque
print('table r',[17+12,17-12],'diam',58)
rot={'0':'0','1':'1','2':'2','5':'5','6':'9','8':'8','9':'6'}
def same(s): return all(c in rot for c in s) and ''.join(rot[c] for c in reversed(s))==s
times=[]
for h in [8,9]:
    for m in range(60):
        if (h,m)>(8,58) and (h,m)<=(9,58): 
            s=f'{h}{m:02d}'
            if same(s): times.append(s)
print('clock',same('858'),times)
# 4 gossip BFS
def gossip(n):
    start=tuple(1<<i for i in range(n));full=(1<<n)-1
    seen={start};q=deque([(start,0)])
    while q:
        s,d=q.popleft()
        if all(x==full for x in s): return d
        for i in range(n):
            for j in range(i+1,n):
                u=s[i]|s[j];t=list(s);t[i]=t[j]=u;t=tuple(sorted(t))
                if t not in seen: seen.add(t);q.append((t,d+1))
for n in range(3,7): print('gossip',n,gossip(n),'2n-4=',2*n-4)
# 6 suspects
for p in itertools.permutations(['horse','donkey','camel']):
    A,B,G=p
    sA=(G=='horse');sB=(G=='donkey');sG1=(not sA and not sB);sG2=(G not in('horse','donkey'))
    st={'A':[sA],'B':[sB],'G':[sG1,sG2]};who=dict(zip('ABG',p))
    camel=[k for k in who if who[k]=='camel'][0];horse=[k for k in who if who[k]=='horse'][0]
    if sum(1 for s in st[camel] if not s)==1 and all(st[horse]): print('suspects',who)
# 7 Fibonacci squares
fib=[1,1]
for _ in range(20): fib.append(fib[-1]+fib[-2])
for n in range(2,20):
    sq=fib[:n]   # squares 1,1,2,...,F_n  (rectangle F_n x F_{n+1})
    avg=F(sum(x*x for x in sq),len(sq))
    if avg.denominator==1 and 10<=avg<=99: print('squares rect',fib[n-1],'x',fib[n],'avg',avg,'count',len(sq))
print('tunnel mph',60*F(2,12))
print('knights',[K for K in range(13) if sum(1 for k in range(1,13) if K<=k-1)==K])
# 12 jobs: six jobs; each girl 2
jobs=['journalist','dancer','hair','model','violin','florist']
for asg in itertools.product('FSL',repeat=6):
    if any(asg.count(g)!=2 for g in 'FSL'): continue
    a=dict(zip(jobs,asg))
    if a['dancer']==a['hair']: continue
    if a['model'] in 'FS': continue
    if a['violin']=='S': continue
    if a['model']==a['florist']: continue
    if a['dancer']==a['model']: continue
    if a['hair']=='L' or a['violin']=='L': continue
    print('jobs',a)
# 13 Loschian
print('hex sizes',sorted({a*a+a*b+b*b for a in range(0,6) for b in range(0,6) if 0<a*a+a*b+b*b<20}))
print('pizza',F(100,13),F(128,14),F(100,15))
# 15 star regions numeric
def regions(n,k):
    P=[(math.cos(2*math.pi*i/n),math.sin(2*math.pi*i/n)) for i in range(n)]
    E=[(P[i],P[(i+k)%n]) for i in range(n)]
    pts=set()
    for (a,b),(c,d) in itertools.combinations(E,2):
        den=(b[0]-a[0])*(d[1]-c[1])-(b[1]-a[1])*(d[0]-c[0])
        if abs(den)<1e-12: continue
        t=((c[0]-a[0])*(d[1]-c[1])-(c[1]-a[1])*(d[0]-c[0]))/den
        u=((c[0]-a[0])*(b[1]-a[1])-(c[1]-a[1])*(b[0]-a[0]))/den
        if 1e-9<t<1-1e-9 and 1e-9<u<1-1e-9: pts.add((round(a[0]+t*(b[0]-a[0]),7),round(a[1]+t*(b[1]-a[1]),7)))
    I=len(pts);V=n+I
    # edges: each segment split by its interior points
    Ecount=0
    for (a,b) in E:
        c=sum(1 for p in pts if abs((b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]))<1e-6 and min(a[0],b[0])-1e-9<=p[0]<=max(a[0],b[0])+1e-9 and min(a[1],b[1])-1e-9<=p[1]<=max(a[1],b[1])+1e-9)
        Ecount+=c+1
    return Ecount-V+1
print('stars',regions(5,2),regions(7,3),regions(11,5),regions(21,10))
print('three people τ',F(2100,1500),-700+900*F(7,5))
# 17 chase
def L(t):
    n=int(t//3);r=t-3*n
    return 4*n+2*min(r,2)
dt=F(1,100);t=F(0);res=None
while t<200:
    f=3*t-32;l=L(t);resting=(t%3)>=2
    if f>=l:
        res=(float(t),resting,l);break
    t+=dt
print('chase first meet',res)
# 18 Midas
def step(c):
    out={}
    tot=sum(c)
    for i in range(3):
        if c[i]==0: continue
        n=list(c);n[i]-=1
        for j in range(3):
            if j!=i:n[j]+=1
        out[tuple(n)]=out.get(tuple(n),0)+F(c[i],tot)
    return out
dist={(4,4,5):F(1)}
for _ in range(2):
    nd={}
    for s,p in dist.items():
        for s2,q in step(s).items(): nd[s2]=nd.get(s2,0)+p*q
    dist=nd
print('midas',sum(p for s,p in dist.items() if s[2]>s[0] and s[2]>s[1]))
print('rinse',F(1,2)/F(25,2)*F(1,2)/F(17,2),(F(1,2)/F(21,2))**2)
print('palm time',6+math.degrees(math.atan(21/13))/15)
