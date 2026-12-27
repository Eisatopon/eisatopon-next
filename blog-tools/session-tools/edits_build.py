# edits_build.py <batch> <dir με id.json {title,edits,note,draft}>: ελέγχει στο ζωντανό και γράφει new/backup + titles + drafts
import json,sys,glob,gzip,os,re
sys.path.insert(0,'.')
import bl
from concurrent.futures import ThreadPoolExecutor as T
b,d=sys.argv[1:3];F={os.path.basename(f)[:-5]:json.load(open(f)) for f in glob.glob(d+'/[0-9]*.json') if re.match(r'^\d{12,}$',os.path.basename(f)[:-5])}
# AITO: η μαζική διόρθωση «αυτόν τον πρόβλημα» → «αυτό το πρόβλημα» έγινε στα ζωντανά, άρα και στα αποσπάσματα
from urllib.parse import quote
AITO=[(quote('αυτόν τον πρόβλημα'),quote('αυτό το πρόβλημα'))]
def norm(t,c):
    for a,b in AITO:
        if t and a in t and a not in c: t=t.replace(a,b)
    return t
def one(x):
    i,r=x;p=bl.get(i);c=p['content'];w=[]
    for a,n in r.get('edits') or []:
        a=norm(a,c);n=norm(n,c)
        k=c.count(a)
        if k==0 and n and n in c: continue
        if k!=1:
            a2=a.replace('http://','https://')
            if c.count(a2)==1: a=a2
            else: w.append(f'edit x{k}: {a[:60]!r}');continue
        c=c.replace(a,n,1)
    for m in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',c,re.S):
        t=m.group(1) or m.group(2) or ''
        if '€' in t or re.search(r'<[a-z]',t): w.append('raw math '+t[:50])
    ds=re.findall(r'data-desc="([^"]*)"',c)
    if len(ds)!=1 or not 55<=len(ds[0])<215: w.append(f'meta {len(ds)}')
    return i,p,c,w
def one_(x):
    try: return one(x)
    except Exception as e: print(x[0],'ΛΕΙΠΕΙ',str(e)[:40])
R=[r for r in T(10).map(one_,F.items()) if r];N={};O={};NT={};OT={};DR=[]
for i,p,c,w in R:
    if w: print(i,F[i]['title'][:50],w[:3])
    if p['status']!='LIVE': print(i,'ΠΑΡΑΛΕΙΠΕΤΑΙ, status',p['status']);continue
    if c!=p['content']: N[i]=c;O[i]=p['content']
    t=F[i].get('title','').strip()
    if t and t!=p['title'].strip():
        if len(t)<=95: NT[i]=t;OT[i]=[p['title'],p['url']]
        else: print('long',i,t)
    if F[i].get('draft'): DR.append(i)
D=f'batches/{b}/';os.makedirs(D,exist_ok=True)
for f,z in(('new',N),('backup',O)): json.dump(z,gzip.open(D+f+'.json.gz','wt'),ensure_ascii=False)
json.dump(NT,open(D+'new-titles.json','w'),ensure_ascii=False,indent=0);json.dump(OT,open(D+'old-titles.json','w'),ensure_ascii=False,indent=0);json.dump(DR,open(D+'drafts.json','w'))
print(len(F),'content',len(N),'titles',len(NT),'drafts',DR)
