# label_prep.py <ετικέτα> <πρόθεμα> <n>: ids.txt, <id>.json, digest, φύλλα εικόνων
import sys,json,os,re,html,subprocess,io,bl
from concurrent.futures import ThreadPoolExecutor as E
from PIL import Image,ImageDraw
S=os.environ['S'];lab,pre,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
P={p['id']:p for p in json.load(open(S+'/q/all33.json'))};ids=json.load(open(S+'/scan/ids.json'))
C=json.load(open('batches/misc/scan_cand.json'));D=set(C['delA'])
import glob
DONE={x for g in glob.glob('batches/*/ids.txt') if not os.path.basename(os.path.dirname(g)).startswith(pre) for x in open(g).read().split()}
D|=DONE|set(x['id'] if isinstance(x,dict) else x for g in glob.glob('batches/misc/*_dels.json') for x in (lambda d:d.get('delete',[]) if isinstance(d,dict) else d)(json.load(open(g))))
bad={u:k for f in('links','imgs') for k,v in json.load(open(S+f'/scan/{f}_bad.json')).items() for u in v}
T=sorted((i for i in ids if i in P and 'Πνευματικοί Λόγοι' not in P[i]['l'] and (lab=='*' or set(lab.split('|'))&set(P[i]['l'])) and 'eis-meta' not in P[i]['c'] and i not in D),key=lambda i:P[i]['t'].lower().strip('📘🧩📐🧮 '))
if lab[0]=='@':T=[i for i in json.load(open(lab[1:])) if 'Πνευματικοί Λόγοι' not in P.get(i,{'l':[]})['l']]  # λίστα ids από αρχείο
m=-(-len(T)//n);print(len(T),'ανά',m)
def geti(u):
    r=subprocess.run(['curl','-sL','--max-time','25','--max-filesize','20000000','-A','eisatopon-image-research/1.0','--',u.replace(' ','%20')],capture_output=True).stdout
    try: im=Image.open(io.BytesIO(r));f=getattr(im,'n_frames',1);im=im.convert('RGBA');w=Image.new('RGBA',im.size,'white');w.alpha_composite(im);return w.convert('RGB'),f
    except Exception: return None,0
for b in range(n):
    B=f'{pre}{b+1}';L=T[b*m:(b+1)*m];d='batches/'+B;os.makedirs(d,exist_ok=True)
    J=list(E(6).map(bl.get,L));open(d+'/ids.txt','w').write('\n'.join(L)+'\n')
    out=[];cells=[]
    for k,p in enumerate(J):
        json.dump(p,open(f'{d}/{p["id"]}.json','w'),ensure_ascii=False)
        c=re.sub(r'<!--.*?-->|<style.*?</style>','',p['content'],flags=re.S)
        im=[html.unescape(u) for u in re.findall(r'<img[^>]*?\ssrc=["\']([^"\']+)',c)]
        x=re.sub(r'<img[^>]*>',' [IMG] ',c)
        x=re.sub(r'<(a|iframe)\b[^>]*?(?:href|src)=["\']([^"\']+)["\'][^>]*>',lambda q:' [' +('' if 'googleusercontent' in q[2] or 'bp.blogspot' in q[2] else html.unescape(q[2])+' '+bad.get(html.unescape(q[2]),''))+'] ',x)
        x=re.sub(r'<script.*?</script>',' [SCRIPT] ',x,flags=re.S);x=re.sub(r'<(br|/p|/div|/li|/h\d)[^>]*>','\n',x);x=html.unescape(re.sub(r'<[^>]+>','',x))
        x=re.sub(r'[ \t\xa0]+',' ',x);x=re.sub(r'\s*\n\s*','\n',x).replace(' [] ',' ').strip()
        out.append(f"### {k} | {p['id']} | {p['title']} | {p['published'][:10]} | {', '.join(p.get('labels',[]))}\n{x}\n")
        cells+=[(k,j,u) for j,u in enumerate(im[:12])]
        if len(im)>12:print('ΠΟΛΛΕΣ ΕΙΚΟΝΕΣ',k,p['id'],p['title'][:60],len(im));out[-1]+=f'[ΠΡΟΣΟΧΗ: {len(im)} εικόνες, στα φύλλα μόνο οι 12 πρώτες]\n'
    open(f'{S}/{B}_digest.txt','w').write('\n'.join(out))
    G=list(E(8).map(lambda t:geti(t[2]),cells));os.makedirs(f'{S}/{B}i',exist_ok=True)
    W,Hh=520,470;sh=[]
    for (k,j,u),(g,f) in zip(cells,G):
        t=Image.new('RGB',(W,Hh),'white');q=ImageDraw.Draw(t);q.text((6,3),f'#{k}_{j} '+(f'{g.size} f{f}' if g else 'BROKEN'),fill='red')
        if g: g.save(f'{S}/{B}i/{k:02d}_{j}.jpg',quality=85);g.thumbnail((W-10,Hh-25));t.paste(g,(5,20))
        sh.append(t)
    for s in range(0,len(sh),6):
        q=Image.new('RGB',(W*3,Hh*2),'gray')
        for a,t in enumerate(sh[s:s+6]): q.paste(t,((a%3)*W,(a//3)*Hh))
        q.save(f'{S}/{B}i/sheet_{s//6:02d}.jpg',quality=85)
    print(B,len(L),'digest',os.path.getsize(f'{S}/{B}_digest.txt')//1000,'KB imgs',len(cells),'broken',sum(1 for g,_ in G if not g))
