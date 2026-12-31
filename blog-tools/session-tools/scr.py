import re,os,json,html,collections
from fractions import Fraction as F
from functools import lru_cache
S=os.environ['S']
# λύσεις: όλες οι παραστάσεις με κάθε αριθμό ακριβώς μία φορά, + − × ÷
@lru_cache(None)
def ex(t):
    if len(t)==1:return {F(t[0]):(0,str(t[0]),9)}
    R={}
    n=len(t)
    for m in range(1,2**n-1):
        a=tuple(t[i] for i in range(n) if m>>i&1);b=tuple(t[i] for i in range(n) if not m>>i&1)
        A,B=ex(a),ex(b)
        for x,(cx,sx,px) in A.items():
            for y,(cy,sy,py) in B.items():
                def put(v,s,p,c):
                    if v not in R or (c,len(s),s)<(R[v][0],len(R[v][1]),R[v][1]):R[v]=(c,s,p)
                w=lambda s,p,q:s if p>=q else '('+s+')'
                c=cx+cy
                neg=5 if x<0 or y<0 else 0
                if a<=b: put(x+y,sx+' + '+sy,1,c+1+neg);put(x*y,w(sx,px,2)+' × '+w(sy,py,2),2,c+1+neg)
                put(x-y,sx+' − '+w(sy,py,2),1,c+1+neg+(5 if x<y else 0))
                if y: put(x/y,w(sx,px,2)+' : '+w(sy,py,3),2,c+1+neg+(4 if (x/y).denominator>1 else 0))
    return R
def val(s): return eval(re.sub(r'(\d+)',r'F(\1)',s.replace('×','*').replace(':','/').replace('−','-')))
if __name__=='__main__':
    g=collections.defaultdict(list);odd=[]
    for b in('sc1','sc2','sc3'):
        for q in re.split(r'^### ',open(f'{S}/{b}_digest.txt').read(),flags=re.M)[1:]:
            h,_,t=q.partition('\n');k,i,ti=h.split(' | ')[:3]
            t=re.sub(r'\[[^\]]*\]','',t).strip()
            m=re.search(r'τους αριθμούς ([\d, και]+?) από.*?τον αριθμό (-?\d+)\s*\.?\s*$',t,re.S)
            if not m: odd.append((b,k,i,ti,t[:260]));continue
            n=tuple(sorted(map(int,re.findall(r'\d+',m[1]))));T=int(m[2]);r=ex(n).get(F(T))
            if r: assert val(r[1])==T and sorted(map(int,re.findall(r'\d+',r[1])))==list(n)
            g[n,T].append((b,int(k),i,ti,r[1] if r else None,m[1]))
    print('ομάδες',len(g),'χωρίς λύση',[(k,v[0][:4],v[0][5]) for k,v in g.items() if not v[0][4]])
    print('διπλά',{str(k):[(x[0],x[1]) for x in v] for k,v in g.items() if len(v)>1})
    print('odd',len(odd));[print(o) for o in odd]
    print('5+ αριθμοί/άλλο πλήθος',[(k) for k in g if len(k[0])!=4]);print([ (k,v[0][4]) for k,v in list(g.items())[:14]])
    json.dump([[list(n),T,v] for (n,T),v in g.items()],open(S+'/scr.json','w'),ensure_ascii=False)
