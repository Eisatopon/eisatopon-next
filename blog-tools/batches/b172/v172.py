import itertools, math, datetime
from fractions import Fraction as F
print('sand',2**4-2)
print('toys',[(l,s,c,l+s+c) for l in range(30) for s in range(30) for c in range(30) if 6*l+2*s+8*c==118 and 4*l+2*s==22 and 2*c==22])
sol=[]
for p in itertools.permutations(range(10),6):
    if 0 not in p or p[4]==0 or p[0]==0 and False: continue
    if any((p[i]-p[i+1])%2==0 for i in range(5)): continue
    if any(abs(p[i]-p[i+1])<3 for i in range(5)): continue
    a,b,c=10*p[0]+p[1],10*p[2]+p[3],10*p[4]+p[5]
    if c==0 or a%c or b%c: continue
    sol.append(''.join(map(str,p)))
print('code',sol)
# 7 rectangles: half-unit grid
res=set()
def rects3(W,H):
    out=[]
    # two parallel cuts
    for x1 in range(1,2*W):
        for x2 in range(x1+1,2*W):
            out.append([(F(x1,2),H),(F(x2-x1,2),H),(W-F(x2,2),H)])
    for x in range(1,2*W):
        L=F(x,2); R=W-L
        for y in range(1,2*H):
            out.append([(L,F(y,2)),(L,H-F(y,2)),(R,H)])
            out.append([(R,F(y,2)),(R,H-F(y,2)),(L,H)])
    return out
for W in range(1,11):
    H=11-W
    for rs in rects3(W,H)+[[(b,a) for a,b in r] for r in rects3(H,W)]:
        if sum(2*(a+b) for a,b in rs)==22+18 and any(sorted((a,b))==[2,6] for a,b in rs): res.add(tuple(sorted((W,H))))
print('rect',res)
print('bro',[(P,S,B) for P in range(1,16) for S in range(1,16) for B in range(1,16) if 2*P==5*(B-S) and S==2*(B-P) and B==8*(S-P)])
print('odd',[n for n in range(100,1000) if all(int(c)%2 for c in str(n)) and n+421<1000 and all(int(c)%2==0 for c in str(n+421))])
days=['Δ','Τρ','Τε','Π','Πα','Σ','Κ']
Pt={0,4,6}; Ft={2,3,4}
said=lambda T,d,claim_truthful_yday: ((d in T)==( ((d-1)%7 in T)==claim_truthful_yday))
print('liar1',[days[d] for d in range(7) if said(Pt,d,True)],'liar2',[days[d] for d in range(7) if said(Pt,d,False) and said(Ft,d,False)])
best=0
for p in itertools.permutations(range(1,10),8):
    T,E,S_,O,V,A,N,I=p
    prod=T*T*E*E*S_*O*V*A*N*I
    if math.isqrt(prod)**2==prod:
        n=int(''.join(map(str,[T,E,S_,T,O,V,A,N,I,E])))
        best=max(best,n)
print('testovanie',best)
print('groups',[(d,t,p) for d in range(31) for t in range(31) for p in range(1,31) if d+t+p==30 and 2*d+3*20+4*t+5*p==168 and t>max(d,20,p)])
print('flowers',(lambda t:(lambda p:(lambda s:s+t*p)((p-3)/2))((30-t)/2))(20))
print('alarm',datetime.date(2024,12,11)-datetime.timedelta(days=45))
