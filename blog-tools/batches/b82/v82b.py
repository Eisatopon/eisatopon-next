import itertools,sys,random,math
# Kirkman backtracking
P=list(range(15))
used=set()
days=[]
def solve_day(day,avail,cur):
    if not avail: return True
    a=min(avail)
    for b in sorted(avail):
        if b<=a or (a,b) in used: continue
        for c in sorted(avail):
            if c<=b or (a,c) in used or (b,c) in used: continue
            t=(a,b,c);cur.append(t)
            for p in itertools.combinations(t,2): used.add(p)
            if solve_day(day,avail-set(t),cur):
                return True
            for p in itertools.combinations(t,2): used.discard(p)
            cur.pop()
    return False
def solve(d):
    if d==7: return True
    cur=[]
    # need to enumerate all day partitions with backtracking across days
    return rec_day(d,set(P),cur)
def rec_day(d,avail,cur):
    if not avail:
        days.append(list(cur))
        if solve(d+1): return True
        days.pop(); return False
    a=min(avail)
    for b in sorted(avail):
        if b<=a or (a,b) in used: continue
        for c in sorted(avail):
            if c<=b or (a,c) in used or (b,c) in used: continue
            t=(a,b,c);cur.append(t)
            for p in itertools.combinations(t,2): used.add(p)
            if rec_day(d,avail-set(t),cur): return True
            for p in itertools.combinations(t,2): used.discard(p)
            cur.pop()
    return False
print(solve(0))
L='ΑΒΓΔΕΖΗΘΙΚΛΜΝΞΟ'
for d in days: print(' '.join(''.join(L[i] for i in t) for t in d))
# verify
pairs=set(p for d in days for t in d for p in itertools.combinations(t,2));print(len(pairs))
