import itertools
from fractions import Fraction as F
# 5
best=None
for ops in itertools.product('+*',repeat=8):
    e='1'+''.join(o+str(i+2) for i,o in enumerate(ops)); v=eval(e)
    if best is None or v<best[0]: best=(v,e)
print('5:',best)
# 6
print('6: extra days approx', 2*30.44+310)
# 8 billiard difference triangle
sols=[]
for bot in itertools.permutations(range(1,16),5):
    rows=[list(bot)];ok=True;used=set(bot)
    while len(rows[-1])>1:
        r=[abs(rows[-1][i]-rows[-1][i+1]) for i in range(len(rows[-1])-1)]
        if any(x==0 or x in used for x in r) or len(set(r))<len(r): ok=False;break
        used|=set(r);rows.append(r)
    if ok: sols.append(rows[::-1])
print('8:',len(sols),sols)
# 9
print('9:',[(A,B) for A in range(10) for B in range(1,10) if (10*B+A)**A==1760+B])
# 10
print('10:',[(n,n*n) for n in range(100,1000) if len(str(n*n))==6 and str(n*n)[1:3]=='00'])
# 16
vals=sorted(set((60*(F(p[0],p[1])+F(p[2],p[3])+F(p[4],p[5])),p) for p in itertools.permutations(range(1,7))))
print('16:',vals[:3])
# 19 star
names='T L R BL BR a b c d e'.split()
lines=[(('T','b','d','BR'),13),(('T','a','c','BL'),16),(('L','c','e','BR'),21),(('R','d','e','BL'),30),(('L','a','b','R'),10)]
s=[]
for p in itertools.permutations(range(10)):
    v=dict(zip(names,p))
    if all(sum(v[x] for x in L)==t for L,t in lines): s.append(v)
print('19:',len(s),s[:4])
# 20
cnt=[]
for P in [1]:
  for digs in itertools.permutations([d for d in range(10) if d!=1],8):
    W,H,I,T,E,A,R,C=digs
    if W==0: continue
    N=None
    a=W*10000+H*1000+I*100+T*10+E; b=W*10000+A*1000+T*100+E*10+R; s2=a+b
    st=str(s2)
    if len(st)==6 and st[0]=='1' and int(st[1])==I and int(st[2])==C and int(st[4])==I and int(st[5])==C:
      Nn=int(st[3])
      if Nn not in (1,W,H,I,T,E,A,R,C): cnt.append((a,b,s2))
print('20:',cnt)
