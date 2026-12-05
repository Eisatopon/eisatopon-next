from itertools import permutations,combinations
from fractions import Fraction as F
s=[]
for p in permutations('123456789'):
    a=int(''.join(p[:4])); b=int(''.join(p[4:]))
    if 3*a==b: s.append((a,b))
print(0,s)
P=[(r,c) for r in range(6) for c in range(6) if 2<=r<=3 or 2<=c<=3]; S=set(P); n=0
for a,b in combinations(P,2):
    dx,dy=b[0]-a[0],b[1]-a[1]
    c=(b[0]-dy,b[1]+dx); d=(a[0]-dy,a[1]+dx)
    if c in S and d in S: n+=1
print(4,len(P),n//2)
# 6 ουρά
Nm=['Bob','Keeley','Rachael','Eilish','Amy']; TV=['Simp','Corrie','East','DH','Neigh']; De=['Γαλ','Αυσ','Αγγ','Αφρ','Ιτα']
Ag=[14,21,46,52,81]; Ha=['afro','long','straight','curly','bald']; Li=['town','city','village','farm','hostel']
res=[]
for n in permutations(Nm):
  if n[0]!='Bob': continue
  for t in permutations(TV):
    if t[2]!='DH' or t[n.index('Amy')]!='East' or abs(t.index('DH')-t.index('Neigh'))!=1: continue
    for d in permutations(De):
      if d[3]!='Αγγ' or d[t.index('DH')]!='Αφρ' or not d.index('Αφρ')>n.index('Rachael'): continue
      for h in permutations(Ha):
        if h[d.index('Αυσ')]!='straight' or h[d.index('Ιτα')]!='long' or h[t.index('Corrie')]!='long': continue
        if abs(t.index('Corrie')-h.index('afro'))!=1 or abs(n.index('Rachael')-h.index('afro'))!=1: continue
        e=n.index('Eilish'); 
        if abs(e-h.index('straight'))==1: continue
        for a in permutations(Ag):
          if a[4]!=14 or h[a.index(46)]!='bald': continue
          for l in permutations(Li):
            if l[a.index(52)]!='village' or l[n.index('Keeley')]!='village' or l[a.index(21)]!='hostel' or l[a.index(81)]!='farm' or l[d.index('Γαλ')]!='town': continue
            if abs(t.index('Simp')-l.index('hostel'))!=1: continue
            res.append((n,t,d,a,h,l))
print(6,len(res))
for r in res: print(r)
# 18 ζέβρα
H=range(5); sol=[]
for col in permutations(['κοκ','πρ','ιβ','κιτ','μπλ']):
  if col.index('πρ')!=col.index('ιβ')+1: continue
  for nat in permutations(['Αγγ','Ισπ','Ουκ','Νορ','Ιαπ']):
    if nat[0]!='Νορ' or col[nat.index('Αγγ')]!='κοκ' or abs(0-col.index('μπλ'))!=1: continue
    for dr in permutations(['καφ','τσ','γαλ','χυμ','νερ']):
      if dr[2]!='γαλ' or dr[col.index('πρ')]!='καφ' or dr[nat.index('Ουκ')]!='τσ': continue
      for job in permutations(['ξυλ','δασ','κηπ','γιατ','φουρ']):
        if col[job.index('δασ')]!='κιτ' or dr[job.index('γιατ')]!='χυμ' or nat[job.index('φουρ')]!='Ιαπ': continue
        for pet in permutations(['σκ','σαλ','αλ','αλογ','ζεβ']):
          if pet[nat.index('Ισπ')]!='σκ' or pet[job.index('ξυλ')]!='σαλ': continue
          if abs(job.index('κηπ')-pet.index('αλ'))!=1 or abs(job.index('δασ')-pet.index('αλογ'))!=1: continue
          sol.append((nat[dr.index('νερ')],nat[pet.index('ζεβ')]))
print(18,set(sol))
print(13,[d for d in range(7) if (d+3)%7 in ((-(d-3))%7,) ])
