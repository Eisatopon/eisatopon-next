import itertools, math
from functools import lru_cache
from fractions import Fraction as F
# 1 construction: survivor dragon
kills={};alive=set()
for t,n in (('K',100),('P',99),('D',101)):
    for i in range(n): alive.add((t,i));kills[(t,i)]=0
prey={'K':'D','D':'P','P':'K'}
def kill(a,b):
    assert a in alive and b in alive and prey[a[0]]==b[0] and kills[b]%2==0
    alive.remove(b);kills[a]+=1
for j,i in enumerate(range(51,99)): kill(('D',1+j//2),('P',i))     # D1..D24 kill P51..P98
for j,i in enumerate(range(1,101)): kill(('K',j//2),('D',i))       # K0..K49 kill D1..D100
for j in range(100): kill(('P',j//2),('K',j))                       # P0..P49 kill K0..K99
for i in range(0,51): kill(('D',0),('P',i))
print('survivors',alive)
# cows
res=set()
for legs in itertools.product((3,4,5),repeat=4):
    tot=sum(legs);ans=(13,14,15,16)
    if all((ans[i]==tot) if legs[i]!=4 else (ans[i]!=tot) for i in range(4)): res.add(tot)
print('cows (normal lie)',res)
# cube: state (x,y,bottom-face position of white). represent orientation by white face direction
dirs={'U':(0,0,1),'D':(0,0,-1)}
def roll(v,d):
    x,y,z=v
    if d=='E': return (z,y,-x)  # rolling east: top goes east
    if d=='W': return (-z,y,x)
    if d=='N': return (x,z,-y)
    if d=='S': return (x,-z,y)
mv={'E':(1,0),'W':(-1,0),'N':(0,1),'S':(0,-1)}
from collections import deque
start=(0,0,(0,0,1));goal=(0,0,(0,0,-1))
dist={start:0};q=deque([start])
while q:
    s=q.popleft()
    if dist[s]>12: continue
    for d,(dx,dy) in mv.items():
        t=(s[0]+dx,s[1]+dy,roll(s[2],d))
        if t not in dist: dist[t]=dist[s]+1;q.append(t)
print('cube shortest',dist.get(goal))
# game 1..10
@lru_cache(None)
def win(ops):  # ops tuple of None/'+'/'*'; returns True if player to move wins
    free=[i for i,o in enumerate(ops) if o is None]
    for i in free:
        for o in '+*':
            n=list(ops);n[i]=o;n=tuple(n)
            if len(free)==1:
                val=eval(''.join(str(k+1)+(n[k] if k<9 else '') for k in range(10)))
                if val%2==1: return True
            else:
                if not win(n): return True
    return False
print('first player wins',win((None,)*9))
# pancakes small n
def terminates(p):
    seen=set()
    while p[0]!=1:
        if p in seen: return False
        seen.add(p);n=p[0];p=p[:n][::-1]+p[n:]
    return True
print('pancakes n<=8',all(terminates(p) for n in range(1,9) for p in itertools.permutations(range(1,n+1))))
print('quiz',[c for c in range(27) if 13*c==130],[(13*a-130,13*b-130) for a in range(27) for b in range(27) if 13*b-130>0 and 13*a-130==10*(13*b-130)])
print('snow',[(a,b,c) for a in range(1,7) for b in range(1,a+1) for c in range(1,b+1) if a**3+b**3+c**3==216])
print('frog',sum((10-k)*k for k in range(1,11))+10)
# 30 dollars odd
best=0
for t in itertools.combinations_with_replacement(range(1,31,2),8):
    if sum(t)==30 and max(t)>5 and sum(1 for x in t if x>1)>=4: best=max(best,max(t))
print('30$ odd',best)
best=0
for t in itertools.combinations_with_replacement(range(1,31),8):
    if sum(t)==30 and max(t)>5 and sum(1 for x in t if x>1)>=4: best=max(best,max(t))
print('30$ any',best)
print('champ',sum(k*(k+1) for k in range(1,2002)),2001*2002*2003//3)
def ways(N): return sum(1 for k in range(2,2*int(math.isqrt(N))+3) if (N-k*(k-1)//2)>0 and (N-k*(k-1)//2)%k==0)
N=5**10;print('ways',ways(N),'10consec',(N-45)%10==0)
# bridge
@lru_cache(None)
def br(left,torch):
    if not left: return 0
    best=10**9
    if torch=='L':
        for c in itertools.combinations(left,min(2,len(left))):
            nl=tuple(x for x in left if x not in c);right=tuple(x for x in (1,2,5,10) if x not in nl)
            best=min(best,max(c)+br(nl,'R'))
    else:
        right=[x for x in (1,2,5,10) if x not in left]
        for x in right: best=min(best,x+br(tuple(sorted(left+(x,))),'L'))
    return best
print('bridge',br((1,2,5,10),'L'))
# forest path
r=2;phi=math.radians(200)
P=(4/math.sqrt(3)*math.cos(phi),4/math.sqrt(3)*math.sin(phi))
pts=[(0,0),P]
for k in range(0,2101):
    a=phi+math.radians(30)+math.radians(210)*k/2100;pts.append((2*math.cos(a),2*math.sin(a)))
a2=phi+math.radians(240);T2=(2*math.cos(a2),2*math.sin(a2));tg=(-math.sin(a2),math.cos(a2))
Q=(T2[0]+2*tg[0],T2[1]+2*tg[1]);pts.append(Q)
L=sum(math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1))
mins=min(max(math.cos(t)*x+math.sin(t)*y for x,y in pts) for t in [2*math.pi*i/20000 for i in range(20000)])
print('forest length',L,'min support',mins, 6/math.sqrt(3)+7*math.pi/3+2)
