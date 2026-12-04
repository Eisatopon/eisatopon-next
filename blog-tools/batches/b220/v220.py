import math, itertools, random
from fractions import Fraction as F
# 0 Pythagoras tree (isosceles right). square given by base segment (p,q) with outward normal; returns top segment
def tree(years):
    pts=[]
    s=1.2
    base=[(( -s/2,0),(s/2,0))]
    for y in range(years):
        new=[]
        for (p,q) in base:
            dx,dy=q[0]-p[0],q[1]-p[1]
            nx,ny=-dy,dx  # left normal (upward for first)
            p2=(p[0]+nx,p[1]+ny); q2=(q[0]+nx,q[1]+ny)
            pts+= [p,q,p2,q2]
            # triangle apex on top segment p2->q2
            mx,my=(p2[0]+q2[0])/2,(p2[1]+q2[1])/2
            ax,ay=mx+nx/2,my+ny/2
            pts.append((ax,ay))
            new+= [(p2,(ax,ay)),((ax,ay),q2)]
        base=new
    return pts
for Y in (3,4):
    # year k adds squares; tree after Y years = Y levels of squares with triangles between (Y-1 triangles); last year's squares are leaves
    pts=tree(Y)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    print('#0 years',Y,'width',max(xs)-min(xs),'height',max(ys)-min(ys))
# 2 chameleons transfer matrix
def feasible(n):
    S=list(itertools.product(range(3),repeat=3))  # (c0,c1,c2)
    # constraint at i: c1[i] in {c0[i-1],c0[i+1]}, c1!=c0; c2[i] in {c1[i-1],c1[i+1]}, c2 not in {c0,c1}
    def okmid(a,b,c):
        return b[1]!=b[0] and b[1] in (a[0],c[0]) and b[2] not in (b[0],b[1]) and b[2] in (a[1],c[1])
    pairs=[(a,b) for a in S for b in S]
    idx={p:i for i,p in enumerate(pairs)}
    import numpy as np
    M=np.zeros((len(pairs),len(pairs)),dtype=object)
    for (a,b) in pairs:
        for c in S:
            if okmid(a,b,c): M[idx[(a,b)],idx[(b,c)]]=1
    Mb=(M>0).astype(int)
    R=np.eye(len(pairs),dtype=int)
    P=Mb.copy(); e=n
    while e:
        if e&1: R=(R@P>0).astype(int)
        P=(P@P>0).astype(int); e>>=1
    return int(np.trace(R))>0
print('#2',[(n,feasible(n)) for n in (3,4,5,6,7,9,35)])
# 5 tournament search
random.seed(3)
found=None
for n in range(3,7):
    pairs=list(itertools.combinations(range(n),2))
    for _ in range(200000):
        res=[random.choice((0,1,2)) for _ in pairs]  # 0 draw,1 i wins,2 j wins
        p3=[0]*n;p2=[0]*n
        for (i,j),r in zip(pairs,res):
            if r==0: p3[i]+=1;p3[j]+=1;p2[i]+=1;p2[j]+=1
            elif r==1: p3[i]+=3;p2[i]+=2
            else: p3[j]+=3;p2[j]+=2
        w=max(range(n),key=lambda k:p3[k])
        if sorted(p3)[-1]>sorted(p3)[-2] and p2[w]<min(p2[k] for k in range(n) if k!=w):
            found=(n,list(zip(pairs,res)),p3,p2,w); break
    if found: break
print('#5',found)
# 7 Kaprekar
def K(x):
    s=f'{x:04d}'; a=int(''.join(sorted(s,reverse=True))); b=int(''.join(sorted(s))); return a-b
cnt=0; mx=0
for x in range(10000):
    s=f'{x:04d}'
    if len(set(s))<2: continue
    k=0; y=x
    while y!=6174: y=K(y); k+=1
    cnt+=1; mx=max(mx,k)
print('#7',cnt,mx)
# 9 sweets
for incl in (False,True):
    tot=set()
    for a in itertools.product(range(1,9),repeat=5):
        ok=True
        for i in range(5):
            s=a[i]+(a[i-1] if i>0 else 0)+(a[i+1] if i<4 else 0)
            v=s if incl else s-1
            if v not in (4,8): ok=False;break
        if ok: tot.add((sum(a),a))
    print('#9 incl',incl,tot)
# 11
print('#11',[(a,123456789//a) for a in range(10000,100000) if 123456789%a==0 and 10000<=123456789//a<100000])
# 12 gift
blue={(4,'A'),(4,'C'),(4,'D'),(3,'A'),(2,'A'),(2,'B'),(2,'D'),(1,'B'),(1,'D')}
D=list(blue)
row=lambda d,S:[e for e in S if e[0]==d[0]]
col=lambda d,S:[e for e in S if e[1]==d[1]]
S1=[d for d in D if len(row(d,D))>1 and all(len(col(e,D))>1 for e in row(d,D))]
S2=[d for d in S1 if len(col(d,D))>1 and len(col(d,S1))==1]
S3=[d for d in S2 if len(row(d,S2))==1]
print('#12',S1,S2,S3)
# 17
res=set()
for ab in range(0,12):
    for cd in range(0,24):
        if cd>59 or ab>59: continue
        dep=60*ab+cd; arr=60*cd+ab
        dur=arr-dep
        if 360<dur<420: res.add((ab,cd,dur))
print('#17',sorted(res))
# 18
print('#18',math.pi*8/6)
# 19
print('#19',F(2*82+108,5))
# 0 corrected: Y levels of squares, Y-1 levels of triangles
def tree2(Y):
    pts=[]; s=1.2
    base=[((-s/2,0),(s/2,0))]
    for y in range(Y):
        new=[]
        for (p,q) in base:
            dx,dy=q[0]-p[0],q[1]-p[1]; nx,ny=-dy,dx
            p2=(p[0]+nx,p[1]+ny); q2=(q[0]+nx,q[1]+ny); pts+=[p,q,p2,q2]
            if y<Y-1:
                mx,my=(p2[0]+q2[0])/2,(p2[1]+q2[1])/2; ax,ay=mx+nx/2,my+ny/2
                pts.append((ax,ay)); new+=[(p2,(ax,ay)),((ax,ay),q2)]
        base=new
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    return max(xs)-min(xs),max(ys)-min(ys)
print('#0b',[ (Y,tree2(Y)) for Y in (1,2,3,4)])
print('#2b',[(n,feasible(n)) for n in (8,10,11,12,15,18,33,36)])
# 5 search allowing shared last place
random.seed(5); found=None
for n in range(3,8):
    pairs=list(itertools.combinations(range(n),2))
    for _ in range(300000):
        res=[random.choice((0,0,1,2)) for _ in pairs]
        p3=[0]*n;p2=[0]*n
        for (i,j),r in zip(pairs,res):
            if r==0: p3[i]+=1;p3[j]+=1;p2[i]+=1;p2[j]+=1
            elif r==1: p3[i]+=3;p2[i]+=2
            else: p3[j]+=3;p2[j]+=2
        w=max(range(n),key=lambda k:p3[k])
        if sorted(p3)[-1]>sorted(p3)[-2] and p2[w]<=min(p2):
            found=(n,list(zip(pairs,res)),p3,p2,w); break
    if found: break
print('#5b',found)
