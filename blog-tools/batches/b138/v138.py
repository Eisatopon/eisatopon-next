import itertools,math,random
from collections import deque
def pairs(vals,k,target):
    return sorted(sum(c) for c in itertools.combinations(vals,k))==sorted(target)
T2=[0,1,2,4,7,8,9,10,11,12]
s4=[v for v in itertools.combinations_with_replacement(range(-5,13),5) if pairs(v,2,T2)]
print('4',s4)
T3=[0,3,4,8,9,10,11,12,14,19]
s5=[v for v in itertools.combinations_with_replacement(range(-10,20),5) if pairs(v,3,T3)]
print('5',s5)
# 6 bridge BFS (Dijkstra)
import heapq
times={'A':1,'B':2,'C':4,'D':8}
start=(frozenset('ABCD'),0);pq=[(0,start)];best={}
while pq:
    t,(L,side)=heapq.heappop(pq)
    if not L and side==1: print('6',t);break
    if best.get((L,side),1e9)<=t: continue
    best[(L,side)]=t
    here=L if side==0 else frozenset('ABCD')-L
    for n in (1,2):
        for g in itertools.combinations(sorted(here),n):
            NL=L-set(g) if side==0 else L|set(g)
            heapq.heappush(pq,(t+max(times[x] for x in g),(frozenset(NL),1-side)))
# 7 numeric
for _ in range(3):
    A,B,C=[complex(random.random(),random.random()) for _ in range(3)]
    w=[random.random() for _ in range(3)];O=(w[0]*A+w[1]*B+w[2]*C)/sum(w)
    def foot(P,Q,R):  # line P->O meets QR
        # solve P + t(O-P) = Q + s(R-Q)
        import numpy as np
        M=np.array([[(O-P).real,-(R-Q).real],[(O-P).imag,-(R-Q).imag]]);b=np.array([(Q-P).real,(Q-P).imag])
        t,s=np.linalg.solve(M,b);return P+t*(O-P)
    D,E,Z=foot(A,B,C),foot(B,C,A),foot(C,A,B)
    print('7',abs(O-D)/abs(A-D)+abs(O-E)/abs(B-E)+abs(O-Z)/abs(C-Z))
# 8 Carroll shillings
def sim(n,m):
    a=[m+n-1-i for i in range(n)]  # first has most
    give=1;i=0
    while True:
        if a[i]<give: break
        a[i]-=give;a[(i+1)%n]+=give;give+=1;i=(i+1)%n
    return a
for n in range(3,20):
    for m in range(0,50):
        a=sim(n,m)
        if any(a[j]==4*a[(j+1)%n] or a[(j+1)%n]==4*a[j] for j in range(n)) and min(a)>0: print('8',n,m,a)
# 10 numeric
a,b,th=3.0,5.0,1.1
import numpy as np
D=b*np.array([math.cos(th),math.sin(th)]);y=(b-a*math.cos(th))/math.sin(th);C=np.array([a,y])
print('10',abs((C-D)@D)<1e-9, np.linalg.norm(C-D),(a-b*math.cos(th))/math.sin(th))
pts=[(0,0),(a,0),tuple(C),tuple(D)];area=abs(sum(pts[i][0]*pts[i-1][1]-pts[i-1][0]*pts[i][1] for i in range(4)))/2
print('10 area',area,(2*a*b-(a*a+b*b)*math.cos(th))/(2*math.sin(th)))
holes={'0':1,'4':1,'6':1,'9':1,'8':2}
data="3489=4 8410=4 9120=2 8328=4 2210=1 9910=3 9900=4 7172=0 3884=5 9889=6 9009=4 0911=2 8888=8"
print('14',[(k,v,sum(holes.get(c,0) for c in k)) for k,v in (x.split('=') for x in data.split()) if sum(holes.get(c,0) for c in k)!=int(v)],sum(holes.get(c,0) for c in '3859'))
print('15',[x for x in range(1,32) if x*x+256==(32-x)**2])
# 16 graeco-latin
R='KQJA';S='♠♥♦♣'
g=[[(R[i],S[(i+j)%4 if False else (i^j)]) for j in range(4)] for i in range(4)]
g=[[(R[(i+j)%4 if False else i^j],S[i^(j if False else ( (j*1)^ (i*2%4) if False else 0))]) for j in range(4)] for i in range(4)]
# use standard orthogonal latin squares of order 4 via GF(4)
L1=[[i^j for j in range(4)] for i in range(4)]
mul=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
L2=[[mul[2][i]^j for j in range(4)] for i in range(4)]
ok=len({(L1[i][j],L2[i][j]) for i in range(4) for j in range(4)})==16 and all(len(set(r))==4 for r in L2) and all(len({L2[i][j] for i in range(4)})==4 for j in range(4))
print('16',ok,[[R[L1[i][j]]+S[L2[i][j]] for j in range(4)] for i in range(4)])
from fractions import Fraction as F
x=84;print('17',F(x,6)+F(x,12)+F(x,7)+5+F(x,2)+4==x)
