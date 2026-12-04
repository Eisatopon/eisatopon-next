import itertools
from functools import lru_cache
# configs as 4-bit tuples around table; adversary rotates after each move.
def rots(c): return {tuple(c[(i+k)%4] for i in range(4)) for k in range(4)}
def win(c): return len(set(c))==1
ALL=[c for c in itertools.product([0,1],repeat=4)]
pairs=[(0,1),(0,2)]  # adjacent, diagonal (by symmetry)
@lru_cache(None)
def solve(belief,depth):
    # belief: frozenset of configs (relative), none winning. returns strategy existence
    if depth==0: return False
    for pr in pairs:
        # we feel the two glasses: observation = their values
        obs={}
        for c in belief: obs.setdefault((c[pr[0]],c[pr[1]]),set()).add(c)
        ok=True
        for o,cs in obs.items():
            # choose new values for the two glasses
            good=False
            for nv in itertools.product([0,1],repeat=2):
                nb=set()
                for c in cs:
                    d=list(c); d[pr[0]],d[pr[1]]=nv; d=tuple(d)
                    if win(d): continue
                    nb|=rots(d)
                if not nb or solve(frozenset(nb),depth-1): good=True;break
            if not good: ok=False;break
        if ok: return True
    return False
start=frozenset(c for c in ALL if not win(c))
for d in range(1,8):
    if solve(start,d): print('9 solvable in',d,'moves'); break
else: print('9 no')
# verify explicit 5-step strategy against all start configs and all rotation sequences
import itertools
def run(c,rs):
    c=list(c)
    def rot(k):
        nonlocal c; c=[c[(i+k)%4] for i in range(4)]
    steps=[]
    for step in range(5):
        if len(set(c))==1: return True
        if step==0: c[0]=c[2]=1
        elif step==1: c[0]=c[1]=1
        elif step==2:
            if c[0]==0 or c[2]==0: c[0]=c[2]=1
            else: c[0]=0
        elif step==3:
            if c[0]==c[1]: c[0]^=1;c[1]^=1
            else: c[0]^=1;c[1]^=1
        elif step==4: c[0]^=1;c[2]^=1
        if len(set(c))==1: return True
        rot(rs[step])
    return len(set(c))==1
print('9 explicit strategy ok:',all(run(c,rs) for c in itertools.product([0,1],repeat=4) for rs in itertools.product(range(4),repeat=5)))
