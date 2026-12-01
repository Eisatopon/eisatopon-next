import numpy as np
# courtyard: corridor [30,40]x[0,40], left [15,30]x[10,30], right [40,70]x[10,30]
walls=[((30,0),(30,10)),((40,0),(40,10)),((30,30),(30,40)),((40,30),(40,40)),
 ((15,10),(30,10)),((15,10),(15,30)),((15,30),(30,30)),
 ((40,10),(70,10)),((70,10),(70,30)),((40,30),(70,30))]
def inside(x,y):
  return (30<=x<=40 and 0<=y<=40) or (15<=x<=30 and 10<=y<=30) or (40<=x<=70 and 10<=y<=30)
def cross(p,q,a,b):
  def o(p,q,r): return (q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
  d1,d2,d3,d4=o(a,b,p),o(a,b,q),o(p,q,a),o(p,q,b)
  return d1*d2<0 and d3*d4<0
gx=np.concatenate([np.linspace(30+1e-9,40-1e-9,200),[30+1e-9,40-1e-9]])
def visible(x,y):
  for g in gx:
    for gy in (0,40):
      if not any(cross((x,y),(g,gy),a,b) for a,b in walls): return True
  return False
h=0.25;inv=0;tot=0
for x in np.arange(15+h/2,70,h):
  for y in np.arange(h/2,40,h):
    if inside(x,y):
      tot+=1
      if not visible(x,y): inv+=1
print('total',tot*h*h,'invisible',inv*h*h)
