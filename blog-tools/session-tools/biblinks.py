# biblinks.py <posts.json> <out.json>: κατάσταση κάθε εξωτερικού συνδέσμου (ok/dead/private/unsure) με έλεγχο σώματος για Drive, box, mediafire κ.λπ.
import sys,json,re,html,subprocess,random,os
from concurrent.futures import ThreadPoolExecutor
from collections import defaultdict,Counter
from urllib.parse import urlsplit
L=json.load(open(sys.argv[1]));P={}
for p in L:
    P[p['id']]=sorted({html.unescape(u).strip() for u in re.findall(r'<(?:a|iframe|embed)\b[^>]*?(?:href|src)=["\'](https?://[^"\']+)',p['content']) if not re.search(r'googleusercontent|bp\.blogspot|eisatopon\.|mathjax|facebook\.com/sharer|google\.com/search|flagcdn',u)})
H=defaultdict(list)
for u in {u for v in P.values() for u in v}:H[urlsplit(u).netloc].append(u)
random.seed(1)
for h in H:
    if len(H[h])>400:H[h]=random.sample(H[h],30)
R={}
def one(u):
    v=u
    m=re.search(r'(?:drive|docs)\.google\.com/.*?(?:/d/|[?&]id=|folders/)([\w-]{20,})',u)
    if m and 'folders' not in u and 'document' not in u and 'forms' not in u and 'spreadsheets' not in u and 'presentation' not in u:v=f'https://drive.google.com/file/d/{m[1]}/view'
    f=f'/tmp/claude-0/s/436192197584/scratchpad/q/bl{os.getpid()}_{abs(hash(u))}'
    r=subprocess.run(['curl','-sL','-A','eisatopon-image-research/1.0','--max-filesize','400000000','-r','0-60000','-o',f,'-w','%{http_code}\t%{url_effective}\t%{content_type}','--max-time','30',v],capture_output=True,text=True)
    c,e,t=(r.stdout.split('\t')+['','',''])[:3];b=b''
    try:b=open(f,'rb').read(60000);os.remove(f)
    except Exception:pass
    s=b.decode('utf8','ignore');T=(re.search(r'<title[^>]*>(.*?)</title>',s,re.S|re.I) or [0,''])[1].strip()[:90]
    a,z=urlsplit(v),urlsplit(e);st='ok' if c[:1]=='2' else 'dead' if c in('404','410') else 'unsure '+c
    if 'accounts.google.com' in z.netloc:st='private'
    elif st=='ok':
        if (len(a.path.strip('/'))>3 or a.query) and not z.path.strip('/') and not z.query:st='home'
        elif re.search(r'\.(pdf|docx?|zip|ps|djvu|rar|epub)$',a.path,re.I) and b[:4]!=b'%PDF' and re.search(r'<html|<!doctype',s[:3000],re.I):st='html-not-file'
        elif re.search(r'not found|404|δεν βρέθηκε|removed|deleted|no longer|error|domain|for sale|parked|suspended',T,re.I):st='soft '
        elif re.search(r'(?:drive|docs)\.google',a.netloc) and re.search(r'item is in the trash|does not exist|violat',s,re.I):st='soft '
    return st+'\t'+T
def lane(h):
    bad=0
    for u in H[h]:
        if bad>=5 and not any(R[x].startswith('ok') for x in H[h] if x in R):R[u]='unsure host\t';continue
        R[u]=one(u);bad+=R[u].startswith('unsure')
jobs=[]
def split(h):
    return [H[h]]
with ThreadPoolExecutor(24) as ex:
    big=[u for h in H if re.search(r'drive\.google|docs\.google|archive\.org',h) for u in H[h]]
    f=[ex.submit(lambda u:R.__setitem__(u,one(u)),u) for u in big]
    list(ex.map(lane,[h for h in H if not re.search(r'drive\.google|docs\.google|archive\.org',h)]));[x.result() for x in f]
json.dump(dict(P=P,R=R),open(sys.argv[2],'w'),ensure_ascii=False);print(Counter(v.split('\t')[0] for v in R.values()))
