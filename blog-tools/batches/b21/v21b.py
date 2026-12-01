from fractions import Fraction as F
def run(x,y):
  s=[x,y]
  for i in range(2,1000):
    und=((i-1)%2==0)
    s.append(s[-1]-s[-2] if und else s[-1]/s[-2])
  return s
for x,y in [(F(5),F(-7)),(F(1,3),F(11))]:
  s=run(x,y);print('sum',sum(s),'closes', run(x,y)[:2]==[x,y])
# hens: day-indexing variants. H hens; each hen lays 1 egg per day from its start day.
def best(D=360,G=90,first_day=1,lays_on_birth=True):
  # dp over cutoff: keep eggs laid on days < c, sell eggs laid on days >= c (threshold policy is optimal)
  res=0
  for c in range(1,D+2):
    start={first_day:1}
    hens=0;sold=0;newh={}
    for d in range(1,D+1):
      hens+=newh.get(d,0)+ (1 if d==first_day else 0)
      eggs=hens if lays_on_birth else hens-newh.get(d,0)-(1 if d==first_day else 0)
      if d<c: newh[d+G]=newh.get(d+G,0)+eggs
      else: sold+=eggs
    res=max(res,sold)
  return res
for fd in (1,):
  for lob in (True,False):
    print('hens first',fd,'lays_on_birth',lob,best(first_day=fd,lays_on_birth=lob))
