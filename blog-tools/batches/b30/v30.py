import math, random
from math import gcd
def maxrefl(theta_deg,trials=200000):
  # unfolding: rays from origin at angles k*theta; count multiples of theta strictly inside open interval of length 180 (line directions), maximise
  th=theta_deg
  best=0
  for i in range(20000):
    a=random.uniform(-180,180)
    # line crosses rays with angle in (a, a+180); the beam starts inside wedge (0,th) coming from infinity: need wedge (0,th) to intersect...
    # count k with k*th in (a,a+180), and require that the interval contains the wedge start ray direction region i.e. 0..th overlaps start
    ks=[k for k in range(-40,40) if a < k*th < a+180]
    # beam comes from infinity inside wedge (0,th): its backward direction lies in (0,th) => the interval end a+180 or start a lies within (0,th)?
    if 0 < a < th or 0 < a+180 < th:
      # exclude the wedge's own rays that the beam does not cross: beam asymptotic direction in wedge => crossings are all rays in interval except none
      best=max(best,len([k for k in ks if not (k==0 and 0<a<th) ]))
  return best
# direct simulation instead: reflect a ray inside wedge
def sim(th,trials=300000):
  t=math.radians(th);best=0
  for _ in range(trials):
    # start far away inside wedge? start at random point inside wedge with random direction, count reflections forward
    r=random.uniform(0.1,10);phi=random.uniform(0.0001,t-0.0001)
    x,y=r*math.cos(phi),r*math.sin(phi)
    d=random.uniform(0,2*math.pi);dx,dy=math.cos(d),math.sin(d)
    n=0
    for _ in range(100):
      # intersect with mirror 1 (y=0,x>0) and mirror2 (angle t)
      cands=[]
      if dy<-1e-12:
        s=-y/dy
        if s>1e-9 and x+s*dx>0: cands.append((s,1))
      nx,ny=-math.sin(t),math.cos(t)  # normal of mirror2 line through origin
      den=dx*nx+dy*ny
      if abs(den)>1e-12:
        s=-(x*nx+y*ny)/den
        px,py=x+s*dx,y+s*dy
        if s>1e-9 and px*math.cos(t)+py*math.sin(t)>0: cands.append((s,2))
      if not cands: break
      s,m=min(cands);x,y=x+s*dx,y+s*dy;n+=1
      if m==1: dy=-dy
      else:
        dot=dx*nx+dy*ny;dx,dy=dx-2*dot*nx,dy-2*dot*ny
    best=max(best,n)
  return best
for th in (20,25,90,60,45,40):
  print(th,'sim max reflections',sim(th),'ceil(180/th)',math.ceil(180/th))
# giraffe
print('giraffe',50*3**0.5+3*(30+10*3**0.5)+9*math.pi)
# phone count
from math import factorial as f
tot=6*f(8)//f(4)+f(8)//f(5)+3*f(8)//(f(4)*f(2))
print('phone',tot)
