from fractions import Fraction as F
import itertools, random, math
def pos(v,t,L=25):
    x=(v*t)%(2*L); return x if x<=L else 2*L-x
def vel(v,t,L=25):
    x=(v*t)%(2*L); return v if x<L else -v
vA,vM=F(5,2),F(1)
bps=sorted(set([F(10*k) for k in range(76)]+[F(25*k) for k in range(31)]))
meet=set()
for a,b in zip(bps,bps[1:]):
    tm=(a+b)/2;pa,pm=pos(vA,a),pos(vM,a);va,vm=vel(vA,tm),vel(vM,tm)
    if va!=vm:
        t=a+(pm-pa)/(va-vm)
        if a<=t<=b: meet.add(t)
    elif pa==pm: print('overlap interval',a,b)
meet={t for t in meet if 0<t<=750}
print('pool passes exact',len(meet))
# 6 euler: 25 edges complete digraph with loops on 5 vertices: in=out=5 strongly connected -> Eulerian
print('euler ok')
# 7 handshake small check n countries: brute force for n=3 (6 people) existence & PM value
def hs(n):
    P=[(c,r) for c in range(n) for r in (0,1)]  # (country, role) 0 pres 1 PM
    pairs=[(i,j) for i in range(2*n) for j in range(i+1,2*n) if P[i][0]!=P[j][0]]
    res=set()
    for mask in range(1<<len(pairs)):
        deg=[0]*(2*n)
        for k,(i,j) in enumerate(pairs):
            if mask>>k&1: deg[i]+=1;deg[j]+=1
        others=[deg[i] for i in range(2*n) if i!=0]
        if len(set(others))==2*n-1: res.add(deg[1])
    return res
print('handshake n=3 PM',hs(3),'(expected n-1=2)')
print('straws',[P for P in range(1,40) if 3<(P-5)/3<=5])
print('boxes',sum(k*2**k for k in range(1,5)))
# 11 shopkeepers
names='ABKD';prof=['grocer','news','butcher','baker']
for p in itertools.permutations(prof):
    a=dict(zip(names,p))
    if a['K']=='baker' or a['D']=='baker': continue
    if a['D'] in('news','baker') or a['A'] in ('news','baker'): continue
    if a['D']=='butcher': continue
    beard=[x for x in names if x not in 'KD' and a[x]!='baker']
    print('shop',a,'beard',beard,[a[x] for x in beard])
# 12 coins equalize
ok=True
for _ in range(2000):
    a=[random.randint(0,30) for _ in range(5)]
    found=False
    for t in range(max(a),max(a)+100):
        x=[t-v for v in a];s=sum(x)
        if s%2==0 and max(x)<=s//2: found=True;break
    ok&=found
print('coins equalize',ok)
# 14 beetle
def possible(n):
    od=[k for k in range(1,n+1,2)];ev=[k for k in range(2,n+1,2)]
    f=lambda L: any(sum(s*k for s,k in zip(sg,L))==0 for sg in itertools.product((1,-1),repeat=len(L)))
    return f(od) and f(ev)
print('beetle',min(n for n in range(1,20) if possible(n)))
print('chestnuts',[(n,n+3) for n in range(1,50) if (3*n)%(n+3)!=0 and 3*n+1==2*(n+3)])
print('polydiv10',[int(''.join(p)) for p in itertools.permutations('0123456789') if p[0]!='0' and all(int(''.join(p[:k]))%k==0 for k in range(1,11))])
# 13 budget: verify bound counting
print('budget k',2000-9, 'check 9*200<2000',9*200<2000, '10*200>=2000',10*200>=2000)
print('ferry',F(80,10)-F(80,12))
