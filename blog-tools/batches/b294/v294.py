from itertools import product
D=['Δε','Τρ','Τε','Πε','Πα','Σα','Κυ']
M_lie={1,3,5}; N_lie={0,1,2}
for d in range(7):
    for first in ('M','N'):
        sec='N' if first=='M' else 'M'
        lie=lambda p:(d in (M_lie if p=='M' else N_lie))
        s1=(first=='N'); s2=(d==0)  # yesterday Sunday => today Monday
        s3=(d==3)  # tomorrow Friday => today Thursday
        s4=(d!=2) or True  # "I always tell truth on Wednesdays": true iff person truthful on Wed
        s4=(2 not in (M_lie if sec=='M' else N_lie))
        ok=all((not lie(first))==s for s in (s1,s2)) and all((not lie(sec))==s for s in (s3,s4))
        if ok: print(0,D[d],'first',first)
# 2 Jamie
def first_day(n):
    S={1};day=1
    while len(S)<n:
        S={k+1 for k in S if k<n}|({1,2} if n in S else set()); day+=1
    return day
print(2,[(n,first_day(n),(n-1)**2+2) for n in range(3,9)])
# 3
for a,b,c in product(range(4),range(3),range(3)):
    res=[]
    for tA,tB,tC in product([0,1],repeat=3):
        ok=(tA==(a==tA+tB+tC)) and (tB==(b==tA+tC)) and (tC==(c==tB+tC))
        if ok: res.append((tA,tB,tC))
    if res:
        cols=list(zip(*res))
        st=[('T' if all(x) else 'F' if not any(x) else '?') for x in cols]
        if sorted(st)==['?','F','T']: print(3,(a,b,c),st,res)
# 4
for removed in range(7):
    stm=[s for i,s in enumerate(range(7)) if i!=removed]
    sols=[]
    for t in product([0,1],repeat=6):
        T=sum(t);F=6-T
        cond={0:T>=1,1:T>=2,2:T>=3,3:F>=1,4:F>=2,5:F>=3,6:F>=4}
        if all(t[j]==cond[s] for j,s in enumerate(stm)): sols.append(F)
    print(4,removed,sols)
