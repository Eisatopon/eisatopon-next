import sys,itertools
sys.path.insert(0,'/tmp/claude-0')
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from v127 import solve
def show(eqs,lim=20):
    s=solve(eqs,lim); print(eqs,len(s))
    for m in s[:3]: print('  ',{k:m[k] for k in sorted(m)})
# 0
s=''.join(map(str,range(1,2000))); print('2011th',s[2010])
# 1
from fractions import Fraction
def period(n,d):
    r=n%d;seen={};i=0
    while r and r not in seen: seen[r]=i;r=r*10%d;i+=1
    return 0 if not r else i-seen[r]
print('periods',[(k*11,period(100,k*11)) for k in range(1,10)])
# 2
print('sys',[(a,b,a+b,2*a+b,3*a+2*b) for a in range(1,7) for b in range(1,7) if b+2*a+b==6])
# 3 pandigital squares
sq=[n*n for n in range(10000,31700) if sorted(str(n*n))==list('123456789')]; print('pand',len(sq))
# 4 SANTA-CLAUS=XMAS  -> XMAS+CLAUS=SANTA
show([(['XMAS','CLAUS'],'SANTA')])
show([(['THREE','NINE','TEN','FOURTEEN','FIFTEEN'],'FIFTYONE')])
show([(['ALPHABET','LETTERS'],'SCRABBLE')])
show([(['ELVIS','PRESLEY'],'POSTERS')])
show([(['HIGHER','LEVEL'],'PEOPLE')])
show([(['ONE','NINE','TWENTY','FIFTY'],'EIGHTY')])
show([(['USA','USSR'],'PEACE')])
# generic brute for multiplicative
def brute(letters,cond,lead):
    out=[]
    for P in itertools.permutations(range(10),len(letters)):
        m=dict(zip(letters,P))
        if any(m[l]==0 for l in lead): continue
        if cond(lambda w:int(''.join(str(m[c]) for c in w)),m): out.append(m)
    return out
r=brute('TWOHRE',lambda v,m:v('TWO')**2==v('THREE'),'T'); print('TWO',len(r),r[:2])
r=brute('NOWERV',lambda v,m:v('NOW')*v('OR')==v('NEVER'),'NO'); print('NOW',len(r),r[:2])
r=brute('BOMEYILAR',lambda v,m:v('BOB')**2==v('MARLEY') and v('BOB')*m['B']==v('MEOY') and v('BOB')*m['O']==v('MILO'),'BM'); print('BOB',len(r),r[:2])
r=brute('ALEBK',lambda v,m:m['A']**m['L']==v('LEBKA'),'AL'); print('AL',len(r),r[:2])
r=brute('KOVDE',lambda v,m:v('KOV')**2==v('DEDKOV'),'KD'); print('KOV',len(r),r[:2])
r=brute('THC',lambda v,m:v('THC')==(m['T']+m['H']+m['C'])*m['T']*m['H']*m['C'],'T'); print('THC',len(r),r[:3])
# non-distinct versions for 17-19
def nd(letters,cond):
    out=[]
    for P in itertools.product(range(10),repeat=len(letters)):
        m=dict(zip(letters,P))
        v=lambda w:int(''.join(str(m[c]) for c in w))
        if m[letters[0]]==0: continue
        try:
          if cond(v,m): out.append(m)
        except: pass
    return out
print('THC nd',[tuple(m.values()) for m in nd('THC',lambda v,m:v('THC')==(m['T']+m['H']+m['C'])*m['T']*m['H']*m['C'])])
print('KOV nd',[tuple(m.values()) for m in nd('KOVDE',lambda v,m:m['D']>0 and v('KOV')**2==v('DEDKOV'))])
print('AL nd',[tuple(m.values()) for m in nd('ALEBK',lambda v,m:m['L']>0 and m['A']**m['L']==v('LEBKA'))])
# 16 grid (Greek letters as a,b,g,d,e,z,h,th,i)
L='abgdezhqi'; sols=[]
for P in itertools.permutations(range(10),9):
    m=dict(zip(L,P))
    if 0 in (m['a'],m['g'],m['d'],m['i'],m['q']): continue
    v=lambda w:int(''.join(str(m[c]) for c in w))
    if v('abgb')-v('dezg')!=v('gazb'): continue
    if v('dh')*v('ab')!=v('iei'): continue
    if v('qqe')+v('debb')!=v('dhdq'): continue
    if v('abgb')!=v('dh')*v('qqe'): continue
    if v('dezg')+v('ab')!=v('debb'): continue
    if v('gazb')-v('iei')!=v('dhdq'): continue
    sols.append(m)
print('grid',sols)
