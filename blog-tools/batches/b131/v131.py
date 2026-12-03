exec(open('v129b.py').read().split("for k in G:")[0])
_=None
for g in [([[3,_,_,2],[9,_,6,_],[_,_,0,5],[2,_,3,_]],[18,30,22,16],[22,26,18,20],19,13),([[_,5,1,_],[_,_,8,_],[_,6,_,7],[5,_,0,2]],[13,21,18,14],[9,26,14,17],23,18)]:
    S=smart(*g);print('5',len(S),S[:1])
exec(open('v127.py').read().split("P={")[0])
for k,e in [('0',(['GRAY','ORANGE','YELLOW'],'MAROON')),('4',(['CYAN','GREEN','YELLOW'],'ORANGE')),('6',(['GREEN','MAROON','PINK'],'ORANGE')),('9',(['BROWN','MAROON','ORANGE'],'MAGENTA')),('12',(['BROWN','GRAY','MAROON'],'ORANGE')),('15',(['GREEN','MAROON','PURPLE'],'ORANGE')),('17',(['GOLD','ORANGE','RED'],'YELLOW')),('18',(['GREEN','IVORY','MAROON'],'ORANGE'))]:
    S=solve([e]);print(k,e[1],len(S),[[val(w,s) for w in e[0]+[e[1]]] for s in S][:3])
print('1',[(x,y,z) for x in range(1,21) for y in range(1,34) for z in range(1,100) if x+y+z==100 and 15*x+9*y+z==300])
from fractions import Fraction as F
import math
from itertools import combinations_with_replacement as C
print('11',[c for c in C(range(1,11),5) if sum(c)==math.prod(c)])
f={}
def E(a,b):
    if b==0: return a
    if a==0: return E(b,a)
    return E(a-1,b)+b+1
print('14',E(12,5),E(5,12))
from fractions import Fraction as F
T=F(3,179);found=[]
for a in range(61,181,2):
    r=T-F(1,a)
    if r<=0: continue
    for b in range(max(a+2,(int(1/r)+1)|1),int(2/r)+3,2):
        r2=r-F(1,b)
        if r2>0 and r2.numerator==1 and r2.denominator%2==1 and r2.denominator>b:
            found.append((a,b,r2.denominator))
    if len(found)>3: break
print('7',found[:4])
