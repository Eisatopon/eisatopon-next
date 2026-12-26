# img_build.py <batch>: N/R/T από im/out*.json πάνω στο ζωντανό· ελέγχει ότι η <img> είναι αυτή που κρίθηκε
import json,re,html,base64,gzip,os,sys
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as T
A='/tmp/claude-0/s/436192197584/scratchpad/audit/';b=sys.argv[1];SKIP={2939}
SR={(r[0],r[1]):r[2] for r in json.load(open(A+'al/rows.json'))};X={}
for k in range(3):
    for r in json.load(open(A+f'im/out{k}.json')):
        if r['act']!='K' and r['n'] not in SKIP: X.setdefault(str(r['id']),[]).append(r)
key=lambda s:re.sub(r'^https?:','',html.unescape(s))
def one(z):
    i,L=z;w=[]
    try:p=bl.get(i)
    except RuntimeError as e: return i,None,[str(e)[:40]]
    if p['status']!='LIVE': return i,None,[p['status']]
    c=o=p['content'];t=None;ims=[m.group(0) for m in re.finditer(r'<img[^>]*>',c)]
    for r in L:
        if r['act'] in('N','R'):
            s=key(SR[(i,r['j'])]);g=[x for x in ims if key((re.findall(r'src="([^"]*)"',x) or [''])[0])==s]
            if not g or c.count(g[0])<1: w.append(f"{r['n']} img not found");continue
            g=g[0]
            if r['act']=='N':
                d=base64.b64encode(open(A+'im/'+r['file'].replace('im/',''),'rb').read()).decode()
                n=f'<img alt="{html.escape(r["alt"],quote=True)}" data-original-width="1200" data-original-height="720" width="760" style="display:block;margin:0 auto;height:auto;max-width:100%" src="data:image/jpeg;base64,{d}"/>'
                k=c.index(g);m=re.search(r'<a\b[^>]*href="([^"]*)"[^>]*>\s*$',c[:k])
                if m and re.search(r'blogger\.googleusercontent|bp\.blogspot|\.(?:png|jpe?g|gif|webp)(?:$|\?)',m.group(1),re.I) and re.match(r'\s*</a>',c[k+len(g):]):
                    e=k+len(g)+re.match(r'\s*</a>',c[k+len(g):]).end();c=c[:m.start()]+n+c[e:]
                else: c=c.replace(g,n,1)
            else:
                n=re.sub(r'<a\b[^>]*>\s*'+re.escape(g)+r'\s*</a>','',c,count=1);c=n if n!=c else c.replace(g,'',1)
                c=re.sub(r'<div[^>]*separator[^>]*>(?:\s|&nbsp;|<br\s*/?>)*</div>','',c)
        for a,n in r.get('edits') or []:
            if c.count(a)!=1: w.append(f"{r['n']} edit x{c.count(a)} {a[:50]!r}")
            else: c=c.replace(a,n,1)
        if r.get('title'): t=r['title']
    return i,(o,c,t,p['title'],p['url']),w
R=list(T(8).map(one,X.items()));N={};O={};NT={};OT={}
for i,x,w in R:
    if w: print(i,w)
    if x:
        if x[0]!=x[1]: O[i],N[i]=x[0],x[1]
        if x[2] and x[2]!=x[3]: NT[i]=x[2];OT[i]=[x[3],x[4]]
D=f'batches/{b}/';os.makedirs(D,exist_ok=True)
for f,z in(('new',N),('backup',O)): json.dump(z,gzip.open(D+f+'.json.gz','wt'),ensure_ascii=False)
json.dump(NT,open(D+'new-titles.json','w'),ensure_ascii=False);json.dump(OT,open(D+'old-titles.json','w'),ensure_ascii=False)
json.dump([x[4] for i,x,w in R if x],open(D+'urls.json','w'));print(len(X),'content',len(N),'titles',NT)
