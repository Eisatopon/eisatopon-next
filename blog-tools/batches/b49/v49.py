import itertools,math,random
from fractions import Fraction as F
# 0 secret number
sols=[]
for ans in itertools.product([0,1],repeat=4):
  S=[n for n in range(1,51) if (n>25,n%2==0,n%3==0,n%5==0)==tuple(map(bool,ans))]
  sq=[n for n in S if int(n**.5)**2==n]; ns=[n for n in S if n not in sq]
  if len(S)>=2 and sq and len(ns)==1: sols.append((ans,S,ns[0]))
print('0',sols)
# 1
print('1', [N for N in range(1,500) if any(abs((N-50)/50*1 - (N-75)/25*1)<1e-12 for _ in [0])])
# 3
rep=lambda n:any((n-10*b)%7==0 for b in range(n//10+1))
print('3',max(n for n in range(1,500) if not rep(n)))
# 4 tesla-edison: MST vs min perfect matching
import networkx as nx
worst=0
for t in range(40):
  P=[(random.random(),random.random()) for _ in range(random.choice([10,20,40,100]))]
  G=nx.Graph()
  for i,j in itertools.combinations(range(len(P)),2): G.add_edge(i,j,weight=math.dist(P[i],P[j]))
  mst=sum(d['weight'] for *_,d in nx.minimum_spanning_tree(G).edges(data=True))
  M=nx.min_weight_matching(G);mm=sum(G[i][j]['weight'] for i,j in M)
  assert len(M)==len(P)//2 and mm<=mst+1e-9;worst=max(worst,mm/mst)
print('4 ok max ratio',worst)
# 5
print('5',F(99,10**6)/(F(99,10**6)+F(1,100)*F(9999,10000)))
# 6 bonnie clyde exhaustive up to 10 moves each
def path(turns):
  d=(0,1);p=(0,0);pts=[p]
  for t in turns:
    p=(p[0]+d[0],p[1]+d[1]);pts.append(p)
    d=(-d[1],d[0]) if t else (d[1],-d[0])
  return pts
def pos(pts,t):
  k=int(math.floor(t));
  if k>=len(pts)-1: return None
  f=t-k;a,b=pts[k],pts[k+1];return (a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f)
n=9;meet=False
B=[path(tt) for tt in itertools.product([0,1],repeat=n)]
times=[k/8 for k in range(4,8*(n-1))]
for pb in B:
  for pc in B:
    for t in times:
      x=pos(pb,t);y=pos(pc,t-0.5)
      if x and y and abs(x[0]-y[0])<1e-9 and abs(x[1]-y[1])<1e-9: meet=True;break
    if meet: break
  if meet: break
print('6 meet found:',meet)
# 7 LP bound check via scipy
from scipy.optimize import linprog
# maximize R s.t. R<=1+b, R<=2+2a-2b, R<=3-2a-2b, 0<=a<=b
r=linprog([-1,0,0],A_ub=[[1,0,-1],[1,-2,2],[1,2,2],[0,1,-1]],b_ub=[1,2,3,0],bounds=[(0,None)]*3);print('7 LP',r.x)
# 8 sugar partial sums
s=0;mx=0
for k in range(1,10000): s+= (1 if k%2 else -1)/k; mx=max(mx,s)
print('8',mx)
# 10 calculator
print('10',sorted({F(a+b,c) for c in range(1,200) for a in range(1,2000) for b in [ (11-F(a,1))*c ] if b==int(b) and b>0 and b+F(a,c)==14}))
# 15 marker paths: black squares; top row blacks at cols 1,3,5,7 (0-indexed) assume (r+c) odd is black with r=0 top
def cnt(color):
  tot=0
  for c0 in range(8):
    if (0+c0)%2!=color: continue
    ways={c0:1}
    for r in range(1,8):
      nw={}
      for c,w in ways.items():
        for d in (-1,1):
          if 0<=c+d<8: nw[c+d]=nw.get(c+d,0)+w
      ways=nw
    tot+=sum(ways.values())
  return tot
print('15',cnt(0),cnt(1))
# 16
def nonrep(m,n): return [v for v in range(1,m*n) if not any((v-n*j)%m==0 for j in range(v//n+1))]
print('16',[(m,n,len(nonrep(m,n)),58 in nonrep(m,n)) for m,n in [(6,15),(8,11),(10,13),(11,14)] if math.gcd(m,n)==1]+[(m,n) for m in range(2,80) for n in range(m+1,80) if math.gcd(m,n)==1 and len(nonrep(m,n))==35 and 58 in nonrep(m,n)])
# 18
print('18',10+50-20)
# 19 small analog: 10 questions -> blocks 4,3,2,1 + controls; verify with all lie positions
def run(secret,nbits,blocks,liepos):
  qcount=[0]
  def ask(true):
    qcount[0]+=1
    return (not true) if qcount[0]==liepos else true
  bits=[];i=0;used=False
  for bs in blocks:
    blk=[ask((secret>>(i+j))&1==1) for j in range(bs)]
    if not used:
      lied=any(blk[j]!=((secret>>(i+j))&1==1) for j in range(bs))
      ctrl=ask(lied)
      if ctrl:
        used=True
        blk=[ask((secret>>(i+j))&1==1) for j in range(bs)]
    bits+=blk;i+=bs
  return sum(int(b)<<k for k,b in enumerate(bits)),qcount[0]
nb=10;blocks=[4,3,2,1];mx=0
for s in range(2**nb):
  for lp in range(0,20):
    v,q=run(s,nb,blocks,lp);assert v==s,(s,lp);mx=max(mx,q)
print('19 ok max questions',mx,'bound',nb+len(blocks)+1)
# 17 laptop: rectangle w x h, center at table corner (table = quadrant x<=0,y<=0); overlap area vs rotation
def clip(poly,edge):  # keep points with edge(p)>=0, edge linear
  out=[]
  for i in range(len(poly)):
    a,b=poly[i-1],poly[i];fa,fb=edge(a),edge(b)
    if fb>=0:
      if fa<0: t=fa/(fa-fb);out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
      out.append(b)
    elif fa>=0: t=fa/(fa-fb);out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
  return out
def area(p): return abs(sum(p[i-1][0]*p[i][1]-p[i][0]*p[i-1][1] for i in range(len(p))))/2
for w,h in [(2,1),(1.5,1),(1,1)]:
  best=None
  for k in range(0,3600):
    th=k*math.pi/3600*2
    R=[(x*math.cos(th)-y*math.sin(th),x*math.sin(th)+y*math.cos(th)) for x,y in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
    q=clip(clip(R,lambda p:-p[0]),lambda p:-p[1]);A=area(q) if len(q)>2 else 0
    if best is None or A<best[0]: best=(A,math.degrees(th),len(q))
  print('17',w,h,'min overlap',best,'h^2/4=',h*h/4,'total',w*h)
