from itertools import permutations
seq=['μικρό','παράμεσος','μέσος','δείκτης','αντίχειρας','δείκτης','μέσος','παράμεσος']
print(3,seq[(2004-1)%8])
print(4,[n for n in range(1,10000) if n==5*(n%10)])
print(7,[(x,x*x,x*x-x) for x in range(40,50)])
# 11 σε σειρά
C=['φλιτζάνι','ποτήρι','κανάτα','βάζο']; Lq=['γάλα','λεμονάδα','τσάι','νερό']
sol=[]
for order in permutations(C):
  for liq in permutations(Lq):
    m=dict(zip(order,liq)); pos={c:i for i,c in enumerate(order)}; where={l:c for c,l in m.items()}
    if m['φλιτζάνι'] in('νερό','γάλα'): continue
    if m['βάζο'] in('λεμονάδα','νερό'): continue
    pl,pj,pt=pos[where['λεμονάδα']],pos['κανάτα'],pos[where['τσάι']]
    if not (min(pj,pt)<pl<max(pj,pt)): continue
    g=pos['ποτήρι']
    if abs(g-pos['βάζο'])!=1 or abs(g-pos[where['γάλα']])!=1 or where['γάλα']=='ποτήρι': continue
    sol.append(tuple(sorted(m.items())))
print(11,set(sol))
# 18 πλοία
N=['Ελ','Αγγ','Γαλ','Βρ','Ισπ']; T=[5,6,7,8,9]; G=['καφ','κακ','ρυζ','καλ','τσ']; D=['Μασ','Μαν','Γεν','Αμβ','ΠΣ']; K=['μαυ','μπλ','πρ','κοκ','λευ']
res=[]
for n in permutations(N):
  p={x:i for i,x in enumerate(n)}
  for t in permutations(T):
    tm=dict(zip(n,t))
    if tm['Ελ']!=6 or tm['Αγγ']!=9 or tm['Ισπ']!=7: continue
    tp={t[i]:i for i in range(5)}
    for k in permutations(K):
      if k[2]!='μαυ' or k[p['Γαλ']]!='μπλ' or t[k.index('μαυ')]!=8: continue
      if abs(k.index('λευ')-tp[7])!=1: continue
      for g in permutations(G):
        if g[p['Ελ']]!='καφ' or not (p['Γαλ']<g.index('καφ')): continue
        if g[0]!='καλ' and g[4]!='καλ': continue
        if abs(g.index('καλ')-g.index('ρυζ'))!=1: continue
        if abs(g.index('ρυζ')-k.index('πρ'))!=1: continue
        for d in permutations(D):
          if not (g.index('κακ')<d.index('Μασ')): continue
          if d[p['Βρ']]!='Μαν' or t[d.index('Γεν')]!=5: continue
          if not (d.index('Μασ')<p['Ισπ']): continue
          if d[k.index('κοκ')]!='Αμβ' or t[d.index('Αμβ')]!=6: continue
          res.append((n,t,k,g,d))
print(18,len(res)); 
for r in res: print(r[0][r[4].index('ΠΣ')], r[0][r[3].index('τσ')])
s=set()
for a in range(1,1000):
  for b in range(a,1000):
    if len(str(a))+len(str(b))!=4: continue
    ds=str(a)+str(b)
    if len(set(ds))!=4: continue
    c=a*b
    if len(str(c))==4 and sorted(str(c))==sorted(ds): s.add((a,b,c))
print(19,sorted(s))
