import sympy as sp, itertools, sys
exec(open('v129.py').read().split("for k in sys.argv")[0])
def smart(rows,rs,cs,anti,main):
    blanks=[(i,j) for i in range(4) for j in range(4) if rows[i][j] is None]
    X=sp.symbols('x0:%d'%len(blanks));g=[r[:] for r in rows]
    for (i,j),x in zip(blanks,X): g[i][j]=x
    eqs=[sum(g[i])-rs[i] for i in range(4)]+[sum(g[i][j] for i in range(4))-cs[j] for j in range(4)]+[sum(g[i][i] for i in range(4))-main,sum(g[i][3-i] for i in range(4))-anti]
    sol=sp.solve(eqs,X,dict=True)
    if not sol: return []
    s=sol[0];free=[x for x in X if x not in s]
    out=[]
    for vals in itertools.product(range(10),repeat=len(free)):
        sub=dict(zip(free,vals));full={x:(s[x].subs(sub) if x in s else sub[x]) for x in X}
        if all(v.is_integer and 0<=v<=9 for v in map(sp.Integer if False else sp.nsimplify,full.values())):
            h=[r[:] for r in rows]
            for (i,j),x in zip(blanks,X): h[i][j]=int(full[x])
            out.append(h)
    return out
for k in G:
    S=smart(*G[k]);print(k,len(S),S[:1],flush=True)
