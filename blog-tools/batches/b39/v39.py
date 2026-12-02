import itertools, math
from fractions import Fraction as F
from collections import Counter
print('floors off',[n for n in range(1,51) if (sum(1 for d in range(2,n+1) if n%d==0))%2==0])
print('sunrise t',math.sqrt(5*11.25))
print('maze',F(18,2))
# graceful
def graceful(V,E):
    m=len(E)
    for lab in itertools.permutations(range(m+1),V):
        if len({abs(lab[a]-lab[b]) for a,b in E})==m: return lab
W5=[(0,i) for i in range(1,6)]+[(i,i%5+1) for i in range(1,6)]   # 0 hub, 1..5 rim
print('W5',graceful(6,W5))
Q3=[(a,b) for a in range(8) for b in range(8) if a<b and bin(a^b).count('1')==1]
lab=graceful(8,Q3);print('Q3',lab)
# 6 squares
print('ops',sum(k*k for k in range(-6,7))//2)
# 9 ages
tr=[t for t in itertools.combinations_with_replacement(range(1,37),3) if t[0]*t[1]*t[2]==36]
c=Counter(sum(t) for t in tr);print('ages amb',[t for t in tr if c[sum(t)]>1])
# 10 socks exact
socks=[0,0,1,1,2,2,3,3,4,4]
num=den=0
for p in itertools.permutations(range(10),6):
    s=[socks[i] for i in p]
    if s[0]!=s[1] and s[2]!=s[3]:
        den+=1
        if s[4]!=s[5]: num+=1
print('socks',F(num,den))
# 12 platoon
lam=1+math.sqrt(2);print('platoon',50*lam, 1/(lam-1)+1/(lam+1))
print('harvest',85*300-15000-150,94*300-17000-450,99*300-18000-7*150)
# 14 strings
cnt=0
def rec(s,c):
    global cnt
    if len(s)==9: cnt+=1;return
    for ch in 'ABCD':
        if (not s or s[-1]!=ch) and c[ch]<4:
            c[ch]+=1;rec(s+ch,c);c[ch]-=1
rec('',Counter());print('strings',cnt)
print('eggs',[n for n in range(1,1000) if all(n%k==1 for k in range(2,7)) and n%7==0][0])
print('circum',18/math.sqrt(35))
