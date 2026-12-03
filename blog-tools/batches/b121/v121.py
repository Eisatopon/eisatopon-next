import itertools
from collections import deque
from fractions import Fraction as F
print('11',1/(F(1,20)+F(1,12)+F(1,5)))
# 5 frogs: cells
red=[(r,c) for r in range(3) for c in range(3)];blue=[(r,c) for r in range(2,5) for c in range(2,5)]
cells=sorted(set(red)|set(blue));center=(2,2)
red=[x for x in red if x!=center];blue=[x for x in blue if x!=center]
idx={c:i for i,c in enumerate(cells)}
def nbrs(c):
    r,cc=c
    for dr,dc in ((0,1),(1,0),(0,-1),(-1,0)):
        a=(r+dr,cc+dc);b=(r+2*dr,cc+2*dc)
        if a in idx: yield a,None
        if a in idx and b in idx: yield b,a
start=tuple('R' if c in red else 'B' if c in blue else '.' for c in cells)
goal=tuple('B' if c in red else 'R' if c in blue else '.' for c in cells)
prev={start:None};q=deque([start])
while q:
    s=q.popleft()
    if s==goal: break
    e=s.index('.');ec=cells[e]
    for c in cells:
        pass
    # moves into empty: from neighbors
    for c,mid in nbrs(ec):
        i=idx[c]
        if s[i]=='.' : continue
        if mid is not None and s[idx[mid]]=='.': continue
        t=list(s);t[e]=s[i];t[i]='.';t=tuple(t)
        if t not in prev: prev[t]=s;q.append(t)
n=0;x=goal
while prev.get(x): n+=1;x=prev[x]
print('5 solvable',goal in prev,'min moves',n)
# 13 graph
E_=['TL-TR','L-TL','L-ML','L-BL','R-TR','R-MR','R-BR','ML-MR','TL-ML','ML-BL','TR-MR','MR-BR','TL-MR','TR-ML','BL-MR','BR-ML','BL-BR']
E_=[e.split('-') for e in E_]
sol=dict(TL=3,TR=5,L=7,ML=1,MR=8,R=2,BL=4,BR=6)
print('13 solution ok',all(abs(sol[a]-sol[b])!=1 for a,b in E_))
nodes=list(sol);cnt=0
for p in itertools.permutations(range(1,9)):
    m=dict(zip(nodes,p))
    if all(abs(m[a]-m[b])!=1 for a,b in E_): cnt+=1
print('13 count',cnt)
# 15 pentagram: outer O0..O4, inner I0..I4; lines: O_i, I_i, I_{i+1}? standard: line i contains O_i, I_{i+1}... use geometry
import math
O=[(math.cos(math.radians(90+72*i)),math.sin(math.radians(90+72*i))) for i in range(5)]
lines=[]
for i in range(5):
    a,b=O[i],O[(i+2)%5];lines.append((i,(i+2)%5))
# inner points = intersections of lines; line (i,i+2): contains O_i,O_{i+2} and two inner points: intersections with lines (i+1,i+3) and (i+4,i+1)
def inter(l1,l2):
    (x1,y1),(x2,y2)=O[l1[0]],O[l1[1]];(x3,y3),(x4,y4)=O[l2[0]],O[l2[1]]
    d=(x1-x2)*(y3-y4)-(y1-y2)*(x3-x4)
    t=((x1-x3)*(y3-y4)-(y1-y3)*(x3-x4))/d
    return (round(x1+t*(x2-x1),6),round(y1+t*(y2-y1),6))
pts={}
L=[]
for l in lines:
    s=[O[l[0]],O[l[1]]]
    for m in lines:
        if m!=l:
            p=inter(l,m)
            if abs(p[0])<0.999 and abs(p[1])<0.999 and math.hypot(*p)<0.9: s.append(p)
    L.append(set((round(a,6),round(b,6)) for a,b in s))
allp=sorted(set().union(*L));print('15 points',len(allp),[len(x) for x in L])
nums=[16,18,20,22,24,26,28,28,32,36];sols=set()
for p in set(itertools.permutations(nums)):
    m=dict(zip(allp,p))
    if all(sum(m[x] for x in l)==100 for l in L): sols.add(p)
print('15 sols',len(sols),list(sols)[:1],allp)
# 16 TWENTY*3+TEN*2=EIGHTY
letters='TWENYIGH'
for pm in itertools.permutations(range(10),8):
    m=dict(zip(letters,pm))
    if m['T']==0 or m['E']==0: continue
    v=lambda w:int(''.join(str(m[c]) for c in w))
    if 3*v('TWENTY')+2*v('TEN')==v('EIGHTY'): print('16',m,v('TWENTY'),v('TEN'),v('EIGHTY'))
