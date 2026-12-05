from fractions import Fraction as F
from itertools import product, permutations, combinations
import math
# 0
print('0',[(m,d) for m in range(1,13) for d in range(1,32) if sum(map(int,str(m)+str(d)))==m])
# 1,5,12 πέντε πεντάρια
for v,e in [(2,'(5+5)/5+5-5'),(4,'5-(5/5)*(5/5)'),(3,'(5*5+5)/(5+5)')]:
    assert eval(e)==v and e.count('5')==5; print('πεντάρια',v,e)
# 2 αυτοκόλλητο: ύψος 15, περιφέρεια 12
def layers(Lmax,y,x): # κάθετη 15, οριζόντια Lmax: μήκος στο ύψος y
    L=Lmax*(1-y/15); return sum(1 for j in range(100) if x+12*j<L)
N=600
for Lmax,k in [(10,0),(60,0),(90,3)]:
    cnt=0
    for i in range(N):
        for j in range(N):
            y=(i+.5)*15/N; x=(j+.5)*12/N
            if layers(Lmax,y,x)==k: cnt+=1
    print('2',Lmax,'περιοχή με',k,'στρώσεις ≈',round(cnt*180/N/N,2))
# 3
res=set()
digs=list(range(10))
for k in range(0,6):
    for tens in combinations(range(1,10),k):
        if 10-k>=2*k or True:
            rest=10-k
            if rest>=k: res.add(45+9*sum(tens))
print('3',sorted(x for x in res if x<=100))
# 4 διαφορετικά ψηφία 1-9
sols=[p for p in permutations(range(1,10),7) if p[0]*p[1]*p[2]==p[2]*p[3]*p[4]==p[4]*p[5]*p[6]]
print('4 διαφορετικά',len(sols),sols[:6])
# 6
print('6',math.lcm(14,6,15)//15)
# 7 L-τρομίνο: 3x3 αδύνατο, 6x6 δυνατό (exact cover)
def tile(n):
    shapes=[]
    base=[(0,0),(1,0),(0,1)]
    for rot in range(4):
        s=base
        for _ in range(rot): s=[(y,-x) for x,y in s]
        mx=min(x for x,y in s); my=min(y for x,y in s); shapes.append([(x-mx,y-my) for x,y in s])
    grid=[[0]*n for _ in range(n)]
    def go():
        for i in range(n):
            for j in range(n):
                if not grid[i][j]:
                    for s in shapes:
                        for ax,ay in s:
                            cells=[(i+x-ax,j+y-ay) for x,y in s]
                            if all(0<=a<n and 0<=b<n and not grid[a][b] for a,b in cells):
                                for a,b in cells: grid[a][b]=1
                                if go(): return True
                                for a,b in cells: grid[a][b]=0
                    return False
        return True
    return go()
print('7',{n:tile(n) for n in (3,6)})
# 8 ελαστικό
def breaks(d): return 48%math.gcd(d,96)==0
print('8',next(24+d for d in range(1,500) if not breaks(d)))
# και προσομοίωση: σπάει αν βρεθούν σε απέναντι γωνίες
def sim(n):
    for m in range(0,96*96):
        t=F(m,24*n)  # πυκνό πλέγμα χρόνων
        p1=(24*t)%4; p2=(n*t)%4
        if p1.denominator==1 and p2.denominator==1 and (p2-p1)%4==2: return True
    return False
print('8 προσομ.',[n for n in range(25,60) if not sim(n)][:3])
# 9 σπίρτα
H={1:((0,0),(1,0)),2:((1,0),(2,0)),3:((2,0),(3,0)),8:((0,1),(1,1)),9:((1,1),(2,1)),10:((2,1),(3,1)),14:((0,2),(1,2)),15:((1,2),(2,2)),19:((0,3),(1,3)),20:((1,3),(2,3))}
V={4:((0,0),(0,1)),5:((1,0),(1,1)),6:((2,0),(2,1)),7:((3,0),(3,1)),11:((0,1),(0,2)),12:((1,1),(1,2)),13:((2,1),(2,2)),16:((0,2),(0,3)),17:((1,2),(1,3)),18:((2,2),(2,3))}
M={**H,**V}; seg={frozenset(v):k for k,v in M.items()}
def sqs(present):
    out=[]
    for s in (1,2,3):
        for x in range(4):
            for y in range(4):
                edges=[]
                for i in range(s):
                    edges+= [((x+i,y),(x+i+1,y)),((x+i,y+s),(x+i+1,y+s)),((x,y+i),(x,y+i+1)),((x+s,y+i),(x+s,y+i+1))]
                ks=[seg.get(frozenset(e)) for e in edges]
                if all(k in present for k in ks): out.append(set(ks))
    return out
allm=set(M); print('9 τετράγωνα αρχικά',len(sqs(allm)))
best=None
for rem in combinations(sorted(allm),3):
    pr=allm-set(rem); Q=sqs(pr)
    if len(Q)==5 and set().union(*Q)==pr:
        if best is None or sum(rem)>best[0]: best=(sum(rem),rem)
print('9',best)
# 10
for n in range(1000,10000):
    s=str(n)
    if '0' in s[0]+s[3]: continue
    sw=lambda i,j:int(''.join(s[k] if k not in (i,j) else s[j if k==i else i] for k in range(4)))-n
    A,B,C=sw(2,3),sw(1,2),sw(0,1)
    assert sw(0,3)==111*A+F(111,10)*B+F(111,100)*C
print('10 ok')
# 11 φρουροί: συνεχής χρόνος
def path(pts):
    segs=list(zip(pts,pts[1:]+pts[:1])); return segs
def pos(pts,start_idx,t):
    L=len(pts); i=int(t)%L; f=t-int(t)
    # pts: διαδοχικά σημεία ελέγχου, ξεκινά από start_idx
    a=pts[(start_idx+i)%L]; b=pts[(start_idx+i+1)%L]
    return (a[0]+(b[0]-a[0])*f, a[1]+(b[1]-a[1])*f)
def loop(x0,y0,x1,y1):  # δεξιόστροφα στην εικόνα (y προς τα κάτω)
    p=[(x,y0) for x in range(x0,x1)]+[(x1,y) for y in range(y0,y1)]+[(x,y1) for x in range(x1,x0,-1)]+[(x0,y) for y in range(y1,y0,-1)]
    return p
S=loop(0,0,5,2); D=loop(1,1,4,4)
# φρουρός 1 στο (0,1) προς τα κάτω: η σειρά loop πάει (0,2)->(0,1) προς τα πάνω, άρα αντιστρέφουμε
S1=S[::-1]; s1=S1.index((0,1))
assert S1[(s1+1)%len(S1)]==(0,2)
D1=D[::-1] if D[(D.index((3,4))+1)%len(D)]!=(4,4) else D; d1=D1.index((3,4))
assert D1[(d1+1)%len(D1)]==(4,4)
t=F(0); first=None
while t<500:
    if pos(S1,s1,float(t))==pos(D1,d1,float(t)): first=t;break
    t+=F(1,2)
print('11 πρώτη συνάντηση (λεπτά)',first)
# 13
print('13',[(x,100-x) for x in range(1,100) if F(100-x,x)**2==F(20,45)])
# 14 blitzer σε 3x3: μπρος = πάνω σαν πύργος, πίσω = ίππος προς τα κάτω
cells=[(r,c) for r in range(3) for c in range(3)]
def moves(r,c):
    out=[(rr,c) for rr in range(r-1,-1,-1)]
    for dr,dc in [(1,2),(1,-2),(2,1),(2,-1)]:
        if 0<=r+dr<3 and 0<=c+dc<3: out.append((r+dr,c+dc))
    return out
best={}
for tgt in cells:
    NEG=-10**9; dp={s:(0 if s==(1,1) else NEG) for s in cells}
    for step in range(2020):
        nd={s:NEG for s in cells}
        for s,v in dp.items():
            if v==NEG: continue
            for m in moves(*s):
                nd[m]=max(nd[m],v+(1 if m==tgt else 0))
        dp=nd
    best[tgt]=max(dp.values())
print('14',best)
# 15
H15={0:'TB',1:'',2:'TMB',3:'TMB',4:'M',5:'TMB',6:'TMB',7:'T',8:'TMB',9:'TMB'}
cand=lambda pat:[d for d in range(10) if H15[d]==pat]
res=[]
for a,b,c,d in product(cand('M'),cand('TMB'),cand('T'),cand('TMB')):
    p=(10*a+b)*(10*c+d)
    s=str(p)
    if len(s)==4 and [H15[int(ch)] for ch in s]==['TMB','TMB','TB','TB']: res.append((10*a+b,10*c+d,p,sum(map(int,f'{10*a+b}{10*c+d}{p}'))))
print('15',res)
# 16
a=b=200; print('16',F(1,a)+F(1,b))
# 17
print('17',F(1,sum(range(1,101))+2*99))
# 18
p=F(6543,10000); print('18',p*p+2*p*(1-p)*F(1,2)==p)
