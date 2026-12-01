from collections import deque
# plates: state = tuple of piles (max 2 piles), each pile tuple bottom->top
start=(tuple('BWBWBWBW'),)
def norm(piles): return tuple(sorted(p for p in piles if p))
def goal(piles): return len(piles)==1 and ''.join(piles[0]) in ('BBBBWWWW','WWWWBBBB')
def moves(piles):
  piles=list(piles)
  for i,p in enumerate(piles):
    for k in range(1,len(p)+1):
      blk=p[-k:];rest=p[:-k]
      others=[q for j,q in enumerate(piles) if j!=i]
      # onto another pile
      for j,q in enumerate(others):
        new=others[:j]+[q+blk]+others[j+1:]+[rest]
        yield norm(new)
      # onto table as new pile
      new=others+[rest,blk]
      if len([x for x in new if x])<=2: yield norm(new)
s=norm(start);D={s:0};Q=deque([s])
while Q:
  u=Q.popleft()
  if goal(u): print('plates moves',D[u],u);break
  for v in moves(u):
    if v not in D: D[v]=D[u]+1;Q.append(v)
