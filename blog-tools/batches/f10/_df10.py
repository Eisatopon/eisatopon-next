SKIP={7:'Οι τέσσερις εικόνες-απαντήσεις (A–Δ) φορτώνονται από το aplusclick.com που δεν απαντά — χωρίς αυτές η ερώτηση δεν έχει νόημα',
 8:'Κύριος σύνδεσμος (box.com, το PDF «Πραγματικές συναρτήσεις: χρήσιμες επισημάνσεις») δίνει 403/Cloudflare — δεν επαληθεύεται',
 19:'Όλοι οι σύνδεσμοι PDF του math-cy.com δίνουν 403 — δεν επαληθεύονται'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'4280975427290867866':'f3#25 νεότερο διπλότυπο (2025-05-14) της f10#11 (2012-04-22): ίδια άσκηση f(x)=f(2x)=f(1−x) ⇒ f περιοδική'}
SKIP.update(DRAFT)
LATK=()
def latfix(c): return c
VID={}
PDFI=lambda t:P0(t+', σε αρχείο PDF.')
def SUBI(L):
    def f(c):
        it=iter(range(len(L)))
        def r(m):
            i=next(it)
            if L[i] is None: return m.group(0)
            if L[i]=='X': return ''
            if L[i].startswith('D:'): return '$\\displaystyle '+L[i][2:]+'$'
            return '$'+L[i]+'$'
        n=re.sub(r'<a [^>]*>\s*<img[^>]*>\s*</a>|<img[^>]*>',r,c)
        assert next(it,None) is None
        return n
    return f
def CLEAN(c):
    c=re.sub(r'<i style="background-color: #ffe599[^"]*">(Από το (?:αρχείο|περιοδικό).*?)(?:</i>)?(?=</div>)',r'<i>\1</i>',c,flags=re.S)
    c=re.sub(r' style="background-color: #ffe599;([^"]*)"',lambda m:(lambda a:' style="text-align: %s;"'%a.group(1) if a else '')(re.search(r'text-align:\s*(\w+)',m.group(1))),c)
    c=re.sub(r'<div class="separator"[^>]*>\s*</div>\n?','',c)
    c=re.sub(r'\$[^$<]{1,400}\$',lambda m:re.sub(r'([∈→:]\s*)R(?![a-zA-Z{])',r'\1\\mathbb{R}',m.group(0)),c)
    c=re.sub(r'(?<=[>\s])H (?=\$)','Η ',c)
    return c
def BANNER(c):
    return re.sub(r'<div(?: style="text-align: (?:left|justify);")?>\s*<span style="background-color: #38761d;[^"]*">&nbsp;Διασκεδαστικά Μαθηματ</span>.*?\.eisatopon\.blogspot\.com[^<]*</span></div>\n?','',c,flags=re.S)
def SEPFIX(c):
    def f(m):
        inner=m.group(2)
        return m.group(0) if ('<img' in inner or '<iframe' in inner) else '<div'+m.group(1)+'>'+inner+'</div>'
    return re.sub(r'<div class="separator"((?: style="[^"]*")?)>((?:(?!<div|</div>).)*)</div>',f,c,flags=re.S)
def SEPFIX(c):
    def f(m):
        inner=m.group(2)
        return m.group(0) if ('<img' in inner or '<iframe' in inner) else '<div'+m.group(1)+'>'+inner+'</div>'
    return re.sub(r'<div class="separator"((?: style="[^"]*")?)>((?:(?!<div|</div>).)*)</div>',f,c,flags=re.S)
def BANNER2(c):
    return re.sub(r'(?:<br\s*/?>\s*)?<span[^>]*background-color: #38761d;[^>]*>&nbsp;Διασκεδαστικά Μαθηματ</span>.*?\.eisatopon\.blogspot\.com[^<]*</span>','',c,flags=re.S)
def UNW(*subs):
    def f(c):
        for s in subs:
            n=re.sub(r'<a href="[^"]*'+re.escape(s)+r'[^"]*"[^>]*>(.*?)</a>',r'\1',c,flags=re.S)
            assert n!=c,s; c=n
        return c
    return f
def BANNER3(c):
    return re.sub(r'<div style="text-align: (?:left|justify);">\s*<span[^>]*#38761d[^>]*>(?:&nbsp;|\s)*Διασκεδαστικά Μαθηματ(?:(?!<div|</div>).)*?eisatopon\.blogspot\.com(?:(?!<div|</div>).)*</div>\n?','',c,flags=re.S)
def RX(pat,rep,flags=re.S):
    def f(c):
        n=re.sub(pat,rep,c,flags=flags); assert n!=c,pat[:40]; return n
    return f
def CH(*fs):
    def g(c):
        for f in fs: c=f(c)
        return c
    return g
def DRV(c):
    c=re.sub(r'https://docs\.google\.com/(?:viewer\?a=v&amp;pid=explorer&amp;chrome=true&amp;srcid=|leaf\?id=)(0B[\w-]+)[^"]*',r'https://drive.google.com/file/d/\1/view',c)
    return re.sub(r'(https://docs\.google\.com/document/d/[\w-]+)/edit\?hl=en(?:&amp;pli=1)?#',r'\1/edit',c)
ART='<article style="color:#263238;font-family:Arial,sans-serif;font-size:17px;line-height:1.8;margin:0 auto;max-width:930px;">'
def WRAP(c):
    assert '<article' not in c
    return ART+'\n'+c.strip()+'\n</article>\n'
import sys as _s;_s.path.insert(0,'/tmp/claude-0/s/031302909318/scratchpad');from katex2tex import convert as KX
def GEN(c):
    c=re.sub(r'<!--(?!more-->).*?-->\n?','',c,flags=re.S)
    c=re.sub(r'<script\b[^>]*>(?:(?!</script>).)*?(?:MathJax|mathjax)(?:(?!</script>).)*?</script>\s*','',c,flags=re.S)
    c=re.sub(r'<script\b[^>]*\bsrc="[^"]*"[^>]*>\s*</script>\s*','',c)
    c=re.sub(r'\s*:?contentReference\[oaicite:\d+\]\{index=\d+\}','',c)
    if '<article' not in c: c=WRAP(c)
    return c
def ADD(tex):
    def f(c):
        d='\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        i=c.rfind('</article>')
        return c[:i].rstrip()+d+c[i:] if i>=0 else c.rstrip()+d
    return f
def ADDT(txt,tex):
    def f(c):
        d='\n<div style="text-align: justify;">'+txt+'</div>\n<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+tex+'\\]</div>\n'
        i=c.rfind('</article>')
        return c[:i].rstrip()+d+c[i:] if i>=0 else c.rstrip()+d
    return f
ST={}
FULL={}
NSP=lambda c:re.sub(r'(<[a-z][^<>]*?) +(/?)>',r'\1\2>',c)
DSTRIP=lambda c:NSP(re.sub(r' ?data-(end|start|section-id)="[^"]*"','',c))
def _g(m):
    s=m.group(1).replace('χ','x').replace('ψ','y')
    if not re.search('[α-ωΑ-Ωά-ώ]',s): return '$'+s+'$'
    s=re.sub(r'(?<![\\A-Za-z])(cos|sin|tan|cot|ln|log)(?![A-Za-z])',r'\\\1',s)
    s=re.sub(r'(?<![\\A-Za-z{])R(?![A-Za-z])',r'\\mathbb{R}',s)
    s=re.sub(r'(?<!\{)(ημ|συν|εφ|σφ)',r'\\mathrm{\1}\\,',s)
    return '\\('+s+'\\)'
DD2=lambda c:re.sub(r'\$([^$]*)\$',_g,re.sub(r'\$\$(.+?)\$\$',r'\\[\1\\]',c,flags=re.S))
def FIX(L):
    def f(c):
        for o,n in L:
            o=NSP(o);n=NSP(n);assert o in c,o[:70]; c=c.replace(o,n)
        return c
    return f
FIMG={}
def IMGTEX(L):
    def f(c):
        it=iter(range(len(L)))
        def r(m):
            i=next(it)
            if L[i] is None: return m.group(0)
            return '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\['+L[i]+'\\]</div>'
        n=re.sub(r'<a [^>]*>\s*<img[^>]*>\s*</a>|<img[^>]*>',r,c)
        assert next(it,None) is None,len(L)
        return n
    return f
P11=('<div style="text-align: justify;">Έστω συνάρτηση \\(f:\\mathbb{R}\\to\\mathbb{R}\\), για την οποία ισχύει</div>\n'
 '<div style="text-align:center;margin:4px 0;overflow-x:auto;">\\[f(x)=f(2x)=f(1-x)\\]</div>\n'
 '<div style="text-align: justify;">για κάθε \\(x\\in\\mathbb{R}\\). Να αποδειχθεί ότι η \\(f\\) είναι περιοδική.</div>\n'
 '<div style="text-align: right;">Polish Mathematical Olympiad 2002, Problem 1</div>\n')
TY={
 3:[('$f:Ζ^+\\to{Z^+}$','$f:\\mathbb{Z}^+\\to\\mathbb{Z}^+$')],
 5:[('$f : Z^+$$\\rightarrow$$Z^+$','$f : \\mathbb{Z}^+\\rightarrow\\mathbb{Z}^+$'),('+......+','+\\cdots+')],
 6:[('$f : Z^+$$\\rightarrow$$Z^+$','$f : \\mathbb{Z}^+\\rightarrow\\mathbb{Z}^+$'),('1 + 1f(1) + 2f(2) + . . . + nf(n)','1 + f(1) + 2f(2) + \\cdots + nf(n)')],
 9:[('$ f : R → R&nbsp;$','$ f : \\mathbb{R} \\to \\mathbb{R}$'),('για κάθε x, y.','για κάθε \\(x, y\\in\\mathbb{R}\\).')],
 10:[('$ f : N^* → N^*$','$ f : \\mathbb{N}^* \\to \\mathbb{N}^*$'),('για κάθε n.','για κάθε \\(n\\in\\mathbb{N}^*\\).')],
 11:[(re.compile(r'(<article[^>]*>\n)'),'\\1'+P11)],
 12:[('Αrgentina','Argentina')],
 15:[('Nα βρεθούν οι συναρτήσεις f: R → R,','Nα βρεθούν οι συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\),'),(re.compile(r'(?:&nbsp; ?)+\(</span>.*?<sup[^>]*>2</sup><span[^>]*>\)</span>',re.S),'\\[(x-y)f(x+y)-(x+y)f(x-y)=4xy(x^2-y^2)\\]</span>'),('για όλους του πραγματικούς αριθμούς x, y','για όλους τους πραγματικούς αριθμούς \\(x, y\\)')],
 16:[(re.compile(r'Δίνεται συνάρτηση f&nbsp;:<span style="background-color: #ffe599;">.*?,&nbsp;με f\(1\) =</span> 1 και',re.S),'Δίνεται συνάρτηση \\(f:\\mathbb{Z}^+\\to\\mathbb{Z}^+\\), με \\(f(1)=1\\) και'),('ώστε f (n) = 1.000.000.','ώστε \\(f(n)=1.000.000\\).'),('ώστε f (n) = 2.000.000.','ώστε \\(f(n)=2.000.000\\).')],
 17:[('συναρτήσεις f : R → R,','συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\),'),('[f(x) + f(y)][f(u) + f(v)] =&nbsp;f(xu − yv) + f(xv + yu)&nbsp;','\\[[f(x)+f(y)][f(u)+f(v)]=f(xu-yv)+f(xv+yu)\\]'),('για κάθε x, y, u, v.','για κάθε \\(x, y, u, v\\in\\mathbb{R}\\).')],
 18:[('συναρτήσεις f : R → R,','συναρτήσεις \\(f:\\mathbb{R}\\to\\mathbb{R}\\),'),('f(x+y)+f(y+z)+f(z+x) ≥ 3f(x+2y+3z)','\\[f(x+y)+f(y+z)+f(z+x)\\ge 3f(x+2y+3z)\\]'),('για κάθε x, y, z.','για κάθε \\(x, y, z\\in\\mathbb{R}\\).')],
 21:[('f(x)f(y) = f(x + y) + xy&nbsp;','\\[f(x)f(y)=f(x+y)+xy\\]'),('αριθμούς&nbsp;x και y.','αριθμούς \\(x\\) και \\(y\\).')],
 23:[('το κόβουμε κάθετα και το το ξεδιπλώνουμε','το κόβουμε κάθετα και το ξεδιπλώνουμε'),('παρακάνω','παρακάτω')],
 25:[('Να βρεθεί η τιμή (f(f(...(f(2011))...)))^2011, το f επαναλαμβάνεται 2010 φορές.','Να βρεθεί η τιμή \\((f(f(\\cdots f(2011)\\cdots)))^{2011}\\), όπου η \\(f\\) επαναλαμβάνεται 2010 φορές.')],
}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={9:IMGTEX(['f(y+f(x))=f(x)f(y)+f(f(x))+f(y)-xy',None]),
 10:IMGTEX(['f(n+1)>\\frac{f(n)+f(f(n))}{2}',None]),
 16:IMGTEX(['f(n)=\\begin{cases}f(n-1)+n, & \\text{αν } f(n-1)\\le n\\\\ f(n-1)-n, & \\text{αν } f(n-1)>n\\end{cases}',None]),
 25:IMGTEX(['f(x)=\\frac{1}{\\sqrt[2011]{1-x^{2011}}}'])}
PRE={k:_comp(PRE.get(k)) for k in range(26)}
