from functools import lru_cache
import itertools, sys
sys.setrecursionlimit(100000)
# hats: segment of g empty cells between two filled cells; same=True if end colors equal.
# Also path segments with one free end not needed (cycle). A move: put color c at position i (0..g-1) without creating adjacent equal.
@lru_cache(None)
def G(g,same):
  # ends: left color 0; right color 0 if same else 1
  if g==0: return 0
  L=0;R=0 if same else 1
  opts=set()
  for i in range(g):
    for c in (0,1):
      if i==0 and c==L: continue
      if i==g-1 and c==R: continue
      # left segment: g1=i cells between L and c ; right: g-1-i between c and R
      a=G(i,L==c); b=G(g-1-i,c==R)
      opts.add(a^b)
  m=0
  while m in opts: m+=1
  return m
# sanity: brute force small cycles
def brute(n):
  @lru_cache(None)
  def w(st):
    st=list(st);moves=False
    for i in range(n):
      if st[i]==-1:
        for c in (0,1):
          if st[(i-1)%n]!=c and st[(i+1)%n]!=c:
            st[i]=c;r=w(tuple(st));st[i]=-1
            if not r: return True
    return False
  return w(tuple([-1]*n))
for n in (3,5,7,9,11):
  print(n,'brute first wins',brute(n),'grundy after first move',G(n-1,True))
print('129: G(128,same)=',G(128,True),'-> Renos', 'loses' if G(128,True)==0 else 'wins')
# patrol: 4x4 grid graph, Chinese postman
import networkx as nx
Gr=nx.grid_2d_graph(4,4)
odd=[v for v in Gr if Gr.degree(v)%2]
best=min(sum(nx.shortest_path_length(Gr,a,b) for a,b in m) for m in (
  [tuple(p) for p in pairs] for pairs in (lambda o: (lambda f: f(f,o))(lambda f,o: [[ (o[0],o[k]) ]+rest for k in range(1,len(o)) for rest in f(f,o[1:k]+o[k+1:])] if o else [[]]))(odd)))
print('patrol minutes',Gr.number_of_edges()+best)
# street number
for n in range(10000,100000):
  d=list(map(int,str(n)))
  if sum(d)==23 and eval('*'.join(map(str,d)))==512 and n//100==13*(n%100)+14 and n%100>14: print('street',n)
