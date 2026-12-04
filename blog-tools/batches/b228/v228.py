import itertools, math
from collections import deque
# 0
D=3*720-400; va,vb=720,D-720
t1=D/va; t2=D/vb  # times to destinations (units)
print('#0 D',D)
# check second meeting with rests r (any): simulate positions
for r in (0,0.5,2):
    # A from 0 to D then back; B from D to 0 then back; find meeting after both returned
    import numpy as np
    ts=np.linspace(0,10,200001)
    def pa(t): return np.where(t<t1,va*t,np.where(t<t1+r,D,D-va*(t-t1-r)))
    def pb(t): return np.where(t<t2,D-vb*t,np.where(t<t2+r,0,vb*(t-t2-r)))
    d=pa(ts)-pb(ts); idx=np.where((d[:-1]>0)&(d[1:]<=0) | (d[:-1]<0)&(d[1:]>=0))[0]
    print('  r',r,[round(float(pa(ts[i])),1) for i in idx][:3])
# 1 Carroll basket BFS
W={'Q':195,'D':105,'S':90,'W':75}; P={'Q','D','S'}
start=(frozenset(W),)  # items at top
def moves(top):
    bot=frozenset(W)-top
    top_people=top&P; bot_people=bot&P
    if not top_people and not bot_people: return
    tops=[frozenset(c) for k in range(0,len(top)+1) for c in itertools.combinations(sorted(top),k)] if top_people else [frozenset()]
    bots=[frozenset(c) for k in range(0,len(bot)+1) for c in itertools.combinations(sorted(bot),k)] if bot_people else [frozenset()]
    for T in tops:
        for B in bots:
            wt=sum(W[x] for x in T); wb=sum(W[x] for x in B)
            if wt>wb:
                if (T&P) and wt-wb>15: continue
                if (B&P) and False: pass
                yield T,B,(top-T)|B
prev={frozenset(W):None}; q=deque([frozenset(W)])
goal=None
while q:
    top=q.popleft()
    if not (top&P): goal=top; break
    for T,B,nt in moves(top):
        nt=frozenset(nt)
        if nt not in prev: prev[nt]=(top,T,B); q.append(nt)
path=[]; s=goal
while prev[s]: s0,T,B=prev[s]; path.append((sorted(T),sorted(B))); s=s0
print('#1',len(path),path[::-1])
# 7
print('#7',43+68-45)
print('#9',100-math.ceil(99/3))
print('#10',4/(1/10+1/5+1/30+1/15))
print('#13',[(t,t+1,t+4) for t in range(1,10) if t*t==4])
print('#14',[x for x in range(5,20) if 2*x*x+2*x+4==(x+3)**2])
# 15 small search
print('#15',[(l,a,b,o) for l in range(3,6) for a in range(1,60) for b in range(a,60) for o in range(1,90) if a**l+b**l==o**l])
# 18
sol=[]
for a,b,c,d,e,f in itertools.permutations([1,3,5,7,8,9]):
    if a+b+c==22 and d*e+4==11 and 6/2+f==6 and a+d*6==14 and b-e+2==4 and c+4*f==17: sol.append((a,b,c,d,e,f))
print('#18',sol)
print('#19',[sorted([ (n**3-1)%9+1, ((n+1)**3-1)%9+1, ((n+2)**3-1)%9+1]) for n in range(1,10)])
