import itertools
# 8
c=[]
for h in range(24):
    for m in range(60):
        s=f'{h}{m:02d}'
        if all(int(s[i+1])-int(s[i])==1 for i in range(len(s)-1)): c.append(f'{h}:{m:02d}')
print(8,len(c),c)
# 10
s=''.join(map(str,range(1,601))); print(10,s[1499])
# 12 misere tictactoe: board idx 0..8 ; a=0,O=1,d=2,b=3,X=4,e=5,c=6,X=7,O=8
B=['','O','','','X','','','X','O']
names={0:'a',2:'d',3:'b',5:'e',6:'c'}
L=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
from functools import lru_cache
def line(b,p): return any(all(b[i]==p for i in l) for l in L)
@lru_cache(None)
def val(b,p):  # +1 p wins (other completes line) ,0 draw,-1 p loses
    b=list(b); empt=[i for i in range(9) if b[i]=='']
    if not empt: return 0
    best=-2
    for i in empt:
        b[i]=p
        if line(b,p): v=-1
        else: v=-val(tuple(b),'O' if p=='X' else 'X')
        b[i]=''
        best=max(best,v)
    return best
for i in names:
    b=B[:]; b[i]='X'
    v=-1 if line(b,'X') else -val(tuple(b),'O')
    print(12,names[i],v)
# 18 search expressions value 1500 with digits in order, ops + - * / and parens (via all binary trees)
from fractions import Fraction as F
@lru_cache(None)
def ex(i,j):
    if j-i==1: return {F(i+1):str(i+1)}
    out={}
    for k in range(i+1,j):
        A=ex(i,k);Bb=ex(k,j)
        for a,sa in A.items():
            for b,sb in Bb.items():
                for v,op in ((a+b,'+'),(a-b,'−'),(a*b,'×'),(a/b if b else None,'÷')):
                    if v is not None and v not in out and abs(v)<10**7: out[v]=f'({sa}{op}{sb})'
    return out
# too big; restrict: just print the one found for 1500
r=ex(0,9); print(18,r.get(F(1500)))
