from fractions import Fraction as F
import sympy
a=[1];[a.append(a[-1]*2+i) for i in range(1,7)];print('1',a)
s=[1,3,5]
while len(s)<10: s.append(s[-3]+s[-2])
print('2',s)
x=[6];ops=[lambda v:v*2,lambda v:v-2,lambda v:v//2,lambda v:v+2]
v=6
seq=[6]
for i in range(11): v=ops[i%4](v);seq.append(v)
print('3',seq)
print('5',[1,-4,2,-1,3,4,4,11,5,20])
c=[n for n in range(28,45) if not sympy.isprime(n)];print('6',c)
# 8: times where angle == h*m (h in 1..12 or 0..23?)
res=[]
for h in range(24):
    for m in range(60):
        ang=abs(F(30*(h%12))+F(m,2)-6*m)
        ang=min(ang,360-ang)
        if ang==h*m: res.append((h,m,ang))
print('8',res)
def nxt(s):
    order=[];
    for ch in s:
        if ch not in order: order.append(ch)
    return ''.join(str(s.count(ch))+ch for ch in order)
t='4';L=[t]
for _ in range(5): t=nxt(t);L.append(t)
print('9',L)
best=[p for p in range(1000,10000) if all(sympy.isprime(int(str(p)[i:j])) for i in range(4) for j in range(i+2,5))]
print('10',best)
print('11',[2,3,4,9,16,81,256,6561])
# 12 meetings between 1:00 and 2:00 exclusive (t in hours from 12:00)
hm=[F(12*k,11) for k in range(0,12)]; ms=[F(k,59) for k in range(0,59*12)]; hs=[F(12*k,719) for k in range(0,719)]
cnt=lambda L:sum(1 for t in L if 1<t<2)
print('12',cnt(hm),cnt(ms),cnt(hs),cnt(hm)+cnt(ms)+cnt(hs))
s=[2,4,3]
while len(s)<10: s.append(s[-3]+s[-2])
print('13',s)
import numpy as np
print('15',np.base_repr(10,3))
v=451;seq=[v];k=1
for i in range(8):
    v = v-k if i%2==0 else v//2
    if i%2==0: k+=2
    seq.append(v)
print('16',seq)
f=[4,4]
while len(f)<11: f.append(f[-1]+f[-2])
print('18',f)
