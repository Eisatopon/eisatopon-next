import itertools,math
from fractions import Fraction as F
print('1',[n for n in range(10,100) if len(set(str(n)))==2 and len(str(n**3))==5 and len(set(str(n**3)))==5 and not set(str(n))&set(str(n**3))])
# 2: integer triangles inradius 20: E/P=r/2=10
res=[]
for a in range(1,3000):
    for b in range(a,3000):
        # r=20 => area = 20*s ; Heron: s(s-a)(s-b)(s-c)=400 s^2 -> (s-a)(s-b)(s-c)=400 s
        # use x=s-a etc: xyz=400(x+y+z) with x,y,z half-integers -> standard: let X=2x...
        break
    break
sols=set()
# X=2x,Y=2y,Z=2z positive integers same parity: XYZ = 400*4*(X+Y+Z)/... derive: xyz=400(x+y+z) -> XYZ/8=400(X+Y+Z)/2 -> XYZ=1600(X+Y+Z)
for X in range(1,200):
    for Y in range(X,100000):
        den=X*Y-1600
        if den<=0: continue
        num=1600*(X+Y)
        if num%den==0:
            Z=num//den
            if Z<Y: break
            if (X+Y)%2==0 and (Y+Z)%2==0:
                x,y,z=X//2 if X%2==0 else None,0,0
                a=(Y+Z)//2;b=(X+Z)//2;c=(X+Y)//2
                sols.add(tuple(sorted((a,b,c))))
L=sorted(sols,key=lambda t:sum(t));print('2',len(L),L[0],sum(L[0]),L[-1],sum(L[-1]))
def area(t):
    a,b,c=t;s=F(a+b+c,2);return math.sqrt(s*(s-a)*(s-b)*(s-c))
print('2chk',area(L[0])/sum(L[0]),area(L[-1])/sum(L[-1]))
# 6
Ls='ABCDEFGHI';S=[]
v=lambda w,m:int(''.join(str(m[c]) for c in w))
for p in itertools.permutations(range(10),9):
    m=dict(zip(Ls,p))
    if 0 in (m['I'],m['E'],m['C'],m['G'],m['F']): continue
    if v('IFIB',m)-v('EBG',m)!=v('CEH',m):continue
    if v('CCE',m)!=v('GD',m)*v('FE',m):continue
    if v('EFF',m)+v('EED',m)!=v('CBA',m):continue
    if v('IFIB',m)-v('CCE',m)!=v('EFF',m):continue
    if v('EBG',m)-v('GD',m)!=v('EED',m):continue
    if v('CEH',m)+v('FE',m)!=v('CBA',m):continue
    S.append({k:m[k] for k in Ls})
print('6',S)
print('7',190+884-math.gcd(190,884))
# 9
a=[1999,1234];
while len(a)<7: a.append(a[-2]-a[-1])
print('9A',a)
b=[1999]
for _ in range(7): b.append(b[-1]+int(str(b[-1])[::-1]))
print('9B',b)
def spf(n): return next(p for p in range(2,n+1) if n%p==0)
print('9C',[spf(n) for n in range(1999,2010)])
print('12','lose 1 min/day: right every',12*60,'days')
print('15',F(12,11),float(F(12,11)%1*60))
holes={'0':1,'6':1,'9':1,'8':2}
data="8809=6 7111=0 2172=0 6666=4 1111=0 3213=0 7662=2 9313=1 0000=4 2222=0 3333=0 5555=0 8193=3 8096=5 1012=1 7777=0 9999=4 7756=1 6855=3 9881=5 5531=0"
print('18',all(sum(holes.get(c,0) for c in k)==int(vv) for k,vv in (x.split('=') for x in data.split())), sum(holes.get(c,0) for c in '2581'))
# 19
nums=[777,888,999];found=set()
ops=['+','-','*','/']
for p in itertools.permutations(nums):
  for o1 in ops:
    for o2 in ops:
      for e in [f'(({p[0]}{o1}{p[1]}){o2}{p[2]})',f'({p[0]}{o1}({p[1]}{o2}{p[2]}))']:
        try:
          if F(eval(e.replace('/','/F(1)*1/').replace('*1/','/'))) ==999: found.add(e)
        except Exception: pass
print('19',found)
