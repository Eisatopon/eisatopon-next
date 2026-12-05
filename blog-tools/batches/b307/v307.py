from fractions import Fraction as F
print(1,[x for x in range(1,200) if F(x,6)+F(x,12)+F(x,7)+5+F(x,2)+4==x])
print(2,sum(range(500,1001)))
print(3,6+8-10)
sols=[(J,X,J-4) for J in range(5,100) for X in range(J-3,J) if 3*(J+X+J-4)==8*J]; print(5,sols)
s=''.join('0'*n+'7' for n in range(1,60)); print(9,s[999])
print(12,sum(F(k,13) for k in range(1,14)))
print(14,16+(8-3)*2)
cap=(8,5,3); start=(8,0,0); dist={start:0}; q=[start]
for st in q:
    for i in range(3):
        for j in range(3):
            if i!=j:
                t=list(st); m=min(t[i],cap[j]-t[j]); t[i]-=m; t[j]+=m; t=tuple(t)
                if t not in dist: dist[t]=dist[st]+1; q.append(t)
print(15,dist[(4,4,0)])
print(16,[x for x in range(1,200) if F(x,2)+F(x,4)+F(x,7)+3==x])
