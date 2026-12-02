import itertools,random,math
from collections import Counter
# 0 clubs: random sim terminates & potential decreases
for t in range(300):
  c=[0]*120
  for _ in range(119): c[random.randrange(random.choice([1,5,120]))]+=1
  steps=0
  while True:
    big=[i for i in range(120) if c[i]>=15]
    if not big: break
    i=random.choice(big);a=c[i];c[i]=0;P=sum(x*x for x in c)+a*a
    others=random.sample([j for j in range(120) if j!=i],a)
    for j in others: c[j]+=1
    assert sum(x*x for x in c)<P;steps+=1
print('0 ok')
# 2 lockers
n=100;st=[True]*(n+1)
for s in range(2,n+1):
  for k in range(s,n+1,s): st[k]=not st[k]
print('2',[k for k in range(1,n+1) if st[k]])
# 3 doors
sols=[]
for A,B,C,D in itertools.product([0,1],repeat=4):
  if not(A or B or C): continue
  if not any(x==0 and y==0 for x,y in [(A,B),(B,C),(C,D)]): continue
  if A and not C: continue
  if B!=D: continue
  sols.append((A,B,C,D))
print('3',sols)
# 4
print('4',10560/5/2.75)
# 5
print('5',[(s,e,g) for s in range(24) for e in range(24) for g in range(24) if s+e+g==23 and s>=11.5 and e>=23/3 and g>=23/8])
# 6 rooms: path TL..BR visiting all, TL may be visited twice
cells=[(r,c) for r in range(4) for c in range(4)]
def nb(p):
  r,c=p
  return [(r+dr,c+dc) for dr,dc in((1,0),(-1,0),(0,1),(0,-1)) if 0<=r+dr<4 and 0<=c+dc<4]
found=[]
def dfs(p,vis,path):
  if found: return
  if len(vis)==16 and p==(3,3): found.append(path[:]);return
  for q in nb(p):
    if q==(0,0) and path.count((0,0))<2 or q not in vis:
      if q==(3,3) and len(vis)<15: continue
      vis2=vis|{q};path.append(q);dfs(q,vis2,path);path.pop()
dfs((0,0),{(0,0)},[(0,0)])
print('6',found)
# without revisit
f2=[]
def dfs2(p,vis,path):
  if f2: return
  if len(vis)==16: 
    if p==(3,3): f2.append(1)
    return
  for q in nb(p):
    if q not in vis: dfs2(q,vis|{q},path+[q])
dfs2((0,0),{(0,0)},[]);print('6 no revisit possible:',bool(f2))
# 8 box
A=(0,20,40);B=(0,0,0);G=(60,20,0)
d=lambda p,q:math.dist(p,q)
ab,bg,ag=d(A,B),d(B,G),d(A,G)
th=math.acos((ab**2+bg**2-ag**2)/(2*ab*bg));R=ag/(2*math.sin(th))
ant=(ab+bg)/10;fly=2*th*R/100
print('8',ab,bg,ant,'R',R,'arc',2*th*R,'fly',fly,'delay',ant-fly, (ant-fly)*60)
# 9
print('9',[n for n in range(2,102) if 16*(n-1)==60+(n-1)])
# 10 knight closed tour
cells=[(0,1),(0,2)]+[(1,c) for c in range(4)]+[(2,c) for c in range(4)]+[(3,1),(3,2)]
S=set(cells)
adj={p:[(p[0]+a,p[1]+b) for a,b in [(1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1)] if (p[0]+a,p[1]+b) in S] for p in cells}
print('10 degrees',{p:len(v) for p,v in adj.items()})
tours=[]
def kt(p,vis,path):
  if len(vis)==12:
    if path[0] in adj[p]: tours.append(path[:])
    return
  for q in adj[p]:
    if q not in vis: path.append(q);kt(q,vis|{q},path);path.pop()
kt((1,3),{(1,3)},[(1,3)]);print('10 closed tours from start',len(tours),tours[:1])
# 11 tournament
T=['G','A','F','D'];games=list(itertools.combinations(range(4),2));res=[]
for out in itertools.product([0,1,2],repeat=6):
  p=[0]*4
  for (i,j),o in zip(games,out):
    if o==0: p[i]+=3
    elif o==1: p[j]+=3
    else: p[i]+=1;p[j]+=1
  if p==[7,4,3,2]: res.append(out)
print('11',len(res),[(sum(o==2 for o in r), r[games.index((1,2))]) for r in res])
# 12
print('12',[(n,N) for n in range(30,40) for N in range(n,1000) if sum(range(1,n))==sum(range(n+1,N+1))])
# 14
print('14 angle',(-135+378-99)%360)
# 15
c=Counter()
for h in range(1,201):
  c2=c+Counter(str(h))
  if max(c2.values())>100: print('15',h,c2.most_common(2));break
  c=c2
# 16 cans: grid col j rows top->bottom
G=[[7,9,8],[10,7,9],[8,10,7]]
cnt=0;seqs=[]
def go(state,k,score,seq):
  global cnt
  if k==4:
    if score==50: seqs.append(seq)
    return
  for j in range(3):
    if state[j]<3: 
      s=list(state);s[j]+=1;go(tuple(s),k+1,score+k*G[j][state[j]],seq+[(j,G[j][state[j]])])
go((0,0,0),1,0,[]);print('16',len(seqs),seqs)
# 19
print('19',math.sqrt(600**2-200**2))
