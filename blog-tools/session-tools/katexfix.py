# katexfix.py <batch>: επικολλημένα KaTeX → LaTeX από το annotation· χωρίς annotation μένει το <math>, φεύγει το katex-html· βγάζει σχόλια SEO/Prompt
import json,re,html,sys,gzip,os,collections
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as T
C=collections.Counter()
def span_end(c,a):
    d=0
    for m in re.finditer(r'<(/?)span\b[^>]*?(/?)>',c[a:]):
        if m.group(1): d-=1
        elif not m.group(2): d+=1
        if d==0: return a+m.end()
    return None
def conv(s,disp):
    A=re.findall(r'<annotation[^>]*>(.*?)</annotation>',s,re.S)
    if len(A)==1 and A[0].strip():
        t=html.unescape(A[0]).strip();t=t.replace('<',r'\lt ').replace('>',r'\gt ').replace('&','&amp;')
        if '€' in t: t=t.replace('€',r'\text{ευρώ}')
        C['tex']+=1;return (r'\[%s\]' if disp else r'\(%s\)')%t
    M=re.findall(r'<math\b.*?</math>',s,re.S)
    if len(M)==1: C['math']+=1;return M[0]
    C['left']+=1;return None
def fix(c):
    c=re.sub(r'<!--(?!more)(?:(?!-->).)*?(?:SEO|Prompt|Meta Desc|Image Alt)(?:(?!-->).)*?-->','',c,flags=re.S|re.I)
    pos=0
    while True:
        m=re.compile(r'<span class="katex(-display)?">').search(c,pos)
        if not m: break
        e=span_end(c,m.start())
        if e is None: pos=m.end();continue
        s=c[m.start():e]
        if m.group(1) and s.count('class="katex"')!=1: pos=m.end();continue
        n=conv(s,bool(m.group(1)))
        if n is None or n==s: pos=m.end();continue
        c=c[:m.start()]+n+c[e:];pos=m.start()+len(n)
    return c
if __name__=='__main__':
    A='/tmp/claude-0/s/436192197584/scratchpad/audit/';b=sys.argv[1];ids=[p['id'] for p in json.load(open(A+'rev.json')) if ('class="katex' in p['content'] or re.search(r'<!--(?!more)[^>]*(?:SEO|Prompt|Meta Desc|Image Alt)',p['content'],re.I)) and 'Πνευματικοί Λόγοι' not in p.get('labels',[])]
    def g(i):
        try:o=bl.get(i)['content']
        except RuntimeError as e:
            if str(e).startswith('404'): return i,None,None
            raise
        return i,o,fix(o)
    R=[r for r in T(12).map(g,ids) if r[1] and r[1]!=r[2]]
    im=lambda c:len(re.findall('<img',re.sub('<!--.*?-->','',c,flags=re.S)))
    bad=[i for i,o,n in R if o.count('eis-meta')!=n.count('eis-meta') or im(o)!=im(n)];print('skip',bad);R=[r for r in R if r[0] not in bad]
    os.makedirs(f'batches/{b}',exist_ok=True)
    for f,k in(('new',2),('backup',1)): json.dump({r[0]:r[k] for r in R},gzip.open(f'batches/{b}/{f}.json.gz','wt'),ensure_ascii=False)
    print(len(ids),'changed',len(R),dict(C))
    Q={p['id']:p for p in json.load(open(A+'rev.json'))}
    json.dump([dict(Q[r[0]],content=r[2]) for r in R if '\\(' in r[2] or '\\[' in r[2]],open(A+'mj/c0.json','w'),ensure_ascii=False)
    json.dump([Q[r[0]]['url'] for r in R if 'class="katex' in r[1]],open(f'batches/{b}/urls.json','w'))
