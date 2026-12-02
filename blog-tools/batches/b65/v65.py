import itertools,random,math
from fractions import Fraction as F
# 0
def run0(xor):
  sols=[]
  for p in itertools.permutations(range(10)):
    A,B,C,D,E,Fv,G,H,I,J=p
    if A==0: continue
    def ok(a,b): return (a!=b) if xor else (a or b)
    c=[ok(3*A==B,A==G+3),ok(B==I-4,B==E+4),ok(C==J+2,C==3*Fv),ok(D==4*G,3*D==E),ok(E==J-1,4*E==D),ok(Fv==2*B,Fv==A-4),ok(G==Fv+1,G==I-3),ok(2*H==A,H==3*C),ok(I==H+3,2*I==D),ok(J==H-2,J==2*C)]
    if all(c): sols.append(''.join(map(str,p)))
  return sols
print('0 xor',run0(True),'or',run0(False))
# 1
for a,b in [(9,6),(9,7)]:
  g=math.gcd(a,b);print('1',a,b,'meetings before start',(a+b)//g-1)
# 2
L='TENFORYSIX'
sols=[]
for p in itertools.permutations(range(10)):
  m=dict(zip(L,p))
  if m['T']==0 or m['F']==0 or m['S']==0: continue
  v=lambda w:int(''.join(str(m[c]) for c in w))
  if 2*v('TEN')+v('FORTY')==v('SIXTY'): sols.append((v('TEN'),v('FORTY'),v('SIXTY')))
print('2',sols)
# 3
P=F(0)
# exact: A picks uniformly from others; B redraws until not self from remaining; C gets last
names='ABC'
tot=F(0)
for a in 'BC':
  rem=[x for x in names if x!=a]
  opts=[x for x in rem if x!='B']
  for b in opts:
    last=[x for x in rem if x!=b][0]
    if last=='C': tot+=F(1,2)*F(1,len(opts))
print('3',tot)
# 5
s=(2**30-1)*0.02;print('5',s)
# 7
print('7',sum(str(i).count('1') for i in range(1,1001)))
# 8
print('8',sum(1 for a in range(1,21) for b in range(a,21) for c in range(b,21) if a+b+c==20 and a+b>c))
# 12
w=0
for p in itertools.permutations([1,2,3]):  # 3 best
  pick=p[2]
  for x in p[1:]:
    if x>p[0]: pick=x;break
  w+= pick==3
print('12',w,'/6')
# 15
co=[1,5,10,10,5,1]
vals={sum(c*x for c,x in zip(co,p)) for p in itertools.permutations(range(1,7))}
print('15',max(vals),len(vals),min(vals))
# 16
print('16',777%9)
# 18
n=2**64-1;print('18',n,n/15000*4,n/15000*4/(8e9*3)/365)
