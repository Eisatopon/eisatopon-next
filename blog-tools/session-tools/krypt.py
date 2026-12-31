import re,os,json,html,itertools,time
S=os.environ['S']
def solve(A,Z,lim=20,base=10):
    # A: προσθετέοι, Z: άθροισμα· αναζήτηση στήλη στήλη με κρατούμενα
    W=A+[Z];L=sorted(set(''.join(W)));
    if len(L)>base:return []
    lead={w[0] for w in W if len(w)>1};n=max(map(len,W));out=[];m={};used=set();t0=time.time()
    def col(c,carry):
        if len(out)>=lim or time.time()-t0>20:return
        if c==n:
            if carry==0:out.append(dict(m))
            return
        ls=[w[-1-c] for w in A if c<len(w)];z=Z[-1-c] if c<len(Z) else None
        un=[x for x in dict.fromkeys(ls+([z] if z else [])) if x not in m]
        def rec(i):
            if len(out)>=lim:return
            if i==len(un) or (z and un[i]==z and i==len(un)-1):
                s=carry+sum(m[x] for x in ls) if all(x in m for x in ls) else None
                if s is None:
                    pass
                else:
                    d,k=s%base,s//base
                    if z is None:
                        if d==0:col(c+1,k)
                        return
                    if z in m:
                        if m[z]==d:col(c+1,k)
                        return
                    if d in used or (d==0 and z in lead):return
                    m[z]=d;used.add(d);col(c+1,k);del m[z];used.discard(d);return
            x=un[i]
            for d in range(base):
                if d in used or (d==0 and x in lead):continue
                m[x]=d;used.add(d);rec(i+1);del m[x];used.discard(d)
        rec(0)
    col(0,0);return out
if __name__=='__main__':
    for b in('kr1','kr2'):
        for q in re.split(r'^### ',open(f'{S}/{b}_digest.txt').read(),flags=re.M)[1:]:
            h,_,t=q.partition('\n');k,i,ti=h.split(' | ')[:3];t=re.sub(r'\[[^\]]*\]','\n',t)
            ln=[re.sub(r'[\s+=_−-]','',l) for l in t.split('\n') if re.fullmatch(r'[\s+=_−-]*(?:[A-ZΑ-Ω][\s+=_−-]*){2,}',l.strip()) and len(l.strip())>2]
            r=''
            if len(ln)>=3:
                s=solve(ln[:-1],ln[-1]);r=f"{ln} → {len(s)} "+(' + '.join(''.join(str(s[0][c]) for c in w) for w in ln[:-1])+' = '+''.join(str(s[0][c]) for c in ln[-1]) if s else '')
            print(b,k,ti[:45],'|',r or ('?? '+re.sub(r'\s+',' ',t)[:150]))
