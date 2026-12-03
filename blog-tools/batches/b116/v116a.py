import itertools
S=['gB','bT','gC','kT','yC','rB','kC','yT','rC','bC']
def n(m,*s): return int(''.join(str(m[x]) for x in s))
sols=[]
for p in itertools.permutations(range(10)):
    m=dict(zip(S,p))
    if 0 in (m['gB'],m['gC'],m['yC'],m['rB'],m['bT']): continue
    A=n(m,'gB','bT','gC');B=n(m,'gC','kT');C=n(m,'yC','rB')
    D=n(m,'rB','kT','rB');E=n(m,'yC','kC');Fv=n(m,'gB','yT','kT')
    G=n(m,'bT','bT');H=n(m,'rB','kC','gB');I=n(m,'gB','rC','bC')
    if A!=B*C or D+E!=Fv or G+H!=I: continue
    if A-D!=G or B*E!=H or C+Fv!=I: continue
    sols.append(dict(m))
print(len(sols),sols)
