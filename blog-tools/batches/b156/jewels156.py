import itertools
L=['Am','Fa','So']; T=['Al','Ba','Ka']; J=['D','E','R']
res=set()
for lj in itertools.permutations(J):           # lady -> jewel
  jl=dict(zip(L,lj))
  for tl in itertools.permutations(L):         # thief -> lady
    th=dict(zip(T,tl)); stolen={t:jl[th[t]] for t in T}
    for age in itertools.permutations(range(3)):   # lady age rank (2=oldest)
      ag=dict(zip(L,age))
      for dang in itertools.permutations(range(3)):  # danger rank (2=most)
        dg=dict(zip(T,dang))
        for married in itertools.product([0,1],repeat=3):
          mr=dict(zip(T,married))
          for only in itertools.product([0,1],repeat=3):
            oc=dict(zip(T,only))
            # brother-in-law: Ka married to Al's sister (Al not only child, Ka married) or Al married to Ka's sister
            bil=(mr['Ka'] and not oc['Al']) or (mr['Al'] and not oc['Ka'])
            if not bil: continue
            dthief=[t for t in T if stolen[t]=='D'][0]; ethief=[t for t in T if stolen[t]=='E'][0]
            emlady=[l for l in L if jl[l]=='E'][0]
            if mr[dthief] or dg[dthief]!=2: continue           # A
            if not ag['Am']<ag[emlady]: continue                # B
            if ag[th['Ka']]!=2 or not dg['Ka']<dg[ethief]: continue  # C
            amthief=[t for t in T if th[t]=='Am'][0]
            if not oc[amthief]: continue                         # D
            if th['Al']=='Fa': continue                          # E
            res.add(tuple((t,stolen[t],th[t]) for t in T))
print(len(res)); [print(r) for r in res]
