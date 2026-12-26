# sepfix.py <batch>: βγάζει την κλάση separator (flex) από div που έχουν κείμενο/τύπους· δεν πειράζει τίποτα άλλο
import json,re,sys,gzip,os,html
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as T
VOID={'img','br','hr','input','meta','link','source','wbr','col','embed'}
TAG=re.compile(r'<!--.*?-->|<(script|style)\b.*?</\1>|<(/?)([a-zA-Z][\w-]*)([^>]*)>',re.S)
def fix(c):
    st=[];cut=[];pos=0
    def text(t):
        if html.unescape(re.sub(r'\s|&nbsp;|\u200b','',t)).strip('\u200b\xa0\ufeff'):
            for e in st:
                if e[1]: e[2]=True
    for m in TAG.finditer(c):
        text(c[pos:m.start()]);pos=m.end();n=(m.group(3) or '').lower()
        if not n: continue
        if m.group(2):
            for j in range(len(st)-1,-1,-1):
                if st[j][0]==n:
                    for e in st[j:]:
                        if e[1] and e[2]: cut.append(e[1])
                    del st[j:];break
        elif n not in VOID and not m.group(4).endswith('/'):
            a=re.search(r'class="([^"]*)"',m.group(4)) if n=='div' else None
            sp=(m.start(),m.end()) if a and 'separator' in a.group(1).split() else None
            if n in('table','iframe','ul','ol','p','h2','h3') :
                for e in st:
                    if e[1] and n!='iframe': e[2]=True
            st.append([n,sp,False])
    for e in st:
        if e[1] and e[2]: cut.append(e[1])
    for a,b in sorted(cut,reverse=True):
        t=c[a:b];t2=re.sub(r'class="([^"]*)"',lambda k:(lambda L:'class="'+' '.join(L)+'"' if L else '')([x for x in k.group(1).split() if x!='separator']),t,count=1)
        c=c[:a]+re.sub(r'\s{2,}',' ',t2).replace(' >','>')+c[b:]
    if cut: c=re.sub(r'<a\b[^>]*>',lambda m:re.sub(r'\sstyle="\s*"','',re.sub(r'margin-(?:left|right):\s*-?[\d.]+em;?\s*','',m.group(0))),c)
    return c,len(cut)
if __name__=='__main__':
    A='/tmp/claude-0/s/436192197584/scratchpad/audit/';b=sys.argv[1]
    ids=[p['id'] for p in json.load(open(A+'rev.json')) if 'separator' in p['content'] and fix(p['content'])[1] and 'Πνευματικοί Λόγοι' not in p.get('labels',[])]
    print('candidates',len(ids))
    def g(i):
        try:p=bl.get(i)
        except RuntimeError as e:
            if str(e).startswith('404'): return i,None,None
            raise
        return i,p['content'],fix(p['content'])[0]
    R=[r for r in T(12).map(g,ids) if r[1] and r[1]!=r[2]];strip=lambda s:re.sub(r'<[^>]+>','',s)
    assert all(strip(o)==strip(n) for _,o,n in R)
    os.makedirs(f'batches/{b}',exist_ok=True)
    for f,k in(('new',2),('backup',1)): json.dump({r[0]:r[k] for r in R},gzip.open(f'batches/{b}/{f}.json.gz','wt'),ensure_ascii=False)
    print('changed',len(R))
