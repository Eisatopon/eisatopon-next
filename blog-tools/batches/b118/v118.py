import itertools, math
from fractions import Fraction as F
h=math.sqrt(3)/2
P={'T1':(-0.5,0),'T2':(0.5,0),'C':(0,1),'L':(-1.5,2),'M1':(-0.5,2),'M2':(0.5,2),'R':(1.5,2),'B1':(-1,3),'B2':(1,3)}
XY={k:(x,y*h) for k,(x,y) in P.items()}
def d(a,b): return (XY[a][0]-XY[b][0])**2+(XY[a][1]-XY[b][1])**2
tris=[t for t in itertools.combinations(P,3) if abs(d(t[0],t[1])-d(t[1],t[2]))<1e-9 and abs(d(t[0],t[1])-d(t[0],t[2]))<1e-9]
print('15 equilateral',len(tris),tris)
names=list(P)
sols=[]
for p in itertools.permutations(range(1,10)):
    m=dict(zip(names,p));s={sum(m[x] for x in t) for t in tris}
    if len(s)==1: sols.append((dict(m),s.pop()))
print('15 sols',len(sols),sols[:2])
# 0 EGG+EGG=PAGE
for p in itertools.permutations(range(10),5):
    E,G,P_,A,_=p[0],p[1],p[2],p[3],0
    m=dict(E=p[0],G=p[1],P=p[2],A=p[3])
    if m['E']==0 or m['P']==0: continue
    egg=100*m['E']+11*m['G'];page=1000*m['P']+100*m['A']+10*m['G']+m['E']
    if 2*egg==page and len(set(m.values()))==4: print('0',m,egg,page)
# 4
v=lambda s:int(''.join(str(ord(c)-64) for c in s))
print('4',[v(a)-v(b) for a,b in (('CB','AI'),('FE','IA'),('DH','BC'))], [v(a)+c for a,c in (('AI',13),('IA',26),('BC',25))], 52+35)
# 16
A=2011*20122012*201320132013;B=2013*20112011*201220122012;print('16',A==B)
# 17 right triangles
pts=[(0,0),(0,1),(0,2),(1,0),(2,0),(1,1)];c=0
for a,b,cc in itertools.combinations(pts,3):
    def dot(o,p,q): return (p[0]-o[0])*(q[0]-o[0])+(p[1]-o[1])*(q[1]-o[1])
    cross=(b[0]-a[0])*(cc[1]-a[1])-(b[1]-a[1])*(cc[0]-a[0])
    if cross!=0 and (dot(a,b,cc)==0 or dot(b,a,cc)==0 or dot(cc,a,b)==0): c+=1
print('17',c)
# 19 overlap times
for k in range(1,12):
    t=F(12*k,11);hh=int(t);mm=(t-hh)*60
    print('19',hh,float(mm),round(float(mm)))
drawn=[('T1','T2','C'),('C','M1','M2'),('L','M1','B1'),('M2','R','B2'),('T1','L','M2'),('T2','M1','R'),('C','B1','B2')]
sols=[]
for p in itertools.permutations(range(1,10)):
    m=dict(zip(names,p));s={sum(m[x] for x in t) for t in drawn}
    if len(s)==1: sols.append((tuple(m[n] for n in names),s.pop()))
print('15 drawn sols',len(sols),sorted({s for _,s in sols}),sols[:3])
