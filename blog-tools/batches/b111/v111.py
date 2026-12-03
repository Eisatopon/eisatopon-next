import itertools, sympy as sp
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
# pyramids: rows top->bottom sizes 1..5; cell(r,i)=cell(r+1,i)+cell(r+1,i+1)
def pyr(given,ask):
    b=sp.symbols('b0:5')
    rows=[list(b)]
    while len(rows[-1])>1: r=rows[-1]; rows.append([r[i]+r[i+1] for i in range(len(r)-1)])
    rows=rows[::-1]  # top first
    eqs=[rows[r][i]-v for (r,i),v in given.items()]
    s=sp.solve(eqs,b,dict=True)
    return s,[sp.simplify(rows[ask[0]][ask[1]].subs(s[0]))] if s else None, [[sp.simplify(x.subs(s[0])) for x in row] for row in rows]
print('P0',pyr({(0,0):390,(2,1):102,(3,0):59,(3,3):25,(4,1):48,(4,4):5},(1,0)))
print('P1',pyr({(0,0):150,(2,1):33,(3,0):22,(3,3):29,(4,0):20,(4,3):15},(1,1)))
# farm
pr=[p for p in range(2,200) if sp.isprime(p)]
print('6',[(h,s,c) for h in pr for s in pr for c in pr if len({h,s,c})==3 and s*(s+h)==c+120])
# parentheses: 2:9-10:3-4:7-8:10
nums=[2,9,10,3,4,7,8,10];ops=[':','-',':','-',':','-',':']
@lru_cache(None)
def ev(i,j):
    if i==j: return {F(nums[i]):str(nums[i])}
    out={}
    for k in range(i,j):
        L=ev(i,k);R=ev(k+1,j);o=ops[k]
        for a,ea in L.items():
            for b,eb in R.items():
                if o==':':
                    if b==0: continue
                    v=a/b
                else: v=a-b
                out.setdefault(v,f'({ea}{o}{eb})')
    return out
print('7',ev(0,7).get(F(100)))
# 15 multiplication ABC x DEF, partials 3 digits each, result 5 digits, digits twice each
sols=[]
for x in range(100,1000):
    for y in range(100,1000):
        p=[x*int(d) for d in str(y)[::-1]]
        if any(not 100<=q<=999 for q in p): continue
        t=x*y
        if not 10000<=t<=99999: continue
        s=str(x)+str(y)+''.join(map(str,p))+str(t)
        if all(s.count(d)==2 for d in '0123456789'): sols.append((x,y,p,t))
print('15',len(sols),sols[:5])
# 16 Frobenius
print('16',max(n for n in range(1,100) if not any(5*a+7*b==n for a in range(30) for b in range(30))))
# 12
print('12',F(140,45)-F(140,55),(F(140,45)-F(140,55))*60,float((F(140,45)-F(140,55))*60))
# 14
d=[31,28,31,30,31,30,31,31,30,31,30,31];print('14',sum(d[0::2])-sum(d[1::2]))
# 9 clock
print('9 clock',abs((7*30+38*F(1,2))-38*6))
# 17,19
print('17',11**4,'19 fib')
# 4.3 game 15
@lru_cache(None)
def win(a,b,turn):
    # a,b frozensets; returns +1 if first player wins with best play
    def has(s): return any(sum(c)==15 for c in itertools.combinations(s,3))
    if has(a): return 1
    if has(b): return -1
    free=[n for n in range(1,10) if n not in a and n not in b]
    if not free: return 0
    if turn==0: return max(win(a|{n},b,1) for n in free)
    return min(win(a,b|{n},0) for n in free)
print('4.3',win(frozenset(),frozenset(),0))
