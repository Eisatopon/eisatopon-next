import itertools, math
from fractions import Fraction as F
# 0 mirror clock: times in minutes mod 720
print('#0',[(t//60,t%60,(720-t)%720) for t in range(720) if ((720-t)-t)%720==60])
# 1
seq=[]
for i in range(49): seq+= [49-i,98-i]
print('#1',len(seq),sorted(seq)==list(range(1,99)),min(abs(a-b) for a,b in zip(seq,seq[1:])))
# 2
N=['C','H','G','Z']
for p in itertools.permutations(range(4)):  # height rank 0 shortest..3 tallest
    h=dict(zip(N,p))
    st=[h['C'] not in (0,3), h['H']!=0, h['G']==3, h['Z']==0]
    if sum(st)==3: print('#2 tallest',[k for k in N if h[k]==3],'liar',N[st.index(False)])
# 4
print('#4',[(a,b) for a in range(1,30) for b in range(1,a) if 3*a+3*b==30 and 3*a**3+3*b**3==840])
# 5
print('#5',36*math.sqrt(3)+30*math.pi)
# 6
ds=lambda n:sum(map(int,str(n)))
r=[ds(n)%3 for n in range(1,301)]
from collections import Counter
c=Counter(r); tot=0
for a,b,cc in itertools.combinations_with_replacement(range(3),3):
    if (a+b+cc)%3: continue
    if a==b==cc: tot+=math.comb(c[a],3)
    else: tot+=c[a]*c[b]*c[cc]
print('#6',tot)
# 7
print('#7',2*math.pi*(124/math.pi))
# 8
print('#8',sum(1 for n in range(100,1000) if str(n)[0]>str(n)[1]>str(n)[2]))
print('#9',1-0.99**50)
print('#11',[(n,n*23//165,n*35//143,n-n*23//165-n*35//143) for n in range(10000,11001) if n%165==0 and n%143==0])
print('#12',sum(i*j for i in range(1,10) for j in range(1,10)))
print('#13',len({sum(3**k for k in s) for r_ in range(1,9) for s in itertools.combinations(range(8),r_) if sum(3**k for k in s)<2020}))
print('#14',20/(2-0.5/4-6/12))
# 15 regions circle n points general position
print('#15',[1+math.comb(n,2)+math.comb(n,4) for n in range(1,7)])
print('#16',len(set(itertools.permutations('YYYYBBBRR'))) and len([p for p in set(itertools.permutations('YYYYBBBRR')) if sum(1 for i in range(8) if p[i]!=p[i+1])==2]))
print('#17',[(k,k*k,(k+9)**2) for k in range(32,91) if (k+9)**2<10000 and (k+9)**2-k*k==909 and k*k%100>=10 and k*k//100>=10])
print('#18',sum(1 for m in itertools.product('08',repeat=6) if int('8'+''.join(m)+'0')%15==0))
for n in range(6,200):
    for mu in range(1,100):
        if F(n*mu-45,n-5)==mu+1 and F(n*mu+85,n+5)==mu+1: print('#19',n,mu)
