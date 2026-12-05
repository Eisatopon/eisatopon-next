from itertools import product,permutations
import math
# 1 υπάλληλοι
names='Alex Betty Carol Dan Earl Fay George Harry'.split()
sports=['Ποδ','Κρ','Βολ','Μπαντ','Τεν','Μπασ','Χοκ','Πινγκ']
deps='PAM'
sols=set()
for d in product(deps,repeat=8):
    D=dict(zip(names,d))
    if any(list(d).count(x)>3 for x in deps): continue
    if D['Dan']!='A' or D['Fay']!='P' or [n for n in names if D[n]=='P']!=['Alex','Fay']: continue
    if D['Earl']=='A' or D['Harry']=='A' or D['Carol']=='M' or D['George']=='A': continue
    for sp in permutations(sports):
        S=dict(zip(names,sp))
        if S['Alex']!='Πινγκ' or S['Carol']!='Χοκ': continue
        if S['Dan'] in('Ποδ','Κρ') or S['George'] in('Κρ','Μπαντ') or S['Harry']=='Κρ': continue
        A=[n for n in names if D[n]=='A']
        if not any(S[n]=='Ποδ' for n in A): continue
        if any(D[n]!='P' for n in names if S[n]=='Βολ'): continue
        if any(S[n] in('Μπαντ','Τεν') for n in A): continue
        sols.add((tuple(A),D['Earl']))
print(1,sols)
# 2 πιάνο
def Lmin(a,b,w):
    best=1e9
    for i in range(1,9000):
        t=i/9000*math.pi/2
        L=(a-w*math.cos(t))/math.sin(t)+(b-w*math.sin(t))/math.cos(t)
        best=min(best,L)
    return best
lo,hi=63.0,200.0
for _ in range(60):
    mid=(lo+hi)/2
    if Lmin(130,mid,63)>=152: hi=mid
    else: lo=mid
print(2,hi)
print(4,0.5*math.radians(90+33.92)/math.cos(math.pi/4))
# 9 7,11
s=[]
for a in range(1,712):
  for b in range(a,712-a):
    for c in range(b,712-a-b):
      d=711-a-b-c
      if d>=c and a*b*c*d==711000000: s.append((a,b,c,d))
print(9,s)
print(11,[n for n in range(100,250) if sorted(abs(n-g) for g in (163,169,178,182))==[1,3,10,16]])
print(13,[n for n in range(100,1000) if all(int(x)%2==0 for x in str(n)) and len(set(str(n)))==3 and sum(map(int,str(n)))==12 and str(n)[1]>str(n)[0] and n-int(str(n)[::-1])==198])
print(14,(7+7)*(7+1/7))
print(19,2**50*0.001/12/5280)
