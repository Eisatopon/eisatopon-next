exec(open('/home/user/work/v48.py').read().split('# 7 torches: polygon visibility by sampling')[1].split("both=")[0])
cand=[(x/2,y/2) for x in range(27) for y in range(9) if inside(x/2,y/2)]
cov={c:frozenset(q for q in pts if vis(c,q)) for c in cand}
allp=frozenset(pts)
sol=[(a,b) for i,a in enumerate(cand) for b in cand[i+1:] if cov[a]|cov[b]==allp]
print(len(sol),sol[:10])
