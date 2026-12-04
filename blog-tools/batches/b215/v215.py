import math, itertools, random
from fractions import Fraction as F
# 1 hourglasses 9,13: event-driven search; state=(t, top9, top13) where top = sand remaining in top (running if 0<top)
# at each event (some glass empties) we may flip any subset. Find two event times differing by 7.
from collections import deque
A,B=9,13
start=(0,A,B)  # both started at t=0 (flipped full)
best=None
def nxt(s):
    t,a,b=s
    cands=[x for x in (a,b) if x>0]
    if not cands: return None
    d=min(cands); return (t+d,max(a-d,0),max(b-d,0))
seen=set(); q=deque([(start,(0,))])
sols=[]
while q:
    s,ev=q.popleft()
    if len(ev)>7: continue
    for e1 in ev:
        for e2 in ev:
            if e2-e1==7: sols.append(ev)
    if sols: break
    n=nxt(s)
    if n is None: continue
    t,a,b=n
    for fa in (0,1):
        for fb in (0,1):
            na=A-a if fa else a; nb=B-b if fb else b
            st=(t,na,nb)
            if st in seen: continue
            seen.add(st); q.append((st,ev+(t,)))
print('#1',sols[:3])
# 3
print('#3',[n*(n+1)//2 for n in range(2,14) if n*(n+1)//2<=100])
# 4 three circles radius1 in square: minimize side
from scipy.optimize import minimize
def side(p):
    xs=p[0::2]; ys=p[1::2]
    return max(max(xs)-min(xs),max(ys)-min(ys))+2
best=9
for trial in range(300):
    p0=[random.uniform(0,3) for _ in range(6)]
    cons=[{'type':'ineq','fun':(lambda p,i=i,j=j: (p[2*i]-p[2*j])**2+(p[2*i+1]-p[2*j+1])**2-4)} for i in range(3) for j in range(i+1,3)]
    # variable s, positions within [1,s-1]
    def obj(q): return q[6]
    cons2=cons+[{'type':'ineq','fun':(lambda q,k=k: q[k]-1)} for k in range(6)]+[{'type':'ineq','fun':(lambda q,k=k: q[6]-1-q[k])} for k in range(6)]
    r=minimize(obj,p0+[4],constraints=[{'type':'ineq','fun':(lambda q,i=i,j=j: (q[2*i]-q[2*j])**2+(q[2*i+1]-q[2*j+1])**2-4)} for i in range(3) for j in range(i+1,3)]+cons2[3:],method='SLSQP')
    if r.success: best=min(best,r.x[6])
print('#4 3 eggs',best,2+(math.sqrt(2)+math.sqrt(6))/2)
# 5
a=F(-7); b=a+5; print('#5',b,3-2*b==-a)
# 6
digs=set()
for n in range(10000,100000):
    r=int(str(n)[::-1]); d=abs(n-r); s=f'{d:05d}'
    if sorted(s)==sorted('11088'): digs.add(s)
print('#6 diffs with digits 1,1,0,8,8',sorted(digs)[:5],len(digs))
# 7 rectangles in staircase 11 rows: row i (1..11 from top) has cells 0..i-1
n=11
cells={(r,c) for r in range(n) for c in range(r+1)}
cnt=0;sq=0
for r1 in range(n):
  for r2 in range(r1,n):
    for c1 in range(n):
      for c2 in range(c1,n):
        if all((r,c) in cells for r in (r1,) for c in (c2,)) and c2<=r1:
            cnt+=1; sq+= (r2-r1==c2-c1)
print('#7 rectangles',cnt,'squares',sq,'C(n+3,4)',math.comb(n+3,4))
# 8
for m10 in range(0,7200):  # tenths of second from 11:00 to 12:00 (minutes*... use seconds)
    pass
ts=[]
for k in range(-3,4):
    for ang in (90,270):
        m=(330+ang+360*k)/5.5
        if 0<=m<60: ts.append(m)
print('#8 11h + minutes',sorted(ts))
# 9
print('#9',int('2016'.translate(str.maketrans('56789','45678')),9))
# 13
print('#13',[(d,100000//d,100000%d) for d in range(100,1000) if len(set(str(d)))==3 and str(100000//d)==str(d)[::-1]])
# 14
G,g=F(1600),F(10,3); print('#14',(G+96*g)/96, 30*60==G+60*g, 70*24==G+24*g)
# 17
for Fn in range(9):
    tv=[Fn>=i for i in range(1,9)]
    if 8-sum(tv)==Fn: print('#17 false',Fn,tv)
# 18/19
print('#18',[x for x in range(1,100) if 3*x-12==x],'#19',F(12)/F(5,4))
# 4 eggs: maximize min distance of 4 points in unit square -> 1 => side 2+2/1*... side = 2 + 2/d with d=max min dist in unit square
import numpy as np
bestd=0
for trial in range(400):
    p0=np.random.rand(9); p0[8]=0.1
    cons=[{'type':'ineq','fun':(lambda q,i=i,j=j: (q[2*i]-q[2*j])**2+(q[2*i+1]-q[2*j+1])**2-q[8]**2)} for i in range(4) for j in range(i+1,4)]
    r=minimize(lambda q:-q[8],p0,constraints=cons,bounds=[(0,1)]*8+[(0,2)],method='SLSQP')
    if r.success: bestd=max(bestd,r.x[8])
print('#4 4 eggs maxmin',bestd,'side',2+2/bestd)
# 1 procedure check: flip each glass whenever empty; at t=45 9-glass empties 5th time, 13-glass empties at 52
print('#1',4*13-5*9, 45%13, 13-45%13)
