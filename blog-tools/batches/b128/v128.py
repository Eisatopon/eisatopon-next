import sys
exec(open('v127.py').read().split("P={")[0])
G={'0':[(['DISSENSION','STEWARDESS'],'INORDINATE'),(['ELECTORATE','WATERCOLOR'],'RECOILLESS')],
'6':[(['ELECTRONIC','IRRELEVANT'],'CONTENTION'),(['EPINEPHRIN','INVETERATE'],'PENTAMETER')],
'7':[(['EPINEPHRIN','PROTRACTOR'],'ANTICIPATE'),(['ESCUTCHEON','TOUCHSTONE'],'CROSSREFER')],
'9':[(['FIFTYFIFTY','URINALYSIS'],'NATURALIST'),(['FLASHLIGHT','LITHUANIAN'],'UNFAITHFUL')],
'13':[(['HANDMEDOWN','OPENHANDED'],'DEPENDENCE'),(['HERMETICAL','MILLIMETER'],'ATTRACTANT')],
'14':[(['INSENTIENT','ROTISSERIE'],'PLANTATION'),(['INSENTIENT','TATTERSALL'],'MILITARISM')]}
for k,v in G.items():
    for e in v:
        S=solve([e]);print(k,e[1],len(S),len(set(''.join(e[0])+e[1])),[[val(w,s) for w in e[0]+[e[1]]] for s in S][:2])
from scipy.optimize import brentq
import math
f=lambda w:1/math.sqrt(625-w*w)+1/math.sqrt(400-w*w)-0.1
print('1',brentq(f,1,19.99))
from itertools import permutations
for n in range(10,100):
    a,b=str(n*n),str(n**3)
    if len(a)==4 and len(b)==6:
        L=str(n)+a+b; m={}
        # pattern AB CDAE FGHIJB
        pat='AB'+'CDAE'+'FGHIJB'
        ok=True
        for ch,d in zip(pat,L):
            if ch in m and m[ch]!=d: ok=False
            m[ch]=d
        if ok and len(set(m.values()))==10: print('2',n,a,b)
print('4',sum(21-L for L in range(1,21,2))*sum(11-L for L in range(1,11,2)))
print('16',[(p,q) for n in range(1,40) for p in permutations((n-1,n,n+1)) if 10*p[0]+20*p[1]+50*p[2]==830 for q in [p[2]]])
for d in range(2,25):
    for a in range(1,10):
        for rest in []: pass
# 17: brute via formula: A=a*10^k+r, B=10r+a=1.5A
best=None
for k in range(1,30):
    for a in range(1,10):
        # 10r+a = 1.5(a*10^k + r) -> 8.5 r = 1.5a*10^k - a -> 17 r = 3a*10^k - 2a
        num=3*a*10**k-2*a
        if num%17==0:
            r=num//17
            if r<10**k: 
                A=a*10**k+r
                if best is None or A<best: best=A
    if best: break
print('17',best, best*3//2, int(str(best)[1:]+str(best)[0]))
