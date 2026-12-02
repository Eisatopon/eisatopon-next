import math
A=(0.0,0.0);B=(4.0,0.0);C=(1.5,3.0);H=(A,B,C);O=(1.8,1.0)
def d(p,q):return math.hypot(p[0]-q[0],p[1]-q[1])
def ok(P,Q):return sum(d(Q,h)<d(P,h)-1e-9 for h in H)>=2
def exitr(c,rad,th):  # ray from O direction th, farthest t with |O+t u - c|<=rad
  u=(math.cos(th),math.sin(th));w=(O[0]-c[0],O[1]-c[1])
  b=w[0]*u[0]+w[1]*u[1];cc=w[0]**2+w[1]**2-rad**2;disc=b*b-cc
  return -b+math.sqrt(disc) if disc>=0 else -1
def far(P):
  best=None
  for i,j in ((0,1),(1,2),(0,2)):
    for k in range(7200):
      th=2*math.pi*k/7200
      t=min(exitr(H[i],d(P,H[i]),th),exitr(H[j],d(P,H[j]),th))*(1-1e-7)
      if t<=0: continue
      Q=(O[0]+t*math.cos(th),O[1]+t*math.sin(th))
      if ok(P,Q) and (best is None or d(Q,O)>d(best,O)):best=Q
  return best
for T in [(100,-80),(-60,120),(300,300)]:
  P=(1.2,2.0);path=[P]
  for it in range(2000):
    if ok(P,T):path.append(T);P=T;break
    Q=far(P)
    if Q is None or d(Q,O)<=d(P,O): print('stuck',P,d(P,O));break
    P=Q;path.append(P)
  assert all(ok(path[i],path[i+1]) for i in range(len(path)-1))
  print(T,'reached' if P==T else 'no',len(path)-1,[round(d(p,O),1) for p in path[:12]])
