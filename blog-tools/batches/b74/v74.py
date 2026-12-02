from math import comb
import re
D={80:'91-9-2',79:'91-2*F',78:'9*9-2-1',77:'(9+2)*(F+1)',76:'1+9**2-F',75:'R*(1-F)**2',74:'9*(9-1)+2',73:'91-2*9',72:'9*(9-2+1)',71:'9*(F+2)-1',
70:'(9-2)*(9+1)',69:'21*R+F',68:'1+R+2**F',67:'R+(1-9)**2',66:'(9+2)*F*1',65:'9*(1+F)+2',64:'(9-1)*(F+2)',63:'9*(9-2)*1',62:'F*(1+9)+2',61:'9*(1+F)-2'}
for t,e in D.items():
    assert eval(e.replace('F','6').replace('R','3'))==t,(t,e)
    ds=sorted(re.sub(r'\D','',e.replace('**','').replace('F','9').replace('R','9')))
    assert ds==sorted('1299'),(t,e,ds)
print('0/3 ok')
print('2 regions',1+9+7)
print('6',8/(3-8/3),'10',6/(1-3/4),'13',(10-3)*2+10)
import math;a=5/math.sqrt(2);m=a/2;print('7 plank2 needs',(5-m)*math.sqrt(2))
print('12',comb(9,5),sum(1 for n in range(10000,100000) if all(a<b for a,b in zip(str(n),str(n)[1:]))))
print('15',[(n,n-11) for n in range(30) if (n-9)+(n-12)==11])
print('16',100-100*0.8*0.8)
# 17 simulate
def sim(L,va=84,vb=None):
    vb=vb or (L-84)
    import numpy as np
    meets=[];dt=0.0005;xa,xb=0,L;da,db=1,-1;prev=xa<xb;t=0
    while len(meets)<2 and t<50:
        xa+=da*va*dt/84;xb+=db*vb*dt/84;t+=dt
        if xa>=L: xa=L;da=-1
        if xb<=0: xb=0;db=1
        if (xa<xb)!=prev: meets.append(round(xa,1));prev=xa<xb
    return meets
print('17',sim(144))
c=[x/100000 for x in range(1,100000) if round(7*x/100000+1e-12)==3 and math.floor(4*x/100000+0.5)==1]
print('18',min(c),max(c),{math.floor(20*x+0.5) for x in c},{math.floor(7*x+0.5) for x in c})
x=20
for _ in range(4): x=12*x-10*22
print('19',x)
def pos(start,v,L,t):
    d=(v*t)%(2*L); x=d if d<=L else 2*L-d
    return x if start==0 else L-x
def meets(L,va,vb,T=20,n=400000):
    out=[];prev=None
    for i in range(1,n):
        t=T*i/n;a=pos(0,va,L,t);b=pos(1,vb,L,t);s=a<b
        if prev is not None and s!=prev: out.append(round(a,1))
        prev=s
        if len(out)==2:break
    return out
print('17',meets(144,84,60))
