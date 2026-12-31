"""Light build for the label «Αριθμοί»: buildlight.py <batch> <groups>; settings in _cfg_<batch>.py (SKIP, DRAFT, IMGFIX, OVR, NEWT)."""
import json,re,html,sys,base64
sys.path.insert(0,'/tmp/claude-0/s/436192197584/scratchpad')
sys.path.insert(0,'../..');import light
S='/tmp/claude-0/s/436192197584/scratchpad/'
BB,GG=sys.argv[1:3]
exec(open(S+f'_cfg_{BB}.py').read())
o=open('ids.txt').read().split();C={k:json.load(open(p+'.json')) for k,p in enumerate(o)}
E={};D={};T={}
for g in GG:
    s=open(S+f'{BB}_rep_{g}.md').read()+'\n## END\n'
    for m in re.finditer(r'^OLD:\n```\n(.*?)\n```\nNEW:\n```\n(.*?)\n?```\n(?=\s*(?:Evidence|OLD:|## ))',s,re.S|re.M):
        h=re.findall(r'^## (\d+)\b',s[:m.start()],re.M)[-1];E.setdefault(int(h),[]).append((m.group(1),m.group(2)))
    d=re.search(r'^## DESC\n(.*?)(?=^## )',s,re.S|re.M).group(1)
    for k,t in re.findall(r'^- (\d+): (.+)$',d,re.M): D[int(k)]=t.strip()
    for k,t in re.findall(r'^## TITLE (\d+): (.+)$',s,re.M): T[int(k)]=t.strip()
print({k:len(v) for k,v in E.items()},sum(map(len,E.values())),'desc',len(D),'titles',len(T))
T.update(NEWT)
N={}
for k,p in enumerate(o):
    if k in SKIP or k in DRAFT: continue
    c=C[k]['content'];t=T.get(k,C[k]['title'].strip());sp=[]
    for a,b in E.get(k,[]):
        b=OVR.get(b.strip(),b)
        assert c.count(a)==1,(k,c.count(a),a[:80]);i=c.index(a);sp.append((i,i+len(a),b))
    sp.sort()
    for x,y in zip(sp,sp[1:]): assert x[1]<=y[0],(k,'overlap')
    for i,j,b in reversed(sp): c=c[:i]+b+c[j:]
    if k in IMGFIX:
        u='data:image/jpeg;base64,'+base64.b64encode(open(S+IMGFIX[k],'rb').read()).decode()
        c,n=re.subn(r'(<img[^>]*src=")https?://[^"]+"',lambda m:m.group(1)+u+'"',c,count=1);assert n==1
        a_=globals().get('ALT',{}).get(k)
        if a_:
            g=re.search(r'<img[^>]*src="data:[^>]*>',c);z=re.sub(r'\s+alt="[^"]*"','',g.group(0)).replace('<img','<img alt="'+html.escape(a_,quote=True)+'"',1);c=c[:g.start()]+z+c[g.end():]
        m=re.search(r'<a [^>]*>\s*(<img[^>]*src="data:[^>]*>)\s*</a>',c)
        if m: c=c[:m.start()]+m.group(1)+c[m.end():]
    c=re.sub(r'<a\b[^>]*href="https?://www\.google\.[a-z.]+/search\?[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)  # auto-inserted search links
    if 'katex' in c:
        from katex2tex import convert as KX
        c=KX(c);print(k,'katex left',c.count('katex'))
    c=re.sub(r'<!--(?!\s*more\s*-->).*?-->\n?','',c,flags=re.S)
    c=re.sub(r'<script\b[^>]*>(?:(?!</script>).)*?(?:MathJax|mathjax)(?:(?!</script>).)*?</script>\s*|<script\b[^>]*src="[^"]*(?:mathjax|polyfill)[^"]*"[^>]*>\s*</script>\s*','',c,flags=re.S|re.I)  # MathJax script blocks: the theme loads it
    if '<article' not in c: c='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">\n'+c.strip()+'\n</article>'
    desc=D[k];assert 60<=len(desc)<=180,(k,len(desc))
    assert len(t)<=100 and not (re.match(r'^\W*[a-zA-Z]\b',t) and re.search('[α-ω]',t)),(k,t)
    au=light.audit(c)
    if au['weakalt']: c=light.set_alts(c,{i:desc[:150] for i in au['weakalt']})
    m=re.search(r'<img\b[^>]*>',c)
    if m and 'fetchpriority' not in m.group(0):
        x=re.sub(r'\s+loading="[^"]*"','',m.group(0));c=c[:m.start()]+x.replace('<img','<img loading="eager" fetchpriority="high"',1)+c[m.end():]
    c=c.rstrip()+f'\n<div class="eis-meta" data-desc="{html.escape(desc,quote=True)}" style="display:none"></div>'
    N[p]={'content':c,'title':t}
    q=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',c,re.S);lt=[x for x in (''.join(a) for a in q) if '<' in x]
    fl=[w for w in ('<!--','oaicite','contentReference','chatgpt','SEO','<h1','Riemann','<script') if w in c.replace('<!--more-->','')]
    x=(c.count('<div')-c.count('</div>'),c.count('<article')-c.count('</article>'))
    if lt or fl or any(x): print(k,'lt',lt[:2],fl,x)
json.dump(N,open('new-content.json','w'),ensure_ascii=False,indent=1);print('built',len(N))
