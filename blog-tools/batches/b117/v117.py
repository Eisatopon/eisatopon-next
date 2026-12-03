import json,re,html,math
from fractions import Fraction as F
ids=open('b117/ids.txt').read().split()
c=json.load(open(f'b117/{ids[1]}.json'))['content'];t=html.unescape(re.sub(r'<[^>]+>',' ',c))
a=t.index('1788696')+8;nums=[int(x) for x in re.findall(r'\b\d\d\b',t[a:])][:400]
print('1 count',len(nums));G=[nums[i*20:(i+1)*20] for i in range(20)]
best=(0,)
for i in range(20):
    for j in range(20):
        for di,dj in ((0,1),(1,0),(1,1),(1,-1)):
            cells=[(i+k*di,j+k*dj) for k in range(4)]
            if all(0<=x<20 and 0<=y<20 for x,y in cells):
                p=math.prod(G[x][y] for x,y in cells)
                if p>best[0]: best=(p,[G[x][y] for x,y in cells],cells[0],(di,dj))
print('1',best)
# check example 26 63 78 14 exists diagonally
# 2
res=[]
for n in range(10,100):
    for d in range(n+1,100):
        a,b=divmod(n,10);c2,e=divmod(d,10)
        if b==c2 and b!=0 and e!=0 and F(n,d)==F(a,e): res.append((n,d))
print('2',res,math.prod(F(n,d) for n,d in res))
# 4
N=10**6;s=bytearray([1])*N;s[0]=s[1]=0
for i in range(2,1000):
    if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
pr=[i for i in range(N) if s[i]]
best=(0,0)
pre=[0]
for p in pr: pre.append(pre[-1]+p)
for i in range(len(pr)):
    for j in range(i+best[0]+1,len(pr)+1):
        v=pre[j]-pre[i]
        if v>=N: break
        if s[v] and j-i>best[0]: best=(j-i,v)
print('4',best)
# check claims 41 (6) and 953 (21)
# 6
print('6',1+sum(4*n*n-6*(n-1) for n in range(3,1002,2)))
print('9',sum(range(11))**2-sum(i*i for i in range(11)))
print('19',[n*9*12345679 for n in (1,5,9)])
print('14',[(ord(a)-64)*(ord(b)-64) for a,b in ('NR','TY','YP','KL')], 182/(ord('G')-64), chr(64+26))
