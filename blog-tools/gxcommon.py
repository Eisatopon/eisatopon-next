"""Κοινός βρόχος για τις παρτίδες gxN (Γεωμετρία εκτός ετικέτας)."""
import json,re,sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import light
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'batches','g101'));from dol import dol
def WM(c): return re.sub(r'(&nbsp;|\s)*Διασκεδαστικά Μαθηματ.*?eisatopon\.blogspot\.com','',c,flags=re.S)
def boxfix(c): return re.sub(r'https?://(?:www\.)?box\.(?:com|net)/s(?:hared)?/([A-Za-z0-9]+)/?',r'https://app.box.com/s/\1',c)
def mu(c): return c.replace('µ','μ').replace('∆','Δ')
def deg(c): return re.sub(r'\^\{?[0oO]\}?(?![\w\d])',r'^\\circ',c)
def https(c):
    c=re.sub(r'(https?://[\w-]+)\.blogspot\.gr',r'\1.blogspot.com',c)
    return re.sub(r'(src|href)="http://(www\.mathcurve\.com|mathafou\.free\.fr|\d+\.media\.tumblr\.com|www\.youtube\.com|www\.slideshare\.net|upload\.wikimedia\.org|www\.foundalis\.com|mrhonner\.files\.wordpress\.com)',r'\1="https://\2',c)
def btn(u,t='📥 Άνοιγμα του PDF'):
    return f'<div style="text-align:center;margin:20px 0;"><a href="{u}" target="_blank" rel="nofollow noopener" style="display:inline-block;background:#1565c0;color:#ffffff;padding:12px 28px;border-radius:8px;font-weight:bold;text-decoration:none;font-size:17px;">{t}</a></div>'
def run(ids,SKIP,T,ALT={},TOP={},TY={},SPECIAL={}):
    out={}
    for k,pid in enumerate(ids):
        if k in SKIP: continue
        title,desc=T[k]
        j=json.load(open(pid+'.json'));c=j['content']
        m=re.match(r'^([\U0001F300-\U0001FAFF☀-➿])',j['title'].strip());title=(m.group(1) if m else '📐')+' '+title
        c=re.sub(r'\s+',' ',https(mu(WM(boxfix(c)))).replace('&nbsp;',' '))
        for a,b in TY.get(k,[]):
            if a not in c: print('MISS',k,a[:50]); continue
            c=c.replace(a,b)
        if k in SPECIAL: c=SPECIAL[k](c)
        if k in TOP:
            c=re.sub(r'(<article[^>]*>)',lambda m:m.group(1)+'<p>'+TOP[k]+'</p>',c,count=1) if c.startswith('<article') else '<p>'+TOP[k]+'</p>'+c
        c=deg(c)
        if '$' in c: c=dol(c)
        out[pid]=dict(title=title,content=light.build(c,title,desc,ALT.get(k)))
        au=light.audit(out[pid]['content'])
        if au['weakalt']:
            imgs=re.findall(r'<img\b[^>]*>',out[pid]['content'])
            fx={i:((re.search(r'alt="([^"]*)"',imgs[i]) or [0,''])[1].strip(' ▪')+' – '+re.sub(r'^\W+','',title).split(':')[0]).strip(' –') for i in au['weakalt']}
            fx={i:(v if len(v)>=25 else v+' (σχήμα)'+' '*0) for i,v in fx.items()}
            out[pid]['content']=light.set_alts(out[pid]['content'],fx);print('autoalt',k,list(fx.values())[:2])
        au=light.audit(out[pid]['content']);assert not au['ext'] and not au['nbsp'] and not au['weakalt'] and not (au['blog'] and 'blog' in re.sub(r'(src|href)="[^"]*"|<!--.*?-->|<object[^>]*>','',out[pid]['content'],flags=re.S).lower()),(k,au)
        t=re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>','',out[pid]['content'],flags=re.S); assert '$' not in t,(k,re.findall(r'.{20}\$.{20}',t))
        assert len(title)<=110,(k,len(title))
    json.dump(out,open('new-content.json','w'),ensure_ascii=False,indent=1);json.dump({str(k):v for k,v in SKIP.items()},open('skip.json','w'),ensure_ascii=False);print(len(out),'skip',len(SKIP))
def publish(tag):
    import bl
    S=json.load(open('new-content.json'));ids=open('ids.txt').read().split();SK=json.load(open('skip.json'));urls={}
    for p,v in S.items(): r=bl.patch(p,v);urls[p]=r['url']
    json.dump(urls,open('urls.json','w'),indent=1);json.dump(list(urls.values()),open('/tmp/claude-0/s/774706723005/scratchpad/%su.json'%tag,'w'))
    drp='../../review/drafted.json';dr=json.load(open(drp))
    for k,lab in SK.items():
        r=bl.revert(ids[int(k)]);dr.append(['%s#%s (%s)'%(tag,k,lab),ids[int(k)],r['title'],r['status']])
    json.dump(dr,open(drp,'w'),ensure_ascii=False,indent=1);print('published',len(urls),'drafted',len(SK))
