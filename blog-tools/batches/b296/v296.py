from itertools import product, permutations, combinations
import sympy as sp
# 0
print(0,len({s for s in (''.join(p) for p in set(permutations('2007'+'11'))) if s.replace('1','')=='2007'}))
# 1
st={(1,1,1)}
for _ in range(5):
    st={t for a,b,c in st for t in [(a+1,b,c),(a,b+1,c),(2*a,2*b,2*c),(3*a,3*b,3*c)]}
for n,o in zip('ABCDE',[(8,5,6),(8,4,2),(3,3,3),(6,6,4),(1,2,6)]): print(1,n,o in st)
# 3
a,b,T=sp.symbols('a b T',positive=True)
print(3,sp.solve([3*a+2*b-sp.Rational(55,100),a*(T-8)-sp.Rational(1,2),b*(T-9)-sp.Rational(1,2)],[a,b,T],dict=True))
# 11 magic triangle: corners shared
cnt=0;ex=None
for p in permutations(range(1,10)):
    A,B,C=p[0],p[1],p[2]; s1=A+p[3]+p[4]+B; s2=B+p[5]+p[6]+C; s3=C+p[7]+p[8]+A
    if s1==s2==s3: cnt+=1; ex=ex or (p,s1)
print(11,cnt,ex)
# 12
vals={sum(c) for r in range(1,7) for c in combinations([1,1,3,3,9,9],r)}; print(12,len(vals))
# 15
print(15,[t for t in range(2,400) if t%5<2 and t%6<2 and t%7<2][:3])
# 19
w='theorem'
print(19,len({p for p in permutations(w) if all(p[i]!=w[i] for i in range(7))}))
