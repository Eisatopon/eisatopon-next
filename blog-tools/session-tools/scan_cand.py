import json,os,collections,re,html,subprocess
from concurrent.futures import ThreadPoolExecutor as E
S=os.environ['S'];P={p['id']:p for p in json.load(open(S+'/q/all14.json'))}
D=S+'/scan/';ids=json.load(open(D+'ids.json'))
UL=json.load(open(D+'links.json'));UI=json.load(open(D+'imgs.json'));BL=json.load(open(D+'links_bad.json'));BI=json.load(open(D+'imgs_bad.json'))
def re1(u):
    r=subprocess.run(['curl','-sL','--max-time','15','--max-filesize','3000000','-A','eisatopon-image-research/1.0','-o','/dev/null','-w','%{http_code}','--',u.replace(' ','%20')],capture_output=True,text=True);return u,r.stdout,r.returncode
c=BL['dead']+BL['noconn6']+BL['soft404']+BI['dead']
R={u:(a,b) for u,a,b in E(16).map(re1,c)}
dead={u for u,(a,b) in R.items() if a in('404','410') or b==6}|set(BL['soft404'])
print('confirmed',len(dead),'of',len(c))
pl=collections.defaultdict(list);pi=collections.defaultdict(list)
for u,v in UL.items():
    for i in v:pl[i].append(u)
for u,v in UI.items():
    for i in v:pi[i].append(u)
tx=lambda i:re.sub(r'\s+',' ',html.unescape(re.sub(r'<(script|style).*?</\1>|<[^>]+>',' ',P[i]['c'],flags=re.S))).strip()
A=[];B=[];C=[]
for i in ids:
    L=pl[i];d=[u for u in L if u in dead];im=[u for u in pi[i] if u in dead];n=len(tx(i))
    if L and len(d)==len(L) and n<400:A.append(i)
    elif im and len(im)==len(pi[i]) and n<400:B.append(i)
    elif d or im:C.append((i,len(d),len(L),len(im),n))
g=collections.defaultdict(list)
for i in ids:
    x=re.sub(r'\W+','',tx(i)).lower()
    if len(x)>40:g[x].append(i)
G=[]
for v in g.values():
    if len(v)>1:
        k=[(tuple(sorted(pl[i])),len(pi[i])) for i in v];G.append((v,len(set(k))==1))
json.dump({'A':A,'B':B,'C':C,'G':G,'dead':sorted(dead)},open(D+'cand.json','w'),ensure_ascii=False)
print('A',len(A),'B',len(B),'C',len(C),'G',len(G),sum(s for _,s in G))
f=lambda i:f"{i} {P[i]['t'][:62]} [{P[i]['l'][0] if P[i]['l'] else ''}] {len(tx(i))} img{len(pi[i])}"
for n,X in(('A',A),('B',B)):
    print('##',n);[print(f(i)) for i in X]
print('## G');[print(int(s),' || '.join(P[i]['t'][:38]+' '+str(len(pi[i])) for i in v)) for v,s in G]
