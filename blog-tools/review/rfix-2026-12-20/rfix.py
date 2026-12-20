import json,re,sys,collections
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools');import bl
DRY=sys.argv[1]=='dry'
bug=json.load(open('/tmp/claude-0/s/436192197584/scratchpad/rbug_occ.json'))
# extra list-of-points cases
extra=[('sy5','6716879328198951283','N, O, P, '),('mo9','4591256433823710876','$S$ και ')]
by=collections.defaultdict(list)
for b,p,pre in bug: by[(b,p)].append(re.sub(r'\s+',' ',pre)[-22:])
for b,p,pre in extra: by[(b,p)].append(pre)
ok=0;bad=[]
for (b,p),pres in by.items():
    try: g=bl.get(p)
    except Exception as e: bad.append((b,p,'GET '+str(e)[:40]));continue
    if g.get('status')!='LIVE': bad.append((b,p,g.get('status')));continue
    c=g['content'];orig=c
    for pre in pres:
        # match pre (whitespace-insensitive) followed by \mathbb{R} inside $...$ or \(...\)
        pat=re.escape(pre.strip()).replace('\\ ',r'(?:\s|&nbsp;)*')
        rx=re.compile('('+pat+r'(?:\s|&nbsp;)*(?:\$|\\\(|<span>\$)?)\\mathbb\{R\}')
        ms=list(rx.finditer(c))
        if len(ms)!=1: bad.append((b,p,f'{len(ms)} matches for «{pre[-22:]}»'));continue
        m=ms[0];c=c[:m.end()-len('\\mathbb{R}')]+'R'+c[m.end():]
    if c!=orig:
        ok+=1
        if not DRY:
            json.dump(g,open(f'/home/user/eisatopon-next/blog-tools/review/rfix-2026-12-20/{p}-backup.json','w'),ensure_ascii=False)
            bl.patch(p,{'content':c})
print('posts fixed',ok,'problems',len(bad))
for x in bad: print('  ',x)
