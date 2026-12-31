# spamscan.py : εξωτερικοί τομείς όλου του blog (GET αρχικής του κάθε συνδέσμου ανά τομέα), ένδειξη τζόγου/πώλησης
import json,os,re,html,subprocess,collections
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor as T
S=os.environ['S'];n=max(int(re.search(r'all(\d+)',f)[1]) for f in os.listdir(S+'/q') if re.fullmatch(r'all\d+\.json',f));P=json.load(open(f'{S}/q/all{n}.json'))
D=collections.defaultdict(lambda:collections.defaultdict(set))
for p in P:
    for u in re.findall(r'<(?:a|iframe)[^>]*?\s(?:href|src)=["\'](https?://[^"\']+)',html.unescape(p['c'])):
        try:h=urlsplit(u).netloc.lower().split(':')[0]
        except ValueError:continue
        if h and not re.search(r'(blogspot|googleusercontent|google|youtube|youtu\.be|wikipedia|wikimedia|eisatopon|facebook|twitter|x\.com|instagram|arxiv|doi\.org|sch\.gr|geogebra|dropbox|github)',h):D[h][u].add(p['id'])
B=re.compile(r'casino|καζίνο|καζινο|betting|στοίχημα|sportsbook|poker|slots?\b|judi|slot gacor|togel|\bbet\b|domain (?:is )?for sale|buy this domain|this domain|παρκαρ|viagra|escort|porn',re.I)
def g(h):
    u=min(D[h],key=len);r=subprocess.run(['curl','-sL','--max-time','12','--max-filesize','3000000','-A','eisatopon-image-research/1.0','-w','\n@@%{http_code} %{url_effective}','--',u.replace(' ','%20')],capture_output=True).stdout.decode('utf8','replace')
    b,_,m=r.rpartition('\n@@');t=re.search(r'<title[^>]*>(.*?)</title>',b,re.S|re.I);t=re.sub(r'\s+',' ',t[1])[:110] if t else ''
    d=re.search(r'<meta[^>]+name=["\']description["\'][^>]*content=["\']([^"\']{0,200})',b,re.I);d=d[1] if d else ''
    x=re.sub(r'<(script|style).*?</\1>|<[^>]+>',' ',b,flags=re.S);k=len(B.findall(x));return h,m[:120],t,d,k
R=list(T(40).map(g,D));json.dump(R,open(S+'/scan/hosts.json','w'),ensure_ascii=False)
print('τομείς',len(R))
for h,m,t,d,k in sorted(R,key=lambda r:-r[4]):
    if B.search(t+' '+d) or k>=6:
        ids={i for v in D[h].values() for i in v};print(k,h,'|',m[:60],'|',t[:80],'|',len(ids),sorted(ids)[:6])
json.dump({h:{u:sorted(v) for u,v in x.items()} for h,x in D.items()},open(S+'/scan/hostlinks.json','w'))
