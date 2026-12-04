import itertools, math
from fractions import Fraction as F
from collections import deque
# 0 hat
s=F(3+4,11-4);print(0,'return time h',s)
print(1,(90+180-72+180)%360)
print(3,1400//4*4-1400//70*7)
# 4 boat BFS (time-weighted Dijkstra)
import heapq
cost={1:11,2:6,3:4}
start=(6,0);dist={start:0};pq=[(0,start,[])];best=None
while pq:
    d,(a,side),path=heapq.heappop(pq)
    if d>dist.get((a,side),1e9):continue
    if a==0: best=(d,path);break
    for k in (1,2,3):
        if side==0 and k<=a: n=(a-k,1)
        elif side==1 and k<=6-a: n=(a+k,0)
        else: continue
        nd=d+cost[k]
        if nd<dist.get(n,1e9): dist[n]=nd;heapq.heappush(pq,(nd,n,path+[(k,'→' if side==0 else '←')]))
print(4,best)
# 7 bacteria
def fight(a,b):
    return (a-b) if a>=b else (b-a)
res=set()
for order in itertools.permutations(range(5)):
    cols=[[i+1] for i in range(6)]  # chambers as list of colonies (single after fights)
    ch=[[k] for k in range(6)];vals={k:k+1 for k in range(6)}
    segs=[[i] for i in range(6)];amount=[i+1 for i in range(6)]
    # represent chambers as list; membranes between chamber j and j+1 (original index); use union of segments
    groups=[{'ids':{i},'val':i+1} for i in range(6)]
    for m in order:
        gi=next(g for g in groups if m in g['ids']);gj=next(g for g in groups if m+1 in g['ids'])
        new={'ids':gi['ids']|gj['ids'],'val':abs(gi['val']-gj['val'])}
        groups=[g for g in groups if g is not gi and g is not gj]+[new]
    res.add(sum(g['val'] for g in groups))
print(7,sorted(res)[:5],0 in res)
# 10 clock
print(10,[(h,m) for h in range(1,10) for m in range(60) if sum(map(int,f'{h}{m:02d}'))==6 and int(f'{h}{m:02d}')%6==0 and all((int(f'{h}{m:02d}')//6)%d for d in range(2,int(math.isqrt(int(f'{h}{m:02d}')//6))+1)) and int(f'{h}{m:02d}')//6>1])
# 11 matchings
pref={'Α':'ΕΙΚ','Β':'ΕΛΜ','Χ':'ΙΚΛ','Δ':'ΕΚΜ','Ελ':'ΙΛΜ'}
boys=list(pref);girls='ΕΙΚΛΜ'
cnt=[p for p in itertools.permutations(girls) if all(p[i] in pref[b] for i,b in enumerate(boys))]
from collections import Counter
print(11,len(cnt),Counter(p[0] for p in cnt))
print(12,next(k for k in range(1,20) if int('9'*k)%7==0),999999//7)
# 15 twelve coins scheme
W=[({1,2,3,10},{4,5,6,11}),({1,2,3,11},{7,8,9,10}),({1,4,7,10},{2,5,8,12})]
outs={}
for c in range(1,13):
    for s in (1,-1):
        o=tuple((s if c in L else -s if c in R else 0) for L,R in W)
        outs.setdefault(o,[]).append((c,s))
print(15,len(outs),all(len(v)==1 for v in outs.values()))
# 8 coins lighter 2 weighings brute check of described strategy
ok=True
for f in range(8):
    w=[1]*8;w[f]=0
    l=sum(w[0:3]);r=sum(w[3:6])
    if l==r: cand=[6,7]; g=6 if w[6]<w[7] else 7
    else:
        c=[0,1,2] if l<r else [3,4,5]
        g=c[0] if w[c[0]]<w[c[1]] else c[1] if w[c[1]]<w[c[0]] else c[2]
    ok&= g==f
print(15,'8coins',ok)
# 16 rooms
names=['Λ','Β','Μ','Ν','Βα','Σ']
sol=set()
for p in itertools.permutations(range(1,7)):
    r=dict(zip(names,p))
    if abs(r['Λ']-r['Β'])==1 and r['Μ']==2*r['Ν'] and r['Βα'] in (1,6) and r['Λ'] in (2,3,5) and 3*r['Βα']==r['Σ']:
        sol.add(r['Β'])
print(16,sol)
print(18,[10*a+b for a in range(1,10) for b in range(1,10) if (10*a+b)**2-(10*b+a)**2>0 and math.isqrt((10*a+b)**2-(10*b+a)**2)**2==(10*a+b)**2-(10*b+a)**2])
print(19,340-300)
