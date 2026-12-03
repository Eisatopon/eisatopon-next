import json,re,sys,html,glob,os
sys.path.insert(0,'.')
import bl
N=int(sys.argv[1]); a=int(sys.argv[2])
B=f'b{N}'; os.makedirs(B,exist_ok=True); os.makedirs(f'img{N}',exist_ok=True)
L=open('/home/user/eisatopon-next/blog-tools/next8.txt').read().splitlines()[a:a+20]
def words(c):
    t=re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[^>]*>.*?</\1>','',c,flags=re.S)); return re.sub(r'\s+',' ',html.unescape(t)).strip()
prev={}
for f in glob.glob('b*/*.json')+glob.glob('/home/user/eisatopon-next/blog-tools/batches/b*/*.json'):
    p=os.path.basename(f)[:-5]
    if not p.isdigit() or f.startswith(B+'/'): continue
    try: d=json.load(open(f))
    except: continue
    if isinstance(d,dict) and 'content' in d: prev[p]=(d.get('title'),set(re.findall(r'\w{4,}',words(d['content']).lower())))
ids=[]
for k,l in enumerate(L):
    pid=l.split('|')[0].strip(); ids.append(pid)
    d=bl.get(pid); json.dump(d,open(f'{B}/{pid}.json','w'),ensure_ascii=False)
    c=d['content'];t=words(c)
    imgs=re.findall(r'<img[^>]*>',c)
    ws=[(re.search(r'width="(\d+)"',i) or re.search(r'width:\s*(\d+)',i)) for i in imgs]
    ext=[s[:40] for s in re.findall(r'<img[^>]*src="([^"]+)"',c) if 'googleusercontent' not in s and 'bp.blogspot' not in s]
    links=[h for h in re.findall(r'href="([^"]+)"',c) if 'googleusercontent' not in h and 'bp.blogspot' not in h]
    lat=len(re.findall(r'[A-Za-z]',t));gr=len(re.findall(r'[Α-Ωα-ωάέήίόύώ]',t))
    flags=[]
    if lat>3*max(gr,1) and lat>80: flags.append('ENGLISH')
    if re.search(r'iframe|youtube',c) and len(t)<200: flags.append('VIDEO-ONLY')
    if ext: flags.append('EXT-IMG')
    if re.search(r'eis-intro|eis-meta|eis-v2',c): flags.append('CURATED')
    W=set(re.findall(r'\w{4,}',t.lower()))
    if len(W)>5:
        j,q,tt=max(((len(W&w)/len(W|w),q,tt) for q,(tt,w) in prev.items()),default=(0,'',''))
        if j>0.6: flags.append(f'DUP?{j:.2f}:{q}:{(tt or "")[:40]}')
    print(f"=== {k} {pid} {d['title']} | {d.get('labels')} | {l.split('|')[-1].strip()} {' '.join(flags)}")
    print('IMGS',len(imgs),[w.group(1) if w else '?' for w in ws],'EXT',ext,'VIDEO' if re.search(r'iframe|youtube',c) else '')
    if links: print('LINKS',[x[:90] for x in links[:5]])
    print(t[:1300])
open(f'{B}/ids.txt','w').write('\n'.join(ids)+'\n')
