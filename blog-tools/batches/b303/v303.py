from itertools import permutations,combinations,product
from fractions import Fraction as F
print(0,8,10,30-10-8)
# 5 πλακίδια
for o in permutations([1,2,3,4]):
    s=o[0]; tiles=1; okk=True
    for t in o[1:]:
        if s%t: okk=False;break
        tiles+=2*(s//t)+1; s+=t
    if okk: print(5,o,'πλευρά',s,'πλακίδια',tiles)
# 6 687
nums=[7,6,6,8,19,125]
def exprs(ns):
    if len(ns)==1: yield ns[0],str(ns[0]); return
    for i in range(1,len(ns)):
        for L in set(combinations(range(len(ns)),i)):
            a=[ns[j] for j in L]; b=[ns[j] for j in range(len(ns)) if j not in L]
            for va,ea in exprs(a):
                for vb,eb in exprs(b):
                    yield va+vb,f'({ea}+{eb})'; yield va-vb,f'({ea}-{eb})'; yield va*vb,f'({ea}*{eb})'
                    if vb: yield F(va)/vb,f'({ea}/{eb})'
found=None
for va,e in exprs(nums):
    if va==687: found=e;break
print(6,found)
for a,b,c in product(range(10),repeat=3):
    if int(f'4{a}18{c}')-int(f'1{a}3{b}3')==int(f'{c}98{a}9'): print(10,a,b,c)
print(11,'E=9')
print(12,[n for n in range(101,1000,2) if len(s:=str(n))==3 and s[0]<s[1]<s[2] and n%9==0 and '6' in s and all(int(s[:i]+s[i+1:])%9 for i in range(3))])
print(13,2+2*5*3*2*4)
C=790
for D in range(791,800):
    if (1236-D)%7==0: a=(1236-D)//7; print(17,D,a,6*a)
