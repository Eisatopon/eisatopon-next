import json,re,sys,html,time
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools'); import bl
C=json.load(open('cands.json')); K=sorted(set(map(int,open('keep.txt').read().split())))
APPLY='apply' in sys.argv
by={}
for i in K:
    c=C[i]; by.setdefault(c['pid'],[]).append(c)
B='/home/user/eisatopon-next/blog-tools/batches/'
def norm(u): return re.sub(r'/(s|w|h)\d+[^/]*/','/X/',re.sub(r'^https?:','',u))
log=open('restore.log','a'); n=0
ONLY=[a for a in sys.argv[1:] if a.isdigit()]
for pid,cs in by.items():
    if ONLY and pid not in ONLY: continue
    try: p=bl.get(pid)
    except Exception as e: print(pid,'ERR',str(e)[:80],file=log,flush=True); continue
    if p.get('status')!='LIVE': print(pid,'SKIP',p.get('status'),file=log,flush=True); continue
    cont=p['content']; have={norm(u) for u in re.findall(r'<img[^>]*src="([^"]+)"',cont)}
    orig=json.load(open(B+f"{cs[0]['d']}/{pid}.json"))['content']
    blocks=[]
    for c in sorted(cs,key=lambda c:orig.find(c['u'])):
        if norm(c['u']) in have: continue
        m=re.search(r'<img[^>]*src="'+re.escape(c['u'])+r'"[^>]*>',orig); alt=''
        if m:
            a=re.search(r'alt="([^"]*)"',m.group(0)); alt=a.group(1) if a else ''
        if not alt.strip(): alt=p['title']
        w=min(560,c['W'])
        blocks.append(f'<div style="text-align:center;margin:8px 0 10px;"><img src="{c["u"]}" alt="{html.escape(html.unescape(alt),quote=True)}" style="width:{w}px;max-width:100%;height:auto;border-radius:8px;" border="0"/></div>')
    if not blocks: print(pid,'NOOP',file=log,flush=True); continue
    ins='\n'.join(blocks)
    fig=re.search(r'<div style="text-align:center;margin:8px 0 10px;"><img src="data:image/png;base64,[^"]+"[^>]*/></div>',cont)
    if fig: new=cont[:fig.start()]+ins+cont[fig.end():]; how='replace-fig'
    else:
        m=re.search(r'</p>',cont)
        if not m: print(pid,'NOP-NOP',file=log,flush=True); continue
        new=cont[:m.end()]+ins+cont[m.end():]; how='after-p1'
    n+=1
    if APPLY:
        try: bl.patch(pid,{'content':new}); print(pid,'OK',how,len(blocks),file=log,flush=True)
        except Exception as e: print(pid,'PATCHERR',str(e)[:80],file=log,flush=True); 
    else: print(pid,'DRY',how,len(blocks),file=log,flush=True)
print('done',n,file=log,flush=True)
