from fractions import Fraction as F
from itertools import permutations
import math
# 0 βασιλιάς: N^3-N διαιρείται με 6
assert all((N**3-N)%6==0 for N in range(1,10000)); print('0 ok')
# 2 Σελήνη: 2π(R-h)=2πR-1
print('2 βάθος',1/(2*math.pi))
# 3
for k in range(1,30):
    if (4*10**k-16)%39==0:
        n=(4*10**k-16)//39
        if len(str(n))==k: print('3 n=',n,4*int(str(n)+'4'),int('4'+str(n))); break
# 4 τέσσερα 1 χωρίς σύμβολα
c={'1111':1111,'111^1':111,'11^11':11**11,'1^111':1,'(11)^(1^1)':11}
print('4',max(c,key=c.get),max(c.values()))
# 5
print('5',[(a,m) for a in range(1,50) for m in range(1,50) if m+1==2*(a-1) and m-1==a+1])
# 6
print('6',sorted({9*abs(a-b) for a in range(1,10) for b in range(10)}))
# 7
print('7',[F(x) for x in range(0,51) if 900+x*x==400+(50-x)**2])
# 8 Αρχιμήδης
D=[('Ιουν',4),('Ιουν',5),('Ιουν',8),('Σεπ',4),('Σεπ',7),('Δεκ',1),('Δεκ',5),('Ιαν',1),('Ιαν',2),('Ιαν',8)]
uniqd=lambda S,d:sum(1 for x in S if x[1]==d)==1
S1=[x for x in D if not any(uniqd(D,y[1]) for y in D if y[0]==x[0]) and sum(1 for y in D if y[0]==x[0])>1]
S2=[x for x in S1 if not uniqd(D,x[1]) and uniqd(S1,x[1])]
S3=[x for x in S2 if sum(1 for y in S2 if y[0]==x[0])==1]
print('8',S1,S2,S3)
# 9
x=F(45)/F(9,2); print('9',x-2,x+2,x/2,2*x)
# 10 γιατρός: νεαρός ξεκινά 1/4 h νωρίτερα, συνάντηση t μετά τις 3, μαζί πίσω στο σπίτι του γιατρού, μετά ο νεαρός γυρίζει σπίτι
for t in [F(i,1000) for i in range(1,5000)]:
    D_=4*(t+F(1,4))+3*t
    if 4*(t+F(1,4))+3*t+D_==4*(6*t): print('10 D=',D_,'t=',t)
# 12 ρολόι
real=F(480)*69/F(720,11); print('12 πραγματικά λεπτά',real,'υπερωρία $',(real-480)/60*F(6))
# 13 τετραγωνική ρίζα μετάθεσης
L='ABCDEFG'; tgt=dict(zip(L,'ECBFAGD'))
sol=[]
for p in permutations(L):
    s=dict(zip(L,p))
    if all(s[s[a]]==tgt[a] for a in L): sol.append(''.join(p))
print('13',sol)
# 14
print('14',math.factorial(4)*4-4/4)
# 15
print('15',[w for w in range(20,30) if 100+16*w>=500][0])
# 16 Perelman: -log2(log2(√…√2)) με n ρίζες = n (ακριβώς: √…√2 = 2^(2^-n))
for n in range(1,12):
    e=F(1,2**n)  # log2 της ρίζας
    assert -math.log2(e)==n
    assert abs(-math.log2(math.log2(2**(2.0**-n)))-n)<1e-9 if n<40 else True
print('16 ok')
# 17
dv=lambda n:sum(1 for d in range(1,n+1) if n%d==0)
print('17',[n for n in (21,30,60,90,1080) if dv(n)==12 and n%15==0 and n%6==0],min(n for n in range(1,2000) if dv(n)==12 and n%30==0))
# 18 φρούτα: BFS
from collections import deque
st=(13,15,17); seen={st}; q=deque([st]); ok=False
while q:
    a,b,c=q.popleft()
    if sorted((a,b,c))[:2]==[0,0]: ok=True
    for n in [(a-1,b-1,c+2),(a+2,b-1,c-1),(a-1,b+2,c-1)]:
        if min(n)>=0 and n not in seen: seen.add(n); q.append(n)
print('18 μονόχρωμο;',ok,len(seen))
# 19
print('19',[(a,b,c) for a in range(1,13) for b in range(1,13) for c in range(1,13) if a+b+c==12 and a+3*b+4*c==24])
