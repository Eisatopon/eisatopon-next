import itertools, math
from fractions import Fraction as F
# #1 strategy check: roles T,L,R. Q1 to A: "If I asked you 'Is B the random one?', would you say yes?" ; T/L answer truthfully about B; R arbitrary.
# if answer yes -> pick C ; no -> pick B. chosen must be non-random.
ok=True
for roles in itertools.permutations('TLR'):
    A,B,C=roles
    for rand in (True,False):
        truth = (B=='R')
        if A=='T': ans=truth
        elif A=='L': ans=truth  # liar lies twice about embedded question -> truthful
        else: ans=rand
        pick = C if ans else B
        if pick=='R': ok=False
    # second question to non-random: embedded question about road -> truthful
print('#1 strategy ok',ok)
# #3 check cycle
cyc=[1,8,28,21,4,32,17,19,30,6,3,13,12,24,25,11,5,31,18,7,29,20,16,9,27,22,14,2,23,26,10,15]
sq=lambda n: int(math.isqrt(n))**2==n
print('#3',sorted(cyc)==list(range(1,33)), all(sq(cyc[i]+cyc[(i+1)%32]) for i in range(32)))
line=[8,1,15,10,6,3,13,12,4,5,11,14,2,7,9]; print('#3 line',all(sq(line[i]+line[i+1]) for i in range(14)))
# #4
names='ΒΕΙΚΜ'
res=[]
for p in itertools.permutations(range(1,6)):
    r=dict(zip(names,p))
    st=[(r['Κ']==2, r['Β']==3),(r['Ε']==1, r['Ι']==2),(r['Ι']==3, r['Ε']==5),(r['Κ']==2, r['Μ']==4),(r['Μ']==4, r['Β']==1)]
    if all(a!=b for a,b in st): res.append(r)
print('#4',res)
# #6
print('#6',[(550-sum(i*10 for i in range(1,11))+0)], [ (k, 550 - k) for k in range(1,11)][:2])
# #9
res=[]
for t in range(0,121,5):
    m=t//5
    for c in range(0,121,8):
        r=c//8
        if m+t+c+r==120 and m>=6 and t>=10 and F(r+6)==F(t-10,6): res.append((r,m,t,c))
print('#9 (ρεσεψιόν,μπαρ,τραπεζαρία,αίθουσα)',res)
# #10
print('#10',2*math.pi*6/6)
# #13
print('#13',9999**2,10000**2,[n for n in range(9990,10001) if 99990000<=n*n<=99999999])
# #14
s=[80,60]
for i in range(28): s.append(sum(s)/len(s))
print('#14',s[-1],len(s))
# #15 small check: product N with k numbers max sum
def best(N,k):
    b=0
    def rec(N,k,mn,acc):
        nonlocal b
        if k==1:
            if N>=mn: b=max(b,acc+N)
            return
        for d in range(mn,N+1):
            if N%d==0: rec(N//d,k-1,d,acc+d)
    rec(N,k,1,0); return b
print('#15',[(N,k,best(N,k),N+k-1) for N,k in [(12,4),(30,5),(64,6),(100,5)]])
# #17
print('#17',[(n,n-2) for n in range(3,20) if 3*(n-2)<=n])
# #19 multiple solutions?
print('#19',[(a,b) for a in range(0,30) for b in range(0,51) if a!=b and 3*a+b==50 and 3*max(a-10,0)+max(b-10,0)==10])
