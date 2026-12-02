import itertools
# UTC hours relative to 2023-11-05 00:00Z
OFF={'NY':-5,'CHI':-6,'LA':-8}  # standard offsets
SW={'NY':6,'CHI':7,'LA':9}      # UTC hour when DST ends (2am daylight)
def local(z,u):  # returns local clock hour (float) on a 24h scale, day offset ignored -> mod 24
  off=OFF[z]+(1 if u<SW[z] else 0)
  return (u+off)%24
def utc_of_local(z,h):  # h local hour (22,23,0,1); return list of utc instants (Nov4 evening / Nov5 early)
  res=[]
  for u in [x/1 for x in range(-12,24)]:
    if local(z,u)==h%24 and -12<=u<=12: res.append(u)
  return res
dur={('NY','LA'):6,('LA','NY'):6,('NY','CHI'):2,('CHI','NY'):2,('LA','CHI'):4,('CHI','LA'):4}
routes=list(dur)
deps=[22,23,0,1]
sols=[]
for rs in itertools.permutations(routes,4):
  for ds in itertools.permutations(deps):
    for us in itertools.product(*[utc_of_local(rs[i][0],ds[i]) for i in range(4)]):
      arr=[local(rs[i][1],us[i]+dur[rs[i]]) for i in range(4)]
      if len(set(arr))!=1: continue
      # A
      i=0;a=rs[0]
      if local(a[1],us[0]+1+dur[a])!=arr[0]: continue
      # B
      if ds[1]%24!=arr[1]: continue
      # C: apparent 2h, actual >=3
      c=rs[2]
      if (arr[2]-ds[2])%24!=2 or dur[c]<3: continue
      # D: same origin as another, 2 hours later (local clock)
      okD=any(rs[j][0]==rs[3][0] and (ds[3]-ds[j])%24==2 for j in range(3))
      if not okD: continue
      sols.append((rs,ds,us,arr[0]))
for s in sols: print(s)
print(len(sols))
