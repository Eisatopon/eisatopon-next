import numpy as np
# page [0,10]x[0,20], spine x=0. fold line through (a,0)-(b,20)?? general: fold line segment with endpoints on page boundary not touching spine
# brute force: fold line through two boundary points (not on spine), fold the part NOT containing spine; reflect page corners of that part; overhang = max y - 20
W,H=10.0,20.0
def boundary(t):
  # perimeter param excluding spine: bottom (0..10), right (10..30), top (30..40)
  if t<=10: return np.array([t,0.0])
  if t<=30: return np.array([10.0,t-10])
  return np.array([40-t,20.0])
best=(0,None)
ts=np.linspace(0,40,801)
corners=[np.array(c) for c in ((10,0),(10,20))]
for i,t1 in enumerate(ts):
  for t2 in ts[i+1:]:
    P,Q=boundary(t1),boundary(t2)
    d=Q-P
    if np.linalg.norm(d)<1e-9: continue
    nrm=np.array([-d[1],d[0]])/np.linalg.norm(d)
    side=lambda X:np.dot(X-P,nrm)
    spine_side=np.sign(side(np.array([0,10.0])))
    # spine must be entirely on one side
    if np.sign(side(np.array([0,0.0])))*spine_side<0 or np.sign(side(np.array([0,20.0])))*spine_side<0: continue
    for C in corners:
      if np.sign(side(C))==-spine_side:
        R=C-2*side(C)*nrm
        if R[1]-20>best[0]: best=(R[1]-20,(P,Q,C))
print(best, 'candidates', 5*2**0.5, 10**0.5-5**0.5, 20**0.5-10**0.5, 10*5**0.5-2)
