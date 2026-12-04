import itertools, math, random
from fractions import Fraction as F
# 0 barrels
B=[15,31,19,20,16,18]
for beer in B:
    rest=[b for b in B if b!=beer]
    for r in range(1,6):
        for c in itertools.combinations(rest,r):
            if 2*sum(c)==sum(rest)-sum(c): print(0,'beer',beer,'first',c)
# 1 party: brute force small graphs: any graph where everyone knows >=3 shy (deg<=3) => all shy?
bad=0
for n in range(4,8):
    E=list(itertools.combinations(range(n),2))
    for mask in range(1<<len(E)):
        adj=[set() for _ in range(n)]
        for k,(a,b) in enumerate(E):
            if mask>>k&1: adj[a].add(b);adj[b].add(a)
        shy=[len(adj[i])<=3 for i in range(n)]
        if all(sum(shy[j] for j in adj[i])>=3 for i in range(n)) and not all(shy): bad+=1
    print(1,n,'counterexamples',bad)
# 2 horses: daily speeds constant within day
t=0;g=0;p=0;day=0
while True:
    gs=193+13*day; ps=F(97)-F(1,2)*day
    if g+gs+p+ps>=6000:
        f=F(6000-g-p,gs+ps); print(2,'days',day+f,'good',g+gs*f,'poor',p+ps*f);break
    g+=gs;p+=ps;day+=1
# 3 Alcuin
for N in (20,30,100):
    print(3,N,[(m,w,N-m-w) for m in range(N+1) for w in range(N+1-m) if F(3*m+2*w)+F(N-m-w,2)==N])
# 4 pieces 4x4
def att(p,a,b,occ):
    (r,c),(r2,c2)=a,b;dr,dc=r2-r,c2-c
    if p=='N': return {abs(dr),abs(dc)}=={1,2}
    if p=='K': return max(abs(dr),abs(dc))==1
    lines=[]
    if p in 'QR': lines+=[(0,1),(1,0),(0,-1),(-1,0)]
    if p in 'QB': lines+=[(1,1),(1,-1),(-1,1),(-1,-1)]
    for sr,sc in lines:
        x,y=r+sr,c+sc
        while 0<=x<4 and 0<=y<4:
            if (x,y)==b: return True
            if (x,y) in occ: break
            x+=sr;y+=sc
    return False
cnt=0;ex=None
for pos in itertools.permutations([(r,c) for r in range(4) for c in range(4)],5):
    pc='QKRBN';occ=set(pos)
    if not any(att(pc[i],pos[i],pos[j],occ) for i in range(5) for j in range(5) if i!=j):
        cnt+=1;ex=ex or pos
print(4,cnt,ex)
# 5
print(5,F(70+80,2)*F(3,2))
# 6
for a in range(1,500):
    if a==3*(2*a-90): print(6,a+30,2*a,a+30+2*a)
# 7
print(7,[(a,b,c,d) for a in range(1,10) for b in range(10) for c in range(10) for d in range(10) if 1110*a+111*b+11*c+d==1374])
# 8
n=14;print(8,7*(n+2)==8*n,(7*(n+2))/7-1)
# 9
print(9,sorted({a+b for a in range(1,7) for b in (0,6)}), [sum(1 for a in range(1,7) for b in (0,0,0,6,6,6) if a+b==s) for s in range(1,13)])
# 11 ants: ghost shift
p=sum(math.comb(24,k) for k in (0,12,24))/2**24;print(11,p)
# 12
for r in range(1,20):
    N=36-3*r
    if N+10*r==50: print(12,r,N,(N+2*r)/2)
# 13
print(13,'walk each',(6.5-2.5)/2,'home at 11+2=1:00')
# 16 BFS
from collections import deque
start=0;goal={1<<i for i in range(10)};dist={0:0};q=deque([0])
masks=[sum(1<<i for i in c) for c in itertools.combinations(range(10),5)]
while q:
    s=q.popleft()
    for m in masks:
        t=s^m
        if t not in dist: dist[t]=dist[s]+1;q.append(t)
print(16,min(dist[g] for g in goal))
s=0
for c in [(0,1,2,3,4),(0,1,2,5,6),(0,3,4,5,6)]:
    for i in c: s^=1<<i
print(16,'example',bin(s))
# 17
c2=F(49368,100)-F(9,10)*484
c2=(F(49368,100)-F(9,10)*484)/(F(112,100)-F(9,10));c1=484-c2;print(17,c1,c2,F(9,10)*c1,F(112,100)*c2,F(49368,100)/(c1+c2))
# 19 folding
def clip(P,a,b):  # keep left of a->b
    out=[];n=len(P)
    side=lambda p:(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
    for i in range(n):
        p,q=P[i],P[(i+1)%n];sp,sq=side(p),side(q)
        if sp>=-1e-12: out.append(p)
        if (sp>1e-12 and sq<-1e-12) or (sp<-1e-12 and sq>1e-12):
            t=sp/(sp-sq);out.append((p[0]+t*(q[0]-p[0]),p[1]+t*(q[1]-p[1])))
    return out
def inter(P,Q):
    R=P
    for i in range(len(Q)): R=clip(R,Q[i],Q[(i+1)%len(Q)])
    return R
def refl(P,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy;o=[]
    for x,y in P:
        t=((x-a[0])*dx+(y-a[1])*dy)/L;fx,fy=a[0]+t*dx,a[1]+t*dy;o.append((2*fx-x,2*fy-y))
    return o[::-1]
def ccw(P):
    A=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))
    return P if A>0 else P[::-1]
def dedup(P):
    o=[]
    for p in P:
        if not o or math.dist(o[-1],p)>1e-9: o.append(p)
    if math.dist(o[0],o[-1])<1e-9: o.pop()
    return o
for ratio in (math.sqrt(3),2,1.5,math.sqrt(2)):
    a,b=ratio,1.0;Rct=[(0,0),(a,0),(a,b),(0,b)]
    Rh=dedup(inter(ccw(Rct),ccw(refl(Rct,(0,0),(a,b)))))
    # midpoints of two opposite sides
    m1=((Rh[0][0]+Rh[1][0])/2,(Rh[0][1]+Rh[1][1])/2);m2=((Rh[2][0]+Rh[3][0])/2,(Rh[2][1]+Rh[3][1])/2)
    H=dedup(inter(ccw(Rh),ccw(refl(Rh,m1,m2))))
    sides=[round(math.dist(H[i],H[(i+1)%len(H)]),4) for i in range(len(H))]
    print(19,round(ratio,4),len(Rh),len(H),sides)
a,b=math.sqrt(3),1.0;Rct=[(0,0),(a,0),(a,b),(0,b)]
Rh=dedup(inter(ccw(Rct),ccw(refl(Rct,(0,0),(a,b)))))
m1=((Rh[0][0]+Rh[1][0])/2,(Rh[0][1]+Rh[1][1])/2);m2=((Rh[2][0]+Rh[3][0])/2,(Rh[2][1]+Rh[3][1])/2)
H=dedup(inter(ccw(Rh),ccw(refl(Rh,m1,m2))))
ang=[]
for i in range(6):
    p,q,r=H[i-1],H[i],H[(i+1)%6]
    v1=(p[0]-q[0],p[1]-q[1]);v2=(r[0]-q[0],r[1]-q[1])
    ang.append(round(math.degrees(math.acos((v1[0]*v2[0]+v1[1]*v2[1])/math.hypot(*v1)/math.hypot(*v2))),3))
print(19,'angles',ang)
