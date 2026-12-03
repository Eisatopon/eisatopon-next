import sys
def solve(eqs,limit=5):
    # eqs: list of (addends, result); shared letter mapping, distinct digits
    letters=[];lead=set()
    for adds,res in eqs:
        for w in adds+[res]:
            lead.add(w[0])
    maxlen=max(len(r) for _,r in eqs)
    order=[]
    for col in range(maxlen):
        for adds,res in eqs:
            for w in adds+[res]:
                if col<len(w) and w[-1-col] not in order: order.append(w[-1-col])
    sols=[];m={};used=set()
    def check(depth_col):
        # verify columns fully assigned up to depth_col
        for adds,res in eqs:
            carry=0
            for col in range(maxlen):
                ws=[w for w in adds+[res] if col<len(w)]
                if any(w[-1-col] not in m for w in ws): break
                s=sum(m[w[-1-col]] for w in adds if col<len(w))+carry
                r=m[res[-1-col]] if col<len(res) else 0
                if s%10!=r: return False
                carry=s//10
            else:
                if carry: return False
        return True
    def rec(i):
        if len(sols)>=limit: return
        if i==len(order):
            if check(0): sols.append(dict(m))
            return
        L=order[i]
        for d in range(10):
            if d in used or (d==0 and L in lead): continue
            m[L]=d;used.add(d)
            if check(0): rec(i+1)
            del m[L];used.discard(d)
    rec(0);return sols
def val(w,m): return int(''.join(str(m[c]) for c in w))
P={'0':[(['COCA','COLA'],'OASIS')],'1':[(['HERE','SHE'],'COMES')],'2':[(['MEMO','FROM'],'HOMER')],'3':[(['CROSS','ROADS'],'DANGER')],'16':[(['SPEED','LIMIT'],'FIFTY')],
'7':[(['ACCELERATE','CAPITALIST'],'ERYSIPELAS'),(['ACCUMULATE','UNTENANTED'],'MULTIMEDIA')],
'8':[(['AESTHETICS','INACTIVATE'],'CONVENIENT'),(['ALTERNATOR','ENDANGERED'],'REARMAMENT')],
'10':[(['ALTERNATOR','TARANTELLA'],'ORATORICAL'),(['AMANUENSIS','LITERALISM'],'TARANTELLA')],
'11':[(['ANIMADVERT','DETERMINED'],'WINTERTIME'),(['ANTICANCER','RELENTLESS'],'ELECTRONIC')],
'12':[(['ANTIPROTON','CONGREGATE'],'GEOCENTRIC'),(['ATTAINMENT','DERMATITIS'],'SIDESADDLE')],
'13':[(['CANTONMENT','TRANSITION'],'ANTICANCER'),(['CENTIMETER','DOMINATION'],'ENDEARMENT')],
'18':[(['CONTENTION','ELECTRONIC'],'UNCULTURED'),(['DEPENDENCY','EPINEPHRIN'],'PYRIMIDINE')]}
for k in sys.argv[1:] or P:
    S=solve(P[k]);print(k,len(S),[[val(w,s) for a,r in P[k] for w in a+[r]] for s in S])
print('--- separately')
for k in ['7','8','10','11','12','13','18']:
    for e in P[k]:
        S=solve([e]);print(k,e[1],len(S),[[val(w,s) for w in e[0]+[e[1]]] for s in S][:2])
