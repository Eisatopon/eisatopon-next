import chess
b=chess.Board('1b2R1q1/3n4/Q5p1/1R2N2B/r4nK1/r7/3Bk3/8 w - - 0 1')
print(b);print('legal moves',b.legal_moves.count(),'check?',b.is_check())
mates=[];cnt=0
for m in b.legal_moves:
    b.push(m);
    if b.is_checkmate(): mates.append(b.peek().uci())
    b.pop()
print('mates in 1',len(mates),mates)
b2=chess.Board('8/p2Q2pp/p1PPP1p1/R1pkp1R1/7p/3K4/8/8 w - - 0 1');print(b2);print(b2.is_check(),b2.status())
for ep in ('c6','e6'):
    pass
# chess retro 10: odd closed walk of king from e1 with blocked squares
import itertools
blocked={'a2','b2','c2','d2','e2','g2','h2','f3','a1','b1','c1','d1','f1','g1','h1'}
# also black pieces on ranks 7,8 occupied
for f in 'abcdefgh': blocked|={f+'7',f+'8'}
sq=[f+str(r) for f in 'abcdefgh' for r in range(1,9)]
def nb(s):
    f,r=ord(s[0]),int(s[1])
    for df in (-1,0,1):
        for dr in (-1,0,1):
            if (df or dr) and 97<=f+df<=104 and 1<=r+dr<=8:
                t=chr(f+df)+str(r+dr)
                if t not in blocked: yield t
# BFS on (square,parity)
from collections import deque
d={('e1',0):0};q=deque([('e1',0)])
while q:
    s,p=q.popleft()
    for t in nb(s):
        if (t,1-p) not in d: d[(t,1-p)]=d[(s,p)]+1;q.append((t,1-p))
print('shortest odd closed king walk e1->e1:',d.get(('e1',1)))
