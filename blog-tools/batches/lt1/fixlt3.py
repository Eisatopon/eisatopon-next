# lt1 part 3: Mathematics and Youth posts.
# 1) unwrap clones of corrupted formatting tags (re-opened by the editor in every later block)
# 2) repair the items whose lost text is unambiguous
# 3) remove the <li> problems whose statement was irrecoverably eaten
import json,re,os,sys
D=os.path.dirname(os.path.abspath(__file__))
ids=open(D+'/ids.txt').read().split()
HEAVY=[31,32,33,34,35,44,45,46,48,49,52,53,54,59]
KN=set('a abbr article aside b blockquote br caption center cite code col colgroup dd del details dfn div dl dt em figcaption figure font footer h1 h2 h3 h4 h5 h6 header hr i iframe img input ins kbd label li main mark nav ol output p pre q s samp section small source span strike strong sub summary sup table tbody td tfoot th thead tr tt u ul var video audio canvas svg noscript object embed param map area form select option textarea button wbr nobr'.split())
OKE={'allowfullscreen','controls','autoplay','loop','muted','checked','disabled','selected','open','hidden','async','defer','readonly','required','multiple','playsinline','start'}
# recoverable: (post, unique text right before the corrupted tag, tag name, replacement)
FIX=[(31,'b) Prove \\(A','1','&lt;1\\).</p>'),(31,'a_1^2+\\cdots+a_{2010}^2','4020','&lt;4020.\n\\]</li>'),
     (33,'x^6-2x^3-6x^2-6x-17','0','&lt;0.\n\\]</li>'),(52,'x^6-2x^3-6x^2-6x-17','0','&lt;0.\n\\]</li>'),
     (34,'{(n+1)!}}\n','n','&lt;n+\\frac12.\n\\]</li>'),(34,'Prove \\(BC','ae','&lt;AE\\).</li>'),(34,'OO_1+OO_2+OO_3','2r','&lt;2R.\n\\]</li>'),
     (34,'Prove \\(\\angle ACD','90','&lt;90^\\circ\\).</li>'),(35,'\\left(1+\\frac1{2^n}\\right)','3','&lt;3.\n\\]</li>'),(35,'+(\\ln2-a_n)e^{a_n}','1','&lt;1.\n\\]</li>'),
     (44,'\\sum_{k=1}^{2005}a_k','1','&lt;1.03.\n\\]</li>'),(46,'divisor sum. Prove \\(S','2a','&lt;2a\\).</li>'),(59,'b\\geq\\sqrt3,\\quad0','c','&lt;c\\leq\\sqrt3.\\]</li>')]
def regions(c):
    z=[(m.start(),m.end()) for m in re.finditer(r'<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->',c,flags=re.S|re.I)]
    return lambda p:any(a<=p<b for a,b in z)
def corrupt(c):
    inr=regions(c);res=[]
    for m in re.finditer(r'<([^\s>/!]+)(\s[^>]*)?>',c):
        if inr(m.start()): continue
        n=m.group(1).lower();at=m.group(2) or ''
        junk=[a for a in re.findall(r'\s([^\s=]+)=""',at) if a not in OKE]
        if (n not in KN and ':' not in n and '-' not in n) or (n in KN and junk): res.append(m)
    return res
def close_of(c,name,pos):
    """offset span of the closer matching the start tag at pos (same-name nesting)"""
    d=0
    for m in re.compile(r'<(/?)%s(?=[\s>])[^>]*>'%re.escape(name),re.I).finditer(c,pos):
        d+= -1 if m.group(1) else 1
        if d==0: return m.start(),m.end()
    raise Exception('no closer '+name)
def li_span(c,pos):
    a=c.rfind('<li',0,pos); assert a>=0 and c.rfind('</li>',0,pos)<a, 'not in li'
    e=c.find('</li>',pos); return a,e+5
rep={}
for i in HEAVY:
    d=json.load(open(f'{D}/{ids[i]}.json'));c=d['content'];n_li0=c.count('<li')
    # 1) clones
    seen=set();ncl=0
    while True:
        cl=None;seen=set()
        for m in corrupt(c):
            if m.group(0) in seen: cl=m;break
            seen.add(m.group(0))
        if not cl: break
        a,b=close_of(c,cl.group(1),cl.start())
        c=c[:cl.start()]+c[cl.end():a]+c[b:];ncl+=1
    # 2) recoverable
    nf=0
    for _,pre,name,new in [f for f in FIX if f[0]==i]:
        k=c.index(pre)+len(pre); assert c.count(pre)==1,(i,pre)
        m=re.compile(r'<%s(\s[^>]*)?>'%re.escape(name)).match(c,k); assert m,(i,pre,c[k:k+40])
        a,b=close_of(c,name,k)
        cl=new[-5:] if new.endswith('</li>') else new[-4:]
        t=re.compile(r'\s*'+re.escape(cl)).match(c,b); assert t,(i,pre,c[b:b+30])
        assert c[m.end():a].strip()=='',(i,pre,'content inside')
        c=c[:k]+new+c[t.end():]
        nf+=1
    # 3) remove damaged items
    nr=0;skipped=[]
    while True:
        cs=corrupt(c)
        if not cs: break
        m=cs[0]
        try: a,b=li_span(c,m.start()); a2,b2=close_of(c,m.group(1),m.start())
        except Exception as e: skipped.append((m.group(0)[:60],str(e)));break
        if b2>b: b=c.find('</li>',b2)+5   # editor-closed item: generated closers follow
        c=c[:a]+c[b:];nr+=1
    n_li1=c.count('<li')
    print(i,ids[i],'clones',ncl,'fixed',nf,'removed',nr,'li',n_li0,'->',n_li1,'skipped',skipped)
    rep[ids[i]]=dict(content=c,removed=nr,li0=n_li0,li1=n_li1,title=d['title'])
json.dump(rep,open(D+'/fix/new-content3.json','w'),ensure_ascii=False,indent=0)
# 4) keep the problem count in title / text / description accurate
for pid,v in rep.items():
    if not v['removed']: continue
    t=v['title'];m=re.search(r'\b(1\d\d) Μαθηματικά Προβλήματα',t)
    if not m: continue
    old=m.group(1);new=str(int(old)-v['removed'])
    v['title']=t.replace(old+' Μαθηματικά',new+' Μαθηματικά')
    v['content']=re.sub(r'\b%s(?= (?:Μαθηματικά|μαθηματικών|προβλ))'%old,new,v['content'])
    print(pid,old,'->',new)
json.dump(rep,open(D+'/fix/new-content3.json','w'),ensure_ascii=False,indent=0)
