import itertools,math
# 3
D=[(1,0),(-1,0),(0,1),(0,-1)]
print(3,len({(a[0]+2*b[0]+3*c[0],a[1]+2*b[1]+3*c[1]) for a in D for b in D for c in D}))
# 4
x=37;seq=[x]
for _ in range(2025): x=2*sum(map(int,str(x))); seq.append(x)
print(4,seq[:12],seq[2025])
# 10 pythagoras tree with right isosceles triangle, trunk side 4, depth: year1 square, each later year adds triangle+2 squares
def tree(p0,p1,depth,out):
    # square on segment p0->p1 (left to right base), growing "up" (left normal)
    dx,dy=p1[0]-p0[0],p1[1]-p0[1]
    p2=(p1[0]-dy,p1[1]+dx); p3=(p0[0]-dy,p0[1]+dx)
    out+= [p0,p1,p2,p3]
    if depth==1: return
    # apex of right isosceles triangle on top edge p3->p2
    m=((p3[0]+p2[0])/2,(p3[1]+p2[1])/2); h=(-(p2[1]-p3[1])/2,(p2[0]-p3[0])/2)
    a=(m[0]+h[0],m[1]+h[1]); out.append(a)
    tree(p3,a,depth-1,out); tree(a,p2,depth-1,out)
for d in (3,4):
    pts=[];tree((0,0),(4,0),d,pts)
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    print(10,d,round(max(ys)-min(ys),4),round(max(xs)-min(xs),4))
# 13
s=''.join(map(str,range(1,2026))); print(13,len(s),s[len(s)//2] if len(s)%2 else s[len(s)//2-1:len(s)//2+1])
# 17
res=[]
for groups in itertools.permutations(range(1,10)):
    Y,M,O=set(groups[:3]),set(groups[3:6]),set(groups[6:])
    if min(groups[:3])!=groups[0] or not (groups[0]<groups[1]<groups[2] and groups[3]<groups[4]<groups[5] and groups[6]<groups[7]<groups[8]): continue
    if 3 not in M: continue
    if not any({1,6}<=g for g in (Y,M,O)): continue
    if any(x%2==0 for x in O): continue
    res.append(Y)
print(17,{c:any(c in Y for Y in res) for c in (1,2,4,7,8)})
