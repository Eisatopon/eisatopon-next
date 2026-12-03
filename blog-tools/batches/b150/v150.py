import sys,itertools,io,contextlib
sys.path.insert(0,'/tmp/claude-0')
with contextlib.redirect_stdout(io.StringIO()): from v127 import solve
def show(eqs,lim=20):
    s=solve(eqs,lim); print(eqs,len(s))
    for m in s[:3]: print('  ',{k:m[k] for k in sorted(m)})
show([(['KAJAK']*6,'VESLO')])
show([(['SINUS','SINUS','KOSINUS'],'TANGENS')])
show([(['FIVE']*5,'ISLE')])
show([(['XZY','XYZ'],'YZX')])
show([(['ABC','DEF'],'GHIJ')],5)
def V(w,m): return int(''.join(str(m[c]) for c in w))
# grid 2
L='IFBEGCHDA'; sols=[]
for P in itertools.permutations(range(10),9):
    m=dict(zip(L,P))
    if 0 in (m['I'],m['E'],m['C'],m['G']): continue
    v=lambda w:V(w,m)
    if v('IFIB')-v('EBG')!=v('CEH') or v('EFF')+v('EED')!=v('CBA'): continue
    if v('CCE')!=v('GD')*v('FE') or v('IFIB')-v('CCE')!=v('EFF'): continue
    if v('EBG')-v('GD')!=v('EED') or v('CEH')+v('FE')!=v('CBA'): continue
    if m['F']==0 or m['G']==0: continue
    sols.append(m)
print('grid',sols)
# 10 holes
H={'0':1,'6':1,'9':1,'8':2}
data="8809=6 7111=0 2172=0 6666=4 1111=0 3213=0 7662=2 9312=1 0000=4 2222=0 3333=0 5555=0 8193=3 8096=5 7777=0 9999=4 7756=1 6855=3 9881=5 5531=0"
print('holes',all(sum(H.get(c,0) for c in a)==int(b) for a,b in (x.split('=') for x in data.split())), sum(H.get(c,0) for c in '2581'))
# 13
r=[]
for A,B,G,D,E,Z in itertools.permutations(range(10),6):
    if G==0 or E==0: continue
    num=A**B+10*G+D; den=10*E+Z
    if num==2005*den: r.append((A,B,G,D,E,Z))
print('2005',r)
# 14 triangular
T=lambda n:n*(n+1)//2
r=[(a,b) for a in range(100,1000) for b in range(1000,10000) if T(a)+T(b)==a*10**4+b]; print('tri',r)
r2=[(a,b) for a in range(1,1000) for b in range(1,10000) if T(a)+T(b)==int(str(a)+str(b))]; print('tri any',r2)
# 15
r=[x for x in range(317,1000) if (s:=str(x*x))==s[::-1] and len(s)==6 and s[2]==s[3] and len({s[0],s[1],s[2]})==3]; print('pal',r,[x*x for x in r])
r=[x for x in range(317,1000) if (s:=str(x*x))==s[::-1]]; print('pal any',r)
# 19 grid positive integers
sol=[]
for a in range(1,200):
  for b in range(1,200):
    S=1+a+b; c=S-14; d=S-6
    if c>0 and d>0 and c*d==16*a==24*b: sol.append((a,b,c,d))
print('g19',sol)
# 18 check
print('g18',[(S,S-4,S-6,S-9) for S in range(10,500) if 4*(S-6)*(S-9)==(S-4)*54])
