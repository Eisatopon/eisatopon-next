import random, math
def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def seg_inter(p1,p2,p3,p4):
    d1=cross(p3,p4,p1);d2=cross(p3,p4,p2);d3=cross(p1,p2,p3);d4=cross(p1,p2,p4)
    return (d1*d2<0) and (d3*d4<0)
def polygon(pts):
    o=min(pts,key=lambda p:(p[1],p[0]))
    rest=[p for p in pts if p!=o]
    rest.sort(key=lambda p:(math.atan2(p[1]-o[1],p[0]-o[0]),(p[0]-o[0])**2+(p[1]-o[1])**2))
    # last ray collinear points must be reversed (farthest first)
    a_last=math.atan2(rest[-1][1]-o[1],rest[-1][0]-o[0]);k=len(rest)-1
    while k>0 and abs(math.atan2(rest[k-1][1]-o[1],rest[k-1][0]-o[0])-a_last)<1e-12: k-=1
    rest=rest[:k]+rest[k:][::-1]
    return [o]+rest
ok=True
for t in range(300):
    pts=list({(random.randint(0,12),random.randint(0,12)) for _ in range(49)})
    if len(pts)<49: continue
    P=polygon(pts);E=[(P[i],P[(i+1)%len(P)]) for i in range(len(P))]
    for i in range(len(E)):
        for j in range(i+2,len(E)):
            if i==0 and j==len(E)-1: continue
            if seg_inter(*E[i],*E[j]): ok=False
print('simple polygon',ok)
