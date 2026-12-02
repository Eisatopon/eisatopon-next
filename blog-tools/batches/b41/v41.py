import itertools, math, random
from fractions import Fraction as F
# 0 frog: game on [-200,300]; winning set W iteratively
lo,hi=-300,400
W={0,96};ch=True
while ch:
    ch=False
    for s in range(lo,hi):
        if s in W: continue
        if any((s-d in W and s+d in W) for d in range(1,hi-lo)): W.add(s);ch=True
print('frog W',sorted(W)==list(range(0,97,3)),len(W))
# 1 Holmes/Watson turn-based search, thief invisible, may move 1 step or stay; capture if same room after detectives move or after thief move
adj={'D':['A','B','C'],'A':['D','A1','A2','A3','A4'],'B':['D','B1','B2'],'C':['D','C1','C2','C3']}
for k,v in list(adj.items()):
    for u in v: adj.setdefault(u,[]);
for k,v in list(adj.items()):
    for u in v:
        if k not in adj[u]: adj[u].append(k)
R=sorted(adj);idx={r:i for i,r in enumerate(R)};n=len(R)
def step(S,blocked):
    out=0
    for i in range(n):
        if S>>i&1:
            for r in [R[i]]+adj[R[i]]:
                j=idx[r]
                if j not in blocked: out|=1<<j
    return out
from collections import deque
for swap_ok in (True,):
    start=(idx['D'],idx['D'],((1<<n)-1)&~(1<<idx['D']))
    seen={start};q=deque([(start,[])]);found=None
    while q:
        (h,w,S),path=q.popleft()
        if S==0: found=path;break
        for nh in [h]+[idx[x] for x in adj[R[h]]]:
            for nw in [w]+[idx[x] for x in adj[R[w]]]:
                S1=S&~(1<<nh)&~(1<<nw)
                S2=step(S1,{nh,nw})
                st=(nh,nw,S2)
                if st not in seen: seen.add(st);q.append((st,path+[(R[nh],R[nw])]))
    print('holmes',found)
# 3 IQ
tot=sum(range(100,201))
for nb in range(2,100):
    for B in range(sum(range(100,100+nb)),sum(range(201-nb,201))+1):
        m=101-nb;Rs=tot-B
        if F(B-124,nb-1)==F(B,nb)+F(1,3) and F(Rs+124,m+1)==F(Rs,m)+F(1,3): print('IQ blue',nb,B)
# 4 area
R1=math.sqrt(2)/2
for k in range(3,40): R1/=math.cos(math.pi/2**k)
print('area',math.pi*R1**2,math.pi**3/16)
# 5 pool
def pos(v,t,L=25):
    x=(v*t)%(2*L); return x if x<=L else 2*L-x
T=750;N=750000;cnt=0
prev=None
for i in range(1,N+1):
    t=T*i/N;d=pos(2.5,t)-pos(1,t)
    if prev is not None and (d==0 or (prev<0<d) or (prev>0>d)): cnt+=1
    prev=d if d!=0 else (prev if prev else 0)
print('pool passes approx',cnt)
