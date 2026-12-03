import itertools
from functools import lru_cache
from fractions import Fraction as F
# 18: determine heavier/lighter only
@lru_cache(None)
def need(u,h,l,g,depth):
    if u==0 and (h==0 or l==0): return True
    if u+h+l==0: return True
    if depth==0: return False
    tot=u+h+l+g
    for k in range(1,tot//2+1):
        # choose left counts (u1,h1,l1,g1) and right (u2,h2,l2,g2), each side k coins
        for u1 in range(min(u,k)+1):
         for h1 in range(min(h,k-u1)+1):
          for l1 in range(min(l,k-u1-h1)+1):
           g1=k-u1-h1-l1
           if g1>g: continue
           for u2 in range(min(u-u1,k)+1):
            for h2 in range(min(h-h1,k-u2)+1):
             for l2 in range(min(l-l1,k-u2-h2)+1):
              g2=k-u2-h2-l2
              if g2>g-g1: continue
              u0,h0,l0=u-u1-u2,h-h1-h2,l-l1-l2
              # outcome left heavy: fake in left heavy (u1,h1) or right light (u2,l2)
              Lh=(0,u1+h1,u2+l2); Rh=(0,u2+h2,u1+l1); Eq=(u0,h0,l0)
              ok=True
              for (uu,hh,ll) in (Lh,Rh,Eq):
                  if uu+hh+ll==0: continue
                  if not need(uu,hh,ll,tot-uu-hh-ll,depth-1): ok=False;break
              if ok: return True
    return False
for N in range(3,16):
    d=0
    while not need(N,0,0,0,d): d+=1
    print('18 N',N,'weighings',d)
