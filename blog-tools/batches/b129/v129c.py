from itertools import combinations
def att(q):
    s=set()
    for r,c in q:
        for i in range(8):
            for j in range(8):
                if i==r or j==c or i-j==r-c or i+j==r+c: s.add((i,j))
    return s
Q=[(1,1),(3,4),(3,6),(4,2),(5,5)]
print('4 image dominates',len(att(Q))==64)
cells=[(i,j) for i in range(8) for j in range(8)]
A={c:att([c]) for c in cells}
four=any(len(A[a]|A[b]|A[c]|A[d])==64 for a,b,c,d in combinations(cells,4))
print('4 queens suffice?',four)
# sudoku
_=0
P=[[_,_,2,_,7,5,_,8,_],[_,_,3,1,_,_,_,4,_],[_,_,6,3,_,8,9,_,2],[_,_,_,5,_,_,_,_,_],[_,6,1,4,_,2,7,3,_],[_,_,_,_,_,6,_,_,_],[2,_,8,9,_,4,5,_,_],[_,7,_,_,_,1,3,_,_],[_,4,_,7,5,_,8,_,_]]
sols=[]
def ok(g,r,c,v):
    if v in g[r] or v in [g[i][c] for i in range(9)]: return False
    br,bc=r//3*3,c//3*3
    return all(g[i][j]!=v for i in range(br,br+3) for j in range(bc,bc+3))
def solve(g):
    for r in range(9):
        for c in range(9):
            if g[r][c]==0:
                for v in range(1,10):
                    if ok(g,r,c,v):
                        g[r][c]=v;solve(g);g[r][c]=0
                        if len(sols)>1: return
                return
    sols.append([row[:] for row in g])
solve(P);print('17',len(sols),sols[:1])
W={1:'ένα',2:'δύο',3:'τρία',4:'τέσσερα',5:'πέντε',6:'έξι',7:'επτά εφτά',8:'οκτώ οχτώ',9:'εννέα εννιά',10:'δέκα',11:'έντεκα',12:'δώδεκα',20:'είκοσι',30:'τριάντα',40:'σαράντα',50:'πενήντα',60:'εξήντα',70:'εβδομήντα',80:'ογδόντα',90:'ενενήντα'}
def name(n):
    if n in W: return W[n]
    if n<20: return 'δεκα'+W[n-10]
    t=n//10*10; return W[t]+' '+W[n%10]
print('15',next(n for n in range(1,100) if 'μ' in name(n)), [n for n in range(1,70) if 'μ' in name(n)])
