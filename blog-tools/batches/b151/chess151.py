import sys
def solve(clues,pawn_dir=-1,find_all=True):
    sq=[(r,c) for r in range(8) for c in range(8) if (r,c) not in clues]
    inb=lambda r,c:0<=r<8 and 0<=c<8
    def att(piece,pos,occ):
        r,c=pos;out=[]
        if piece=='K': out=[(r+a,c+b) for a in(-1,0,1) for b in(-1,0,1) if (a or b)]
        elif piece=='N': out=[(r+a,c+b) for a,b in((1,2),(2,1),(-1,2),(-2,1),(1,-2),(2,-1),(-1,-2),(-2,-1))]
        elif piece=='P': out=[(r+pawn_dir,c-1),(r+pawn_dir,c+1)]
        else:
            dirs={'R':[(0,1),(1,0),(0,-1),(-1,0)],'B':[(1,1),(1,-1),(-1,1),(-1,-1)]}
            dirs['Q']=dirs['R']+dirs['B']
            for a,b in dirs[piece]:
                x,y=r+a,c+b
                while inb(x,y):
                    out.append((x,y))
                    if (x,y) in occ: break
                    x+=a;y+=b
        return [p for p in out if inb(*p)]
    order='KNPQRB'; sols=[]
    def rec(i,place):
        occ=set(place.values())
        cnt={k:0 for k in clues}
        for pc,pos in place.items():
            for t in att(pc,pos,occ):
                if t in cnt: cnt[t]+=1
        rem=6-i
        for k,v in clues.items():
            fixed=sum(1 for pc,pos in place.items() if pc in 'KNP' and k in att(pc,pos,occ))
            if fixed>v or cnt[k]+rem<v: return
        if i==6:
            if all(cnt[k]==v for k,v in clues.items()): sols.append(dict(place))
            return
        for s in sq:
            if s in occ: continue
            place[order[i]]=s; rec(i+1,place); del place[order[i]]
    rec(0,{}); return sols
V={(0,2):0,(0,3):0,(1,2):1,(1,4):1,(2,2):2,(2,4):2,(3,2):3,(3,4):3,(4,2):4,(4,4):4,(7,6):0}
VI={(1,2):2,(1,6):3,(2,3):2,(4,1):3,(4,6):3,(6,4):3,(7,2):1}
which=sys.argv[1]; d=int(sys.argv[2])
s=solve(V if which=='V' else VI,d); print(which,d,len(s),s[:3])
