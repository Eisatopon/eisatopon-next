import sys, math
from fractions import Fraction as F
# 8: μακρύτερη μη διασταυρούμενη διαδρομή ίππου σε n×n (κινήσεις)
def cross(p1,p2,q1,q2):
    def o(a,b,c): 
        v=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]); return (v>0)-(v<0)
    if len({p1,p2,q1,q2})<4:
        return False  # διαδοχικά τμήματα μοιράζονται άκρο
    d1,d2,d3,d4=o(p1,p2,q1),o(p1,p2,q2),o(q1,q2,p1),o(q1,q2,p2)
    if d1*d2<0 and d3*d4<0: return True
    # συγγραμμικά/άγγιγμα: τα τμήματα ίππου δεν περνούν από κέντρα τετραγώνων, άρα άγγιγμα μόνο σε άκρα
    if d1==0 and min(p1[0],p2[0])<=q1[0]<=max(p1[0],p2[0]) and min(p1[1],p2[1])<=q1[1]<=max(p1[1],p2[1]): return True
    if d2==0 and min(p1[0],p2[0])<=q2[0]<=max(p1[0],p2[0]) and min(p1[1],p2[1])<=q2[1]<=max(p1[1],p2[1]): return True
    return False
def longest(n):
    M=[(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)]
    best=0
    def dfs(path,segs,vis):
        nonlocal best
        best=max(best,len(path)-1)
        x,y=path[-1]
        for dx,dy in M:
            q=(x+dx,y+dy)
            if 0<=q[0]<n and 0<=q[1]<n and q not in vis:
                s=(path[-1],q)
                if all(not cross(s[0],s[1],a,b) for a,b in segs[:-1]):
                    vis.add(q); path.append(q); segs.append(s)
                    dfs(path,segs,vis)
                    vis.remove(q); path.pop(); segs.pop()
    for i in range(n):
        for j in range(n):
            dfs([(i,j)],[],{(i,j)})
    return best
for n in map(int,sys.argv[1:]): print('8',n,longest(n),flush=True)
# 11: πεντάγραμμο — 5 ευθείες, οι διαγώνιοι κανονικού πενταγώνου
from itertools import combinations
P=[(math.cos(math.pi/2+2*math.pi*k/5),math.sin(math.pi/2+2*math.pi*k/5)) for k in range(5)]
L=[(P[k],P[(k+2)%5]) for k in range(5)]
def inter(l1,l2):
    (x1,y1),(x2,y2)=l1;(x3,y3),(x4,y4)=l2
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return (x1+t*(x2-x1),y1+t*(y2-y1))
side=lambda l,p:(l[1][0]-l[0][0])*(p[1]-l[0][1])-(l[1][1]-l[0][1])*(p[0]-l[0][0])
cnt=0
for a,b,c in combinations(range(5),3):
    V=[inter(L[a],L[b]),inter(L[b],L[c]),inter(L[a],L[c])]
    if all(not(min(side(L[o],v) for v in V)< -1e-9 and max(side(L[o],v) for v in V)>1e-9) for o in range(5) if o not in (a,b,c)):
        cnt+=1
print('11 τρίγωνα πενταγράμμου',cnt,'όριο Tamura',5*3//3)
