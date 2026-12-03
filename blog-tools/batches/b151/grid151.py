import itertools
from collections import Counter
def between(r):
    i=[k for k,x in enumerate(r) if x==0]; return sum(r[i[0]+1:i[1]])
def grid(top,right,n,vals):
    rs=sorted(set(itertools.permutations(list(vals)+[0,0])))
    full=Counter(list(vals)+[0,0]); sols=[]
    def colok(g,c,v):
        col=[r[c] for r in g]; z=[i for i,x in enumerate(col) if x==0]
        if len(z)==2: return sum(col[z[0]+1:z[1]])==v
        return True
    def rec(g,cols):
        if len(g)==n: sols.append([r[:] for r in g]); return
        for r in rs:
            if len(g) in right and between(r)!=right[len(g)]: continue
            if any(cols[c][r[c]]>=full[r[c]] for c in range(n)): continue
            g.append(r)
            if all(colok(g,c,v) for c,v in top.items()):
                for c in range(n): cols[c][r[c]]+=1
                rec(g,cols)
                for c in range(n): cols[c][r[c]]-=1
            g.pop()
    rec([],[Counter() for _ in range(n)]); return sols
ex=grid({2:0,3:4},{1:5,2:4,4:3},5,(1,2,3)); print('example',len(ex),ex[:1],flush=True)
s=grid({2:2,3:8,5:9},{1:0,3:6,4:9},6,(1,2,3,4)); print('grid',len(s)); [print(r) for r in s[:3]]
