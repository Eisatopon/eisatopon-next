from fractions import Fraction as F
import sys
d=int(sys.argv[1]);targets=range(int(sys.argv[2]),int(sys.argv[3])+1)
LIM=10**7
E={}
for n in range(1,8):
    R={}
    if n<=3:
        v=F(int(str(d)*n)); R[v]=str(d)*n
    for k in range(1,n):
        A=E[k];B=E[n-k]
        if len(A)*len(B)>4e7: continue
        for a,ea in A.items():
            for b,eb in B.items():
                for v,e in ((a+b,f'({ea}+{eb})'),(a-b,f'({ea}-{eb})'),(a*b,f'({ea}×{eb})')):
                    if abs(v)<LIM and v.denominator<=1000 and v not in R: R[v]=e
                if b and a/b not in R:
                    v=a/b
                    if abs(v)<LIM and v.denominator<=1000: R[v]=f'({ea}÷{eb})'
    E[n]=R;print(n,len(R),file=sys.stderr)
miss=[t for t in targets if F(t) not in E[7]]
print('missing',miss)
import json
json.dump({t:E[7][F(t)] for t in targets if F(t) in E[7]},open(f'/tmp/claude-0/s84_{d}.json','w'),ensure_ascii=False)
