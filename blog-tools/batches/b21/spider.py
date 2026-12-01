import numpy as np, itertools
X,Y,Z=5.0,4.0,2.5
# faces: name -> (axis, value)
faces={'x0':(0,0),'x1':(0,X),'y0':(1,0),'y1':(1,Y),'z0':(2,0),'z1':(2,Z)}
dims=np.array([X,Y,Z])
def normal(f):
  a,v=faces[f];n=np.zeros(3);n[a]=1 if v>0 else -1;return n
def center(f):
  a,v=faces[f];c=dims/2;c=c.copy();c[a]=v;return c
def shared_edge(f,g):
  a1,v1=faces[f];a2,v2=faces[g]
  if a1==a2: return None
  a3=3-a1-a2
  p=np.zeros(3);p[a1]=v1;p[a2]=v2
  q=p.copy();q[a3]=dims[a3]
  return p,q
def rot(axis,ang):
  axis=axis/np.linalg.norm(axis);K=np.array([[0,-axis[2],axis[1]],[axis[2],0,-axis[0]],[-axis[1],axis[0],0]])
  return np.eye(3)+np.sin(ang)*K+(1-np.cos(ang))*K@K
# a 'map' is (R,t) : 3D point x -> R@x+t lying in plane of start face; then project to 2D basis
def unfold(seq):
  maps=[(np.eye(3),np.zeros(3))]
  for f,g in zip(seq,seq[1:]):
    R,t=maps[-1];e=shared_edge(f,g)
    if e is None: return None
    p,q=e;d=q-p
    best=None
    for ang in (np.pi/2,-np.pi/2):
      Rr=rot(d,ang);
      # rotate g about edge so that it becomes coplanar with f and on other side
      ng=Rr@normal(g)
      if not np.allclose(ng,normal(f)): continue
      cg=Rr@(center(g)-p)+p
      # cg must be away from f's center relative to edge
      if np.dot(cg-p,center(f)-p)<0 or True:
        # check side: vector from edge to cg perpendicular component opposite to f's center
        perp=lambda x:(x-p)-np.dot(x-p,d)/np.dot(d,d)*d
        if np.dot(perp(cg),perp(center(f)))<0: best=Rr
    if best is None: return None
    Rn=R@best; tn=R@(p-best@p)+t
    maps.append((Rn,tn))
  return maps
S=np.array([0,2,1.25]);Fp=np.array([5,0.5,1.5])
# 2D basis in start face x0 plane: use (y,z)
to2=lambda x:np.array([x[1],x[2]])
best=(1e9,None)
names=list(faces)
for L in range(2,7):
  for mid in itertools.permutations([n for n in names if n not in('x0','x1')],L-2):
    seq=['x0',*mid,'x1']
    m=unfold(seq)
    if m is None: continue
    A=to2(m[0][0]@S+m[0][1]);B=to2(m[-1][0]@Fp+m[-1][1])
    # validity: segment crosses each shared edge segment
    ok=True
    for k,(f,g) in enumerate(zip(seq,seq[1:])):
      p,q=shared_edge(f,g);R,t=m[k]
      P=to2(R@p+t);Q=to2(R@q+t)
      # intersection of AB with PQ
      M=np.array([B-A,P-Q]).T
      if abs(np.linalg.det(M))<1e-12: ok=False;break
      s,u=np.linalg.solve(M,P-A)
      if not(0<=s<=1 and -1e-9<=u<=1+1e-9): ok=False;break
    if ok:
      d=np.linalg.norm(B-A)
      if d<best[0]: best=(d,seq)
      print(round(d,4),seq)
print('BEST',best)
