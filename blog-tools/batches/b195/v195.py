import itertools,math
from fractions import Fraction as F
print('0',F(28)/(1+F(2,3)+F(1,3)+F(1,3)))
# 3 at least below 15 in all four = 100 - sum(>=15) if achievable
print('3',100-(30+25+20+15))
# 5 parity BFS on number of tails
reach={0}; fr=[0]
while fr:
    t=fr.pop(); 
    for k in range(5):  # flip k tails and 4-k heads
        if k<=t and 4-k<=7-t:
            n=t-k+(4-k)
            if n not in reach: reach.add(n); fr.append(n)
print('5 reachable tails counts',sorted(reach))
# 6
print('6',sum(range(1,17))-16, sum(range(1,16)))
# 8 coupon
for s in range(0,91):
    c=90-s
    if 9*c==s+c: print('8 sugar',s,'coupon',c)
# 9
from collections import Counter
cnt=Counter(sum(x) for x in itertools.product([0,1],repeat=4)); print('9 2+2:',cnt[2],'3+1:',cnt[1]+cnt[3])
# 11
print('11',(100-4)//2)
# 12
ops=[lambda x:x+3,lambda x:x-3,lambda x:x*3,lambda x:x/3]
vals=[]
for p in itertools.permutations(range(4)):
    x=F(21)
    for i in p: x=ops[i](x) if i!=3 else x/3
    vals.append(x)
print('12 max',max(vals),'min',min(vals))
# 13 weather two states R/N: today R, day-before-yesterday R, today != yesterday
print('13 yesterday', [y for y in 'RN' if y!='R'])
# 14 dates
md=[31,29,31,30,31,30,31,31,30,31,30,31]
ds=lambda n:sum(map(int,str(n)))
s=[(d,m) for m in range(1,13) for d in range(1,md[m-1]+1) if ds(d)+ds(m)==m]
print('14',len(s),s)
# 15 Cerberus, seconds
def asleep(t,start,sl,aw):
    if t<start: return False
    return (t-start)%(60*(sl+aw))<60*sl
for t in range(0,60*60*24):
    if all(all(asleep(u,60*st,sl,aw) for u in range(t,t+10)) for st,sl,aw in [(0,2,9),(1,2,4),(3,2,5)]):
        print('15 first window starts at',t/60,'min, pass done at', (t+10)/60); break
# 16 grapes hex adjacency
rows=[5,4,3,2,1]; pts=[]
for r,n in enumerate(rows):
    for i in range(n): pts.append((r, i+r/2))
def adj(a,b):
    dy=(a[0]-b[0])*math.sqrt(3)/2; dx=a[1]-b[1]; return abs(dx*dx+dy*dy-1)<1e-9
start=(3,1.5); dist={start:0}; q=[start]
while q:
    a=q.pop(0)
    for b in pts:
        if b not in dist and adj(a,b): dist[b]=dist[a]+1; q.append(b)
print('16 days',max(dist.values()), len(dist)==len(pts))
# 13 proper: statement made on day D-2. Variables D-3,D-1 ; D-2=R, D=R
res=[]
for d3,d1 in itertools.product('RN',repeat=2):
    w={-3:d3,-2:'R',-1:d1,0:'R'}
    ok = w[-2]!=w[-3] and (w[-1]!=w[-3] or w[0]==w[-2]) and (w[-1]!=w[-2] or w[0]==w[-3])
    if ok: res.append(d1)
print('13 yesterday options',res); assert res==['N']
