import itertools
from fractions import Fraction as F
from collections import Counter
print('0',1-0.975**18)
print('5',F(9,10)*F(1,4))
grid='''37 48 59 70 H 2 13 24 35
36 38 49 60 71 73 3 14 25
26 28 D 50 61 72 C 4 15
16 27 29 40 51 62 64 75 5
I 17 19 30 E 52 63 65 G
77 7 18 20 31 42 53 55 66
67 78 A 10 21 32 B 54 56
57 68 79 9 11 22 33 44 46
47 58 69 80 F 12 23 34 45'''.split()
nums=[int(x) for x in grid if x.isdigit()]
print('3 shown',len(nums),len(set(nums)),min(nums),max(nums), sorted(set(range(1,82))-set(nums)), sum(range(1,82))-sum(nums))
# 9 cards: half-integers from 0 to 6.5
dice=Counter(a+b for a in range(1,7) for b in range(1,7))
vals=[x/2 for x in range(0,15)]
sols=[]
for ms in itertools.combinations_with_replacement(vals,9):
    if ms[0]+ms[1]!=2 or ms[-1]+ms[-2]!=12: continue
    c=Counter(ms[i]+ms[j] for i in range(9) for j in range(i+1,9))
    if c==dice: sols.append(ms)
print('9',sols)
s=[(a,b,588-a-b) for a in range(1,589) for b in range(a,589) if 588-a-b>=b and a*b*(588-a-b)==5880000]
print('12',s)
print('14',(230-200)/2)
print('15',sum(range(1,2000,2)))
x=y=0;dx=dy=1;W,H=209,161;b=0
while True:
    x+=dx;y+=dy
    if (x in (0,W)) and (y in (0,H)): break
    if x in (0,W): dx=-dx;b+=1
    if y in (0,H): dy=-dy;b+=1
print('18',b)
print('19',5*0.8**4*0.2)
vals=[x/2 for x in range(-8,21)]
sols=[]
def dfs(cur,start,cnt):
    if len(cur)==9:
        if cnt==dice: sols.append(tuple(cur))
        return
    for i in range(start,len(vals)):
        v=vals[i]; nc=cnt.copy(); ok=True
        for u in cur:
            s=u+v; nc[s]+=1
            if nc[s]>dice.get(s,0): ok=False;break
        if ok: dfs(cur+[v],i,nc)
dfs([],0,Counter())
print('9 wide search',sols)
