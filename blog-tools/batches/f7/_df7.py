SKIP={5:'Εμπορικό βιβλίο (Christopher G. Small, «Functional Equations and How to Solve Them», Springer) σε τρίτο ιστότοπο — και ο σύνδεσμος δίνει 404',
 14:'Εμπορικό βιβλίο (D. Leigh-Lancaster, «Functional Equations», MathsWorks for Teachers, ACER 2006) — PDF σε τρίτο ιστότοπο χωρίς άδεια',
 13:'Κύριος σύνδεσμος PDF (awesomemath.org, Mathematical Reflections 4/2023) δίνει 403 — δεν επαληθεύεται',
 23:'Κύριος σύνδεσμος PDF (awesomemath.org, Mathematical Reflections 1/2023) δίνει 403 — δεν επαληθεύεται',
 39:'Κύριος σύνδεσμος PDF (awesomemath.org, Mathematical Reflections 2/2021) δίνει 403 — δεν επαληθεύεται',
 35:'Το PDF «Functional Equations Toolbox» στο Google Drive δίνει 404 (νεκρό κύριο περιεχόμενο)',
 24:'Τα δύο ενσωματωμένα GeoGebra (q5jnf2ha, mkszajx7) δεν είναι δημόσια πια (embed 410, σελίδα 404) — νεκρό κύριο περιεχόμενο'}
DRAFT={}
DELS=dict(SKIP)
EXTDEL={'41270016449334967':'f5#7 νεότερο διπλότυπο (2024-08-14) της f7#20 (2023-11-08): ίδιες σημειώσεις Vaderlind «The Quest for Functions» (PDF)',
 '7555622946851078812':'f6#16 νεότερο διπλότυπο (2024-03-18) της f7#30 (2023-10-09): ίδια εικόνα sinh, cosh, tanh',
 '8261958331477360342':'f4#37 νεότερο διπλότυπο (2024-10-03) της f7#6 (2023-12-07): ίδια άσκηση f((x+y)/2016) = (f(x)+f(y))/2015',
 '4564781814647453629':'f6#23 νεότερο διπλότυπο (2024-03-04) της f7#42 (2023-08-03): ίδια ερώτηση για το γράφημα του sin x + sin 2x + sin 3x',
 '7022043605863606877':'f5#49 νεότερο διπλότυπο (2024-05-09) της f7#41 (2023-08-07): ίδια άσκηση f=ax+b, g=x²−x, g(f(5))'}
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
LRU=json.load(open('/tmp/claude-0/s/031302909318/scratchpad/lr7/urls.json'))
LRT=['f:\\mathbb{R}\\to\\mathbb{R}','D:f(x^{10})=x^{11}','x','D:f(x)+f(1-x)=x','D:f(x)-f(1-x)=x','f:\\mathbb{R}\\to\\mathbb{R}','D:f(x+y)+f(x-y)=x+y','x,y',
 'D:f(2x+1)+2f(3-x)=m(m^2+n^2)x-n^3','D:f(1)+2f(2)+3f(3)=n(m^2-n^2)','m,n','m\\neq n','D:f^2(x^2)+f(2^x)+1=0','f,g:\\mathbb{R}\\to\\mathbb{R}','D:f(x)g(y)=x+y+1','x,y\\in\\mathbb{R}',
 'f:\\mathbb{R}\\setminus\\{0,1\\}\\to\\mathbb{R}','D:f(x)\\,f\\!\\left(\\frac{1}{1-x}\\right)=x','x\\neq 0','x\\neq 1','D:|f(x)-f(y)|=1','x\\neq y','D:f(x^2)\\ge f^2(x)+\\frac14','x\\in\\mathbb{R}','D:f(g(x))=x^2','D:g(f(x))=2x','D:f(2^x)+f(3^x)=1']
assert len(LRT)==len(LRU)==27
def FLR(c):
    def r(m):
        t=LRT[LRU.index(m.group(1))]
        return '\\(\\displaystyle '+t[2:]+'\\)' if t.startswith('D:') else '\\('+t+'\\)'
    c,n=re.subn(r'<img[^>]*src="(https://www\.mathematica\.gr/forum/ext/geomar/texintegr/latexrender/pictures/[0-9a-f]+\.png)"[^>]*/?>',r,c);assert n>0
    assert 'latexrender' not in c
    return c
P0='''<p style="text-align: justify;">Έστω \\(f\\) μια κυρτή πραγματική συνάρτηση, \\(x_1,\\dots,x_n\\) σημεία του πεδίου ορισμού της και \\(a_1,\\dots,a_n&gt;0\\). Τότε ισχύει η <strong>ανισότητα του Jensen</strong>:</p>'''
P20='''<p style="text-align: justify;">Οι συναρτησιακές εξισώσεις είναι δημοφιλές θέμα στη Διεθνή Μαθηματική Ολυμπιάδα (IMO) και σε άλλους εθνικούς και διεθνείς διαγωνισμούς. Οι σημειώσεις «The Quest for Functions — Functional Equations for the Beginners» του Paul Vaderlind (Stockholm University, 2005) παρουσιάζουν βασικές τεχνικές επίλυσης για συναρτήσεις \\(f:\\mathbb{N}\\to\\mathbb{N}\\), \\(f:\\mathbb{Q}\\to\\mathbb{Q}\\) και \\(f:\\mathbb{R}\\to\\mathbb{R}\\), μια συλλογή προβλημάτων με λύσεις και τη λίστα των συναρτησιακών εξισώσεων που έχουν τεθεί στην IMO.</p>
<p style="text-align: justify;">📄 Κάντε κλικ στην εικόνα για να ανοίξετε τις σημειώσεις (PDF, στα αγγλικά).</p>'''
PRE={28:FLR,21:FLR,8:FLR,
 0:FIX([('<div style="text-align: justify;">Let f be a real convex function, $x_i \\in dom(f)$ and $a &gt; 0$, $x_i \\in {1,...,n}$. Then</div>',P0),
        ('Jensen for $n = 2$ is the classical inequality between the graph of a convex function and a secant line.','Για \\(n=2\\) η ανισότητα Jensen εκφράζει τη γνωστή ιδιότητα ότι η γραφική παράσταση μιας κυρτής συνάρτησης βρίσκεται κάτω από τη χορδή που ενώνει δύο σημεία της.')]),
 7:FIX([('<div style="text-align: center;">$g(x)≥0$ και $h(x)&gt;0$.</div>','<div style="text-align: center;">$\\dfrac{g(x)}{h(x)}\\ge 0$ και $h(x)\\neq 0$.</div>')]),
 20:FIX([('<div style="text-align: justify;">Κάντε κλικ στην εικόνα.</div>',P20),('alt="ΒΙΒΛΙΟ: The Quest for Functions (Tutorial - Beginner) by Vaderlind (pdf)"','alt="Εξώφυλλο των σημειώσεων The Quest for Functions (Stockholm University, 2005)"')])}
FIMG={}
TY={1:[('1-log4','1-\\log 4')],45:[('Έστω $f(x)4 η γραμμική','Έστω $f(x)$ η γραμμική')],
 37:[('g(x^2) )=(x^2)^4','g(x^2)=(x^2)^4'),('$f(g(f(x)) = f(x^8)','$f(g(f(x))) = f(x^8)')],
 31:[('όπου πραγματικός αριθμός.','όπου $k$ πραγματικός αριθμός.')],
 43:[('τυχούσαςε μιγαδικής','τυχούσας μιγαδικής')]}
GL=[('https://eisatopon.blogspot.com/','https://www.eisatopon.gr/')]
def _comp(f):
    f=(lambda c,f=f:f(DD2(DSTRIP(c)))) if f else (lambda c:DD2(DSTRIP(c)))
    return (lambda c:SEPFIX(BANNER2(BANNER(BANNER3(CLEAN(GEN(f(c))))))))
PRE={k:_comp(PRE.get(k)) for k in range(50)}
