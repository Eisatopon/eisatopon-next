import sys; sys.set_int_max_str_digits(100000)
import sys,itertools
sys.path.insert(0,'/tmp/claude-0'); from v127 import solve
def show(eqs,lim=10):
    s=solve(eqs,lim); print(eqs,len(s)); 
    for m in s[:3]: print('  ',{k:m[k] for k in sorted(m)})
show([(['SEND','MORE'],'MONEY')])
show([(['NEVER','LEAVE','ME'],'ALONE')])
show([(['NOON','SOON','MOON'],'JUNE')])
show([(['ONE']*4,'TEN')])
show([(['RE','MI'],'FA'),(['DO','SI'],'MI'),(['LA','SI'],'SOL')])
show([(['ALFA','BETA','GAMA'],'DELTA')])
show([(['SEVEN','SEVEN','SIX'],'TWENTY')])
# 0
print('digitsum',sum(sum(map(int,str(n))) for n in range(1,10**6+1)))
# 8
A=1999**1999; ds=lambda n:sum(map(int,str(n))); B=ds(A);G=ds(B);D=ds(G); print('A',B,G,D,ds(D))
# 11 look and say
s='1'; L=[]
for _ in range(11): L.append(s); s=''.join(str(len(list(g)))+k for k,g in itertools.groupby(s))
print(L[-2:])
# 12
for a,b in [(6,4),(8,6),(11,8),(10,10)]: print(a*(b-2),end=' ')
print()
# 13 remove digits
def rem(s): return {s[:i]+s[i+1:] for i in range(len(s))}
sols=[]
for a3 in rem('3826'):
  for b3 in rem('2768'):
    for c3 in rem('6594'):
      if int(a3)+int(b3)!=int(c3): continue
      for a2 in rem(a3):
        for b2 in rem(b3):
          for c2 in rem(c3):
            if int(a2)+int(b2)!=int(c2): continue
            for a1 in rem(a2):
              for b1 in rem(b2):
                for c1 in rem(c2):
                  if int(a1)+int(b1)==int(c1): sols.append((a3,b3,c3,a2,b2,c2,a1,b1,c1))
print('rm',len(sols),sorted(set(sols))[:10])
# 18
print('logic',[n for n in range(10000,100000) if len(set(str(n)))==5 and ds(n)**3==n])
# 19
for n in range(1,8):
  lo=(n-1)**2+1; hi=n*n; assert sum(range(lo,hi+1))==(n-1)**3+n**3
print('nico ok', list(range(17,26)), sum(range(17,26)), 64+125)
# 5 trick check exhaustive
import random
ok=all((a+b+c+(999-a)+(999-b)+(999-c))==2997 for a in range(111,1000) for b in (111,) for c in (111,))
print('trick',ok)
