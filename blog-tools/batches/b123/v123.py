from collections import deque
from fractions import Fraction as F
import chess
def bfs(cap,start,goal):
    prev={start:None};q=deque([start])
    while q:
        s=q.popleft()
        if goal(s):
            path=[]
            while s: path.append(s); s=prev[s]
            return path[::-1]
        for i in range(len(cap)):
            for j in range(len(cap)):
                if i!=j and s[i]>0 and s[j]<cap[j]:
                    m=min(s[i],cap[j]-s[j]);t=list(s);t[i]-=m;t[j]+=m;t=tuple(t)
                    if t not in prev: prev[t]=s;q.append(t)
p=bfs((10,10,5,4),(10,10,0,0),lambda s:s[2]==3 and s[3]==3);print('15',len(p)-1,p)
p=bfs((19,13,7),(0,13,7),lambda s:sorted(s).count(10)==2);print('19',len(p)-1,p)
# 0
print('0',[(a,b,c) for a in range(7) for b in range(7) for c in range(7) if a+b==5 and b+c==4 and a+b+c==6])
# 1 dog laps boy
t=1/(F(1,4)-F(1,6));print('1',2*t)
# 2 clock
print('2',sum([11,12,1,2]),sum([10,9,3,4]),sum([8,7,6,5]))
print('5',F(110-100,2),'cents'); print('7',255)
# 8
b=chess.Board(); 
for m in ['g1f3','e7e6','f3g1','e6e5']: b.push_uci(m)
print('8',b.board_fen(),b.turn==chess.WHITE, b.is_valid())
print('9 min',15)
N=next(n for n in range(1,10**6) if n%35==25 and n%45==35 and n%55==45);print('17',N)
print('18',6*(6/F(3,2)))
