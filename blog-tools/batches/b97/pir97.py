def f(n,coins=1000):
    # pirates indices 0..n-1, 0 proposes. returns list: payoff or 'dead'
    if n==1: return [coins]
    nxt=['dead']+f(n-1,coins)   # if proposer dies, index 0 dead, others shifted
    need=n//2+1-1   # strict majority, proposer votes yes
    # price for each voter i: if in nxt they are dead -> 0 suffices (survival); else nxt[i]+1 (bloodthirsty: equal -> no)
    price={i:(0 if nxt[i]=='dead' else nxt[i]+1) for i in range(1,n)}
    order=sorted(price,key=lambda i:price[i])
    cost=sum(price[i] for i in order[:need])
    if cost>coins: return nxt
    pay=[0]*n
    for i in order[:need]: pay[i]=price[i]
    pay[0]=coins-cost
    return pay
for n in range(1,6): print(n,f(n))
