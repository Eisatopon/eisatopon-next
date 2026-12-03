from itertools import permutations,product,combinations
print('0',[n for n in range(10,100) if len(str(n**4))==7 and sorted(str(n)+str(n**4))==sorted('012345678')], [n**4 for n in [0]])
rooks={(3,4),(6,6)}
c=0
for s in range(1,9):
    for r in range(1,10-s):
        for col in range(1,10-s):
            if not any(r<=a<r+s and col<=b<col+s for a,b in rooks): c+=1
print('1',c)
print('2',[(a,b,cc,d,e) for a,b,cc,d,e in product(range(10),repeat=5) if e+cc==14 and d==b+1 and a==2*b-1 and b+cc==10 and a+b+cc+d+e==30])
n=56
while not (n%100==56 and sum(map(int,str(n)))==56): n+=56
print('4',n)
def tower(h,m):
    # 1998^^h mod m via generalized Euler; brute with pow and big exponent cap
    from sympy import totient
    if h==1: return 1998%m
    if m==1: return 0
    t=totient(m); e=tower(h-1,int(t))
    return pow(1998,int(e)+int(t)*5,m)
print('5',[tower(h,10000) for h in range(2,8)], pow(1998,1998,10000))
print('11',[5*n+2 for n in (2,5,40)])
rows=['111','333','777','999'];sols=[]
cells=[(i,j) for i in range(4) for j in range(3)]
for rem in combinations(cells,5):
    s=sum(int(rows[i][j])*10**(2-j) for i,j in cells if (i,j) not in rem)
    if s==1111: sols.append(rem)
print('12',len(sols),sols)
def crypt(words,res):
    L=sorted(set(''.join(words)+res));S=[]
    lead={w[0] for w in words+[res]}
    for p in permutations(range(10),len(L)):
        m=dict(zip(L,p))
        if any(m[x]==0 for x in lead):continue
        v=lambda w:int(''.join(str(m[x]) for x in w))
        if sum(v(w) for w in words)==v(res):S.append([v(w) for w in words]+[v(res)])
    return S
for name,w,r in [('13',['PACIFIC','BALTIC','ARCTIC'],'CCCCCCC'),('14',['TILES','PUZZLES'],'PICTURE'),('15',['THREE','THREE','TWO','TWO','ONE'],'ELEVEN'),('16',['DOUBLE','DOUBLE','TOIL'],'TROUBLE'),('19',['NUMBER','NUMBER'],'PUZZLE')]:
    S=crypt(w,r);print(name,len(S),S[:3])
print('18',2005-999-888)
