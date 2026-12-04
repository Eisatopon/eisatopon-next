import itertools
from sympy import isprime
n=43252003274489856000; print('3',isprime(n-1))
tops=[4,6,9];mid=[6,3,1];bot=[6,7,8]
print('4',{100*sum(tops)+10*sum(mid)+sum(bot)}, set(sum(100*a+10*b+c for a,b,c in zip(tops,pm,pb)) for pm in itertools.permutations(mid) for pb in itertools.permutations(bot)))
E={('A','B'):2,('A','F'):5,('B','C'):6,('B','F'):11,('C','F'):10,('C','D'):8,('D','F'):13,('D','E'):4,('F','E'):4}
W={}
for (a,b),w in E.items(): W[(a,b)]=W[(b,a)]=w
best=min((sum(W[(p[i],p[i+1])] for i in range(5)),p) for p in itertools.permutations('ABCDEF') if all((p[i],p[i+1]) in W for i in range(5)))
print('5 path',best)
cyc=[(sum(W[(p[i],p[(i+1)%6])] for i in range(6)),p) for p in itertools.permutations('ABCDEF') if all((p[i],p[(i+1)%6]) in W for i in range(6))]
print('5 cycle',min(cyc) if cyc else None)
r=(7.37e9-7.04e9)/(30*86400); print('8',r,r*136)
s=[(a,b,c) for a in range(1,10) for b in range(10) for c in range(10) if int(f'5{b}3{a}{c}')+int(f'488{b}4')==int(f'{a}06{a}{c}3')]
print('13',s)
print('14',[x for x in range(100) if x+(x-5)+(x-1)==72])
s=[(A,B,C,D) for A,B,C,D in itertools.product(range(10),repeat=4) if 3+A+B+2==10 and A+4+2+C==10 and B+2+0+D==10 and 2+C+D+1==10]
print('18',len(s),{sum(x) for x in s})
