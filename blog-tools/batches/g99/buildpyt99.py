import json,sys,re
sys.path.insert(0,'/home/user/eisatopon-next/blog-tools');import light
from dol import dol
ids=open('ids.txt').read().split()
PY={}
def pyts(n): return ('Πυθαγόρειο θεώρημα: Απόδειξη %dη'%n,'Η %dη απόδειξη του Πυθαγορείου θεωρήματος σε σχήμα, σε επιμέλεια των Κώστα Δόρτσιου και Σωκράτη Ρωμανίδη.'%n)
WM=lambda c: re.sub(r'(&nbsp;)?Διασκεδαστικά Μαθηματ.*?eisatopon\.blogspot\.com','',c,flags=re.S)
G2L=str.maketrans('ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ','ABEZHIKMNOPTYX')
def g2l(c): return re.sub(r'\$[^$]+\$',lambda m:m.group(0).translate(G2L),c)
def comp(*fs):
    def f(c):
        for g in fs: c=g(c)
        return c
    return f
DEAD=set()
for l in open('/tmp/claude-0/s/774706723005/scratchpad/r99.txt',errors='ignore'):
    p=l.rstrip('\n').split(' ')
    if not p[0].isdigit(): continue
    if p[1] not in('200','206') or any(x in l for x in('Page Not Found','Dropbox - 404','404 Not Found')):
        if 'mathematica.gr' in p[-1]: continue
        DEAD.add(p[-1])
def undead(c):
    def rep(m):
        h=m.group(1).replace('&amp;','&')
        if h.startswith('//'): h='https:'+h
        return m.group(2) if h in DEAD else m.group(0)
    return re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>',rep,c,flags=re.S)
def dropclick(c): return re.sub(r'\n?Κάντε κλικ στο σχήμα\.','',c)
def deg(c): return re.sub(r'\^0',r'^\\circ',re.sub(r'\^\{0(?:\\,)*\}',r'^\\circ',c))
def deix(c): return c.replace('Δείξετε','Δείξτε')
def notxtblog(c):
    def f(m):
        t=re.sub(r'([\w-]+)\.blogspot\.(?:gr|com)',r'\1',m.group(1))
        t=re.sub(r'blogs\.sch\.gr/([\w-]+)',r'\1',t)
        return '>'+t+'<'
    return re.sub(r'>([^<]*)<',f,c)
T=[None]*50
PY={2:51,11:50,17:49,25:48,37:47,39:46,46:45}
for k,n in PY.items(): T[k]=pyts(n)
SKIP=set(range(50))-set(PY)
for k in SKIP: T[k]=('x'*20,'x'*70)
ADD={};TY={};F={};POST={}
PRE={k:comp(undead,dropclick,WM,deg) for k in PY}
ALT={k:{0:'Σχήμα για την %dη απόδειξη του Πυθαγορείου θεωρήματος'%n} for k,n in PY.items()}
assert len(T)==len(ids)
out={}
for k,(pid,td) in enumerate(zip(ids,T)):
    if k in SKIP: continue
    title,desc=td
    j=json.load(open(pid+'.json'));c=j['content']
    m=re.match(r'^([\U0001F300-\U0001FAFF☀-➿])',j['title'].strip())
    if m: title=m.group(1)+' '+title
    if k in PRE: c=PRE[k](c)
    for a,b in TY.get(k,[]): assert c.count(a)>=1,(k,a); c=c.replace(a,b)
    c=re.sub(r'\$\s*(c?m)\^\s*2\s*\$',r'\1²',c)
    if k in F:
        imgs=re.findall(r'<img[^>]*>',c); assert len(imgs)==len(F[k]),(k,len(imgs))
        for im,v in zip(imgs,F[k]):
            if v:
                p=''
                if v[-1] in ',.': v,p=v[:-1],v[-1]
                assert c.count(im)==1; c=c.replace(im,'$'+v+'$'+p)
    c=re.sub(r'<a [^>]*>\s*(\$[^<$]+\$[.,]?)\s*</a>',r'\1',c)
    if k in ADD:
        assert c.count('\n</article>')==1,k;c=c.replace('\n</article>','\n<div style="text-align: justify;">'+ADD[k]+'</div>\n</article>')
    if '$' in c: c=dol(c)
    out[pid]=dict(title=title,content=light.build(c,title,desc,ALT.get(k)))
    out[pid]['content']=notxtblog(out[pid]['content'])
    for a,b in POST.get(k,[]): assert a in out[pid]['content'],(k,a); out[pid]['content']=out[pid]['content'].replace(a,b)
    au=light.audit(out[pid]['content']);assert not au['ext'] and not (au['blog'] and 'blog' in re.sub(r'(src|href)="[^"]*"|<!--.*?-->|<object[^>]*>','',out[pid]['content'],flags=re.S).lower()) and not au['nbsp'] and not au['weakalt'],(k,au)
    t=re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>','',out[pid]['content'],flags=re.S); assert '$' not in t,(k,re.findall(r'.{20}\$.{20}',t))
    assert '$' not in ''.join(re.findall(r'alt="([^"]*)"',out[pid]['content'])),k
json.dump(out,open('pyt-content.json','w'),ensure_ascii=False,indent=1);print(len(out))
for k,td in enumerate(T):
    if td and (not(60<=len(td[1])<=180) or len(td[0])>110): print('LEN',k,len(td[0]),len(td[1]))
