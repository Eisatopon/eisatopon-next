from itertools import permutations as P
import datetime, sympy as sp
# 10 order: rank list best first
N=['Al','Di','El','Io','St']
for o in P(N):
    r={n:i for i,n in enumerate(o)}
    s1=set(o[:2])=={'Al','El'}
    s2=not s1
    s3=min(r['St'],r['Io'])<r['Di']<max(r['St'],r['Io'])
    s4=r['Io']==1
    s5=r['Io']>r['El']
    s6=sum([s1,s2,s3,s4,s5])==3
    st={'St':[s1],'Io':[s2,s5],'Di':[s3],'Al':[s4],'El':[s6]}
    # each person: all statements true or all false? use: truth-tellers above liars
    tv={}
    ok=True
    for n,l in st.items():
        if len(set(l))>1: ok=False
        tv[n]=l[0]
    if not ok: continue
    if all(r[a]<r[b] for a in N for b in N if tv[a] and not tv[b]): print(10,o,tv)
# 12 non-leap? last year unknown; try 2024 and 2025
for y in (2023,2024,2025):
    d0=datetime.date(y,8,8)
    for p in sp.primerange(2,80):
        for k in range(6):
            start=d0-datetime.timedelta(days=p*k)
            ds=[start+datetime.timedelta(days=p*i) for i in range(6)]
            if any(d.year!=y for d in ds): continue
            ms=[d.month for d in ds]; dd=[d.day for d in ds]
            if len(set(ms))<6 or any(abs(a-b)==1 for a in ms for b in ms): continue
            if len(set(dd))<6: continue
            print(12,y,p,[d.strftime('%d/%m') for d in ds])
# 15 clock: six consecutive fixed (cyclic), others permuted; adjacent sums prime
from sympy import isprime
sols=set()
for s in range(12):
    fixed=[(s+i)%12 for i in range(6)]
    free=[i for i in range(12) if i not in fixed]
    vals=[i+1 for i in free]
    for p in P(vals):
        a=[0]*12
        for i in fixed: a[i]=i+1
        for i,v in zip(free,p): a[i]=v
        if all(isprime(a[i]+a[(i+1)%12]) for i in range(12)): sols.add(tuple(a))
print(15,len(sols),list(sols)[:4])
