from fractions import Fraction as F
from itertools import product
print(1,(100//2)*(7-5)*1+100)
# 4: δύο παιδιά, αγόρι Τρίτη
S=[(a,b) for a in product('BG',range(7)) for b in product('BG',range(7))]
C=[s for s in S if ('B',1) in s]; print(4,F(sum(1 for s in C if s[0][0]=='B' and s[1][0]=='B'),len(C)))
# 3: ο καθένας 30 ποδήλατο, 30 πεζός
print(3,F(30,15)+F(30,5))
# 10 ρολόγια
r=F(58,60)*F(62,60)*F(58,60)*F(62,60); m=420*r; print(10,float(m),divmod(round(m),60))
# 12 κότες: τιμές σε πολλαπλάσια του 1/4
sol=set()
for p4 in range(1,200):
  for q4 in range(1,p4):
    p,q=F(p4,4),F(q4,4); A=[]
    for n in (10,16,26):
        a=[x for x in range(n+1) if x*p+(n-x)*q==35]
        if not a: break
        A.append(a)
    else: sol.add((p,q,tuple(map(tuple,A))))
print(12,sol)
print(13,[n for n in range(32,100) if (s:=str(n*n))[0]==s[1] and s[2]==s[3]])
print(15,[(x,y) for y in range(1,250) for x in range(y,250) if x%y==0 and x+y+x-y+x*y+x//y==243])
print(17,2**7); print(18,1-0.9**6)
