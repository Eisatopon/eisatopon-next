import itertools, math
print('#4',[(5*g,g) for g in range(1,50) if 5*g-3==7*(g-3)])
# 7 LP grid
best=max((5000*x+15000*d,x,d) for x in range(0,101) for d in range(0,41) if x+d<=100 and x/200+d/40<=1+1e-12); print('#7',best)
print('#8',int('2004',9))
# 9
res=set()
for p in itertools.permutations(range(10),7):
    a=p[0]*p[1]*p[2]; b=p[2]*p[3]*p[4]; c=p[4]*p[5]*p[6]
    if a==b==c: res.add((p[3],a))
print('#9',res)
print('#11',[x for x in range(1,100) if 3*x==2*(100-x)])
# 13 hats: G G G B B Y ; positions I,K,M,A
import collections
hats='GGGBBY'
worlds=set()
for c in itertools.permutations(range(6),4):
    worlds.add(tuple(hats[i] for i in c))
def knows(w,i,W):
    # person i sees j>i
    return len({v[i] for v in W if v[i+1:]==w[i+1:]})==1
W=list(worlds)
W1=[w for w in W if not knows(w,0,W)]
W2=[w for w in W1 if not knows(w,1,W1)]
W3=[w for w in W2 if not knows(w,2,W2)]
print('#13 Anna colors',{w[3] for w in W3}, len(W3))
# 14
h=4/17
def walk_to(x_target, fs=1.5, rs=3.5):
    # min over entry point
    return min(math.hypot(h,y)/fs+abs(x_target-y)/rs for y in [i/10000*abs(x_target)*(1 if x_target>0 else -1) for i in range(0,10001)])
bike=walk_to(-2)+6/14; walk=walk_to(4)
print('#14 bike',bike,'walk',walk, 'via Q farmroad3.5', h/3.5+2/3.5+6/14, h/3.5+4/3.5)
print('#15',1+2/math.sqrt(3),1+math.sqrt(2),1+1/math.sin(math.pi/5))
# 18 hexagon + center
adj={i:{(i+1)%6,(i-1)%6,6} for i in range(6)}; adj[6]=set(range(6))
cnt=0
def dfs(v,seen):
    global cnt
    if len(seen)==7: cnt+=1; return
    for u in adj[v]:
        if u not in seen: dfs(u,seen|{u})
dfs(0,{0}); print('#18',cnt)
print('#19',math.prod(i*i for i in range(1,11))==math.prod(i*(11-i) for i in range(1,11)))
# 3 paint
